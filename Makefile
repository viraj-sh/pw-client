.PHONY: requirements

requirements:
	uv export --extra api --no-dev --output-file requirements.txt
