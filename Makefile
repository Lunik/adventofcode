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

.PHONY: install env all render test lint ${TEST_TARGETS}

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
	awk -v links="$$links" '/<\/ul>/ { printf "%b", links } { print }' \
		"${PROJECT_NAME}/${HTML_STATIC_PATH}/index.html" > "${HTML_REPORT_PATH}/index.html"
	echo open "${HTML_REPORT_PATH}/index.html"

test: ${TEST_TARGETS}

lint:
	PYTHONPATH="${_PYTHONPATH}:${PYTHONPATH}" ${PYLINT} ${PYLINT_OPTS} "${PROJECT_NAME}"

${TEST_TARGETS}: test-%:
	${PYTEST} ${PYTEST_OPTS} --html="${HTML_REPORT_PATH}/report-$*.html" "${PROJECT_NAME}/tests/y$*"
