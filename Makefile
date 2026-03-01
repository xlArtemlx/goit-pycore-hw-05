VENV = venv
PYTHON = $(VENV)/bin/python
PIP = $(VENV)/bin/pip

level ?= error

.PHONY: venv install run clean

venv:
	python3 -m venv $(VENV)

install: venv
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

parse-logs:
	$(PYTHON) parse-logs.py logs.txt

parse-logs-level:
	$(PYTHON) parse-logs.py logs.txt $(level)

home-work:
	$(PYTHON) hw-05.py

start-bot:
	$(PYTHON) cli-bot.py

clean:
	rm -rf $(VENV)