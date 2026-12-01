PY       ?= python3
VENV_PY  ?= venv/bin/python3
PYLINT   ?= venv/bin/pylint
PYTEST   ?= venv/bin/pytest

VENV         ?= venv
REQUIREMENTS  = requirements.txt
_PYTHONPATH    = .

PROJECT_NAME = adventofcode
HTML_STATIC_PATH = static
HTML_REPORT_PATH = docs

PYLINT_OPTS = --extension-pkg-allow-list="math"
PYTEST_OPTS = --durations=0 -v -n 4 --color=yes

YEARS = $(patsubst ${PROJECT_NAME}/tests/y%,%,$(wildcard ${PROJECT_NAME}/tests/y2*))
TEST_TARGETS = $(addprefix test-,${YEARS})

.PHONY: install env all render test lint new run ${TEST_TARGETS}

install: env
	${VENV_PY} -m pip install -r "${REQUIREMENTS}"

env:
	${PY} -m venv "${VENV}"

all: test render lint

# Copy static files, then insert one <li> per report before </ul> (portable: awk, no sed -i).
render:
	mkdir -p "${HTML_REPORT_PATH}"
	cp -r "${PROJECT_NAME}/${HTML_STATIC_PATH}"/* "${HTML_REPORT_PATH}/"
	links=""; \
	for report in $$(cd "${HTML_REPORT_PATH}" && ls | grep '^report'); do \
		links="$$links    <li><a href=\"$$report\">$$report</a></li>\n"; \
	done; \
	awk -v links="$$links" '/<\/ul>/ { printf "%s", links } { print }' \
		"${PROJECT_NAME}/${HTML_STATIC_PATH}/index.html" > "${HTML_REPORT_PATH}/index.html"
	echo open "${HTML_REPORT_PATH}/index.html"

test: ${TEST_TARGETS}

lint:
	PYTHONPATH="${_PYTHONPATH}:${PYTHONPATH}" ${PYLINT} ${PYLINT_OPTS} "${PROJECT_NAME}"

${TEST_TARGETS}: test-%:
	${PYTEST} ${PYTEST_OPTS} --html="${HTML_REPORT_PATH}/report-$*.html" "${PROJECT_NAME}/tests/y$*" || [ $$? -eq 5 ] # exit 5 = no tests collected

# Scaffold a day from the y0000/d00 template: make new YEAR=2026 DAY=1
new:
	@test -n "${YEAR}" -a -n "${DAY}" || { echo "usage: make new YEAR=2026 DAY=1"; exit 1; }
	@d=$$(printf '%02d' ${DAY}); \
	s="${PROJECT_NAME}/solutions/y${YEAR}/d$$d"; t="${PROJECT_NAME}/tests/y${YEAR}/d$$d"; \
	test ! -e "$$s" || { echo "$$s exists"; exit 1; }; \
	mkdir -p "$$s" "$$t"; touch "$$s/input.txt"; \
	for f in part1.py part2.py; do \
		sed "s/y0000\.d00/y${YEAR}.d$$d/g" "${PROJECT_NAME}/solutions/y0000/d00/$$f" > "$$s/$$f"; \
	done; \
	sed "s/y0000\.d00/y${YEAR}.d$$d/g" "${PROJECT_NAME}/tests/y0000/d00/test_y0000_d00.py" > "$$t/test_y${YEAR}_d$$d.py"; \
	echo "created $$s and $$t"

# Run one solution with profiler: make run YEAR=2023 DAY=2 PART=1
run:
	@test -n "${YEAR}" -a -n "${DAY}" -a -n "${PART}" || { echo "usage: make run YEAR=2026 DAY=1 PART=1"; exit 1; }
	@PYTHONPATH="${_PYTHONPATH}:${PYTHONPATH}" ${VENV_PY} "${PROJECT_NAME}/solutions/y${YEAR}/d$$(printf '%02d' ${DAY})/part${PART}.py"
