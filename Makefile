.PHONY: setup test run architecture pdf git-history clean

setup:
	python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

test:
	PYTHONPATH=. .venv/bin/pytest tests/ --json-report --json-report-file=docs/test_report.json -v

run:
	PYTHONPATH=. .venv/bin/python3 scripts/run_anomaly_detector.py

architecture:
	.venv/bin/python3 scripts/generate_architecture.py

pdf:
	npx -y markdown-pdf -s /Users/nadeemtheba/Job_Hunt_2026/01_Master_Docs/resume_style.css --paper-border 4mm README.md -o docs/architecture.pdf

git-history:
	.venv/bin/python3 scripts/generate_git_history.py

clean:
	rm -rf .pytest_cache __pycache__ docs/test_report.json
