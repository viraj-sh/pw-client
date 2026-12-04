.PHONY: requirements

requirements:
	uv export --extra api --no-dev --no-emit-project --output-file ./src/requirements.txt
