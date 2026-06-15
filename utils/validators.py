"""
JSON Schema + Pydantic Validation Utilities
===========================================
Purpose:
- Provide reusable functions to validate API responses using JSON Schema.
- Can be used alongside or instead of Pydantic.
"""

import json
from pathlib import Path
from jsonschema import validate, ValidationError as JsonSchemaValidationError
from loguru import logger
from utils.exceptions import APIValidationError


def get_schema_path(schema_name: str) -> Path:
    """Returns the full path to a JSON schema file"""
    base_path = Path(__file__).parent / "schemas"
    return base_path / schema_name


def validate_json_schema(data: dict, schema_name: str):
    """
    Validate a dictionary against a JSON Schema file.
    
    Args:
        data: The response data to validate
        schema_name: Name of the schema file (e.g., 'booking_response_schema.json')
    """
    schema_path = get_schema_path(schema_name)
    
    if not schema_path.exists():
        raise FileNotFoundError(f"Schema file not found: {schema_path}")

    with open(schema_path, "r") as f:
        schema = json.load(f)

    try:
        validate(instance=data, schema=schema)
        logger.debug(f"JSON Schema validation passed for: {schema_name}")
    except JsonSchemaValidationError as e:
        logger.error(f"JSON Schema validation failed: {e.message}")
        raise APIValidationError(f"JSON Schema validation failed: {e.message}") from e


def validate_response_with_schema(response_data: dict, schema_name: str):
    """
    Convenience wrapper for validating API responses.
    """
    validate_json_schema(response_data, schema_name)