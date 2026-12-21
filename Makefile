.PHONY: generate-openapi generate-python install-python lint-python test-python clean help

# OpenAPI Generator version (official OpenAPITools/openapi-generator)
OPENAPI_GENERATOR_VERSION := 7.20.0
OPENAPI_GENERATOR_IMAGE := openapitools/openapi-generator-cli:v$(OPENAPI_GENERATOR_VERSION)
SERVER_DIR ?= ./biolevate-server

help:
	@echo "Available targets:"
	@echo "  generate-openapi  - Export the public OpenAPI spec from SERVER_DIR"
	@echo "  generate-python   - Generate Python client from OpenAPI spec"
	@echo "  install-python    - Install Python workspace (all packages)"
	@echo "  lint-python       - Lint and format Python code"
	@echo "  test-python       - Run Python tests"
	@echo "  clean             - Clean generated artifacts"

generate-openapi:
	cd "$(SERVER_DIR)" && ./gradlew generatePublicOpenApiSnapshot
	cp "$(SERVER_DIR)/build/client-contract/public-api.json" openapi/biolevate-api.json

# Generate the HTTPX client and preserve nullable fields and multipart streams.
generate-python:
	rm -rf python/client
	docker run --rm \
		-v $(PWD):/workspace \
		$(OPENAPI_GENERATOR_IMAGE) \
		generate \
		-c /workspace/tools/openapi-generator-config.yaml
	python3 tools/patch-generated-python.py

# Install Python workspace (all packages with dev dependencies)
install-python:
	cd python && uv sync --all-extras

# Lint and format Python code
lint-python:
	cd python && uv run ruff check --fix
	cd python && uv run ruff format

# Run Python tests
test-python:
	cd python && uv run pytest

# Clean generated artifacts
clean:
	rm -rf python/client
