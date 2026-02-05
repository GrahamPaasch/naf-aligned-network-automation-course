.PHONY: test demo api-intent api-ui

test:
	pytest -q

demo:
	python -m naf_stack.demo

api-intent:
	uvicorn naf_stack.intent.api:app --reload --port 8001

api-ui:
	uvicorn naf_stack.presentation.api:app --reload --port 8000
