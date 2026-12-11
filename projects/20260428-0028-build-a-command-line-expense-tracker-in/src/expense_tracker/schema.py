"""
JSON schema definitions for expense data.

This module defines the JSON schema for validating expense data structure
and provides utilities for schema validation.
"""

import json
from typing import Dict, Any

# JSON Schema for individual expense entry
EXPENSE_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {
            "type": "string",
            "description": "Unique identifier for the expense"
        },
        "amount": {
            "type": "number",
            "minimum": 0.01,
            "description": "Expense amount (positive decimal)"
        },
        "description": {
            "type": "string",
            "minLength": 1,
            "maxLength": 500,
            "description": "Description of the expense"
        },
        "category": {
            "type": "string",
            "minLength": 1,
            "maxLength": 100,
            "description": "Expense category"
        },
        "date": {
            "type": "string",
            "pattern": "^\\d{4}-\\d{2}-\\d{2}$",
            "description": "Date in YYYY-MM-DD format"
        },
        "created_at": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp when expense was created"
        },
        "updated_at": {
            "type": ["string", "null"],
            "format": "date-time",
            "description": "Timestamp when expense was last updated"
        }
    },
    "required": ["id", "amount", "description", "category", "date", "created_at"],
    "additionalProperties": False
}

# JSON Schema for the complete expenses data file
EXPENSES_FILE_SCHEMA = {
    "type": "object",
    "properties": {
        "version": {
            "type": "string",
            "description": "Schema version for compatibility"
        },
        "created_at": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp when file was created"
        },
        "last_modified": {
            "type": "string",
            "format": "date-time",
            "description": "Timestamp when file was last modified"
        },
        "expenses": {
            "type": "array",
            "items": EXPENSE_SCHEMA,
            "description": "Array of expense entries"
        },
        "metadata": {
            "type": "object",
            "properties": {
                "total_expenses": {
                    "type": "integer",
                    "minimum": 0,
                    "description": "Total number of expenses"
                },
                "checksum": {
                    "type": "string",
                    "description": "Data integrity checksum"
                }
            },
            "additionalProperties": True
        }
    },
    "required": ["version", "created_at", "expenses"],
    "additionalProperties": False
}

def get_expense_schema() -> Dict[str, Any]:
    """Return the JSON schema for a single expense entry."""
    return EXPENSE_SCHEMA.copy()

def get_file_schema() -> Dict[str, Any]:
    """Return the JSON schema for the complete expenses file."""
    return EXPENSES_FILE_SCHEMA.copy()

def validate_expense_data(data: Dict[str, Any]) -> bool:
    """
    Validate expense data against the schema.
    
    Args:
        data: Dictionary containing expense data to validate
        
    Returns:
        bool: True if data is valid, False otherwise
    """
    try:
        import jsonschema
        jsonschema.validate(data, EXPENSE_SCHEMA)
        return True
    except (jsonschema.ValidationError, jsonschema.SchemaError):
        return False
    except ImportError:
        # Fallback validation if jsonschema is not available
        return _basic_validation(data)

def validate_file_data(data: Dict[str, Any]) -> bool:
    """
    Validate complete file data against the schema.
    
    Args:
        data: Dictionary containing complete file data to validate
        
    Returns:
        bool: True if data is valid, False otherwise
    """
    try:
        import jsonschema
        jsonschema.validate(data, EXPENSES_FILE_SCHEMA)
        return True
    except (jsonschema.ValidationError, jsonschema.SchemaError):
        return False
    except ImportError:
        # Fallback validation if jsonschema is not available
        return _basic_file_validation(data)

def _basic_validation(data: Dict[str, Any]) -> bool:
    """Basic validation without jsonschema library."""
    required_fields = ["id", "amount", "description", "category", "date", "created_at"]
    
    if not isinstance(data, dict):
        return False
    
    for field in required_fields:
        if field not in data:
            return False
    
    # Validate amount is positive number
    if not isinstance(data["amount"], (int, float)) or data["amount"] <= 0:
        return False
    
    # Validate strings are not empty
    string_fields = ["id", "description", "category", "date", "created_at"]
    for field in string_fields:
        if not isinstance(data[field], str) or not data[field].strip():
            return False
    
    return True

def _basic_file_validation(data: Dict[str, Any]) -> bool:
    """Basic file validation without jsonschema library."""
    if not isinstance(data, dict):
        return False
    
    required_fields = ["version", "created_at", "expenses"]
    for field in required_fields:
        if field not in data:
            return False
    
    if not isinstance(data["expenses"], list):
        return False
    
    # Validate each expense
    for expense in data["expenses"]:
        if not _basic_validation(expense):
            return False
    
    return True