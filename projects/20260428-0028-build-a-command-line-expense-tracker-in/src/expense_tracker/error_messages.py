"""
Error message system for expense tracker.

This module provides centralized error message management
and user-friendly error formatting.
"""

import logging
from typing import Dict, Any, Optional
from enum import Enum


logger = logging.getLogger(__name__)


class ErrorCode(Enum):
    """Error codes for different types of validation and system errors."""
    
    # Validation errors
    INVALID_AMOUNT = "INVALID_AMOUNT"
    INVALID_DATE = "INVALID_DATE"
    INVALID_CATEGORY = "INVALID_CATEGORY"
    INVALID_DESCRIPTION = "INVALID_DESCRIPTION"
    INVALID_ID = "INVALID_ID"
    INVALID_TIMESTAMP = "INVALID_TIMESTAMP"
    
    # Data errors
    MISSING_FIELD = "MISSING_FIELD"
    DUPLICATE_ID = "DUPLICATE_ID"
    NOT_FOUND = "NOT_FOUND"
    INVALID_FORMAT = "INVALID_FORMAT"
    
    # System errors
    FILE_ERROR = "FILE_ERROR"
    STORAGE_ERROR = "STORAGE_ERROR"
    PERMISSION_ERROR = "PERMISSION_ERROR"
    CORRUPTION_ERROR = "CORRUPTION_ERROR"
    
    # CLI errors
    INVALID_COMMAND = "INVALID_COMMAND"
    MISSING_ARGUMENT = "MISSING_ARGUMENT"
    INVALID_ARGUMENT = "INVALID_ARGUMENT"


class ErrorMessage:
    """Container for error message information."""
    
    def __init__(self, code: ErrorCode, message: str, details: Optional[str] = None,
                 field: Optional[str] = None, value: Optional[Any] = None):
        """
        Initialize error message.
        
        Args:
            code: Error code
            message: User-friendly error message
            details: Additional technical details
            field: Field name that caused the error
            value: Invalid value that caused the error
        """
        self.code = code
        self.message = message
        self.details = details
        self.field = field
        self.value = value
    
    def __str__(self) -> str:
        """Return formatted error message."""
        msg = self.message
        if self.field:
            msg = f"{self.field}: {msg}"
        if self.details:
            msg = f"{msg} ({self.details})"
        return msg
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary representation."""
        return {
            'code': self.code.value,
            'message': self.message,
            'details': self.details,
            'field': self.field,
            'value': str(self.value) if self.value is not None else None
        }


class ErrorMessageSystem:
    """Centralized error message management system."""
    
    # Error message templates
    MESSAGES = {
        ErrorCode.INVALID_AMOUNT: "Amount must be a positive number (e.g., 12.50)",
        ErrorCode.INVALID_DATE: "Date must be in YYYY-MM-DD format (e.g., 2024-01-15)",
        ErrorCode.INVALID_CATEGORY: "Category cannot be empty and must be less than 100 characters",
        ErrorCode.INVALID_DESCRIPTION: "Description cannot be empty and must be less than 500 characters",
        ErrorCode.INVALID_ID: "ID must contain only letters, numbers, hyphens, and underscores",
        ErrorCode.INVALID_TIMESTAMP: "Timestamp must be in ISO format",
        
        ErrorCode.MISSING_FIELD: "Required field is missing",
        ErrorCode.DUPLICATE_ID: "An expense with this ID already exists",
        ErrorCode.NOT_FOUND: "Expense not found",
        ErrorCode.INVALID_FORMAT: "Invalid data format",
        
        ErrorCode.FILE_ERROR: "File operation failed",
        ErrorCode.STORAGE_ERROR: "Storage operation failed",
        ErrorCode.PERMISSION_ERROR: "Permission denied",
        ErrorCode.CORRUPTION_ERROR: "Data corruption detected",
        
        ErrorCode.INVALID_COMMAND: "Invalid command",
        ErrorCode.MISSING_ARGUMENT: "Required argument is missing",
        ErrorCode.INVALID_ARGUMENT: "Invalid argument value"
    }
    
    @classmethod
    def create_error(cls, code: ErrorCode, field: Optional[str] = None,
                    value: Optional[Any] = None, details: Optional[str] = None) -> ErrorMessage:
        """
        Create an error message.
        
        Args:
            code: Error code
            field: Field name that caused the error
            value: Invalid value
            details: Additional details
            
        Returns:
            ErrorMessage instance
        """
        message = cls.MESSAGES.get(code, "Unknown error")
        return ErrorMessage(code, message, details, field, value)
    
    @classmethod
    def format_validation_error(cls, field: str, value: Any, reason: str) -> ErrorMessage:
        """
        Format a validation error message.
        
        Args:
            field: Field name
            value: Invalid value
            reason: Reason for validation failure
            
        Returns:
            ErrorMessage instance
        """
        # Determine error code based on field
        code_mapping = {
            'amount': ErrorCode.INVALID_AMOUNT,
            'date': ErrorCode.INVALID_DATE,
            'category': ErrorCode.INVALID_CATEGORY,
            'description': ErrorCode.INVALID_DESCRIPTION,
            'id': ErrorCode.INVALID_ID,
            'timestamp': ErrorCode.INVALID_TIMESTAMP
        }
        
        code = code_mapping.get(field.lower(), ErrorCode.INVALID_FORMAT)
        return cls.create_error(code, field, value, reason)
    
    @classmethod
    def format_cli_error(cls, command: str, argument: Optional[str] = None,
                        reason: Optional[str] = None) -> ErrorMessage:
        """
        Format a CLI error message.
        
        Args:
            command: Command that failed
            argument: Specific argument that caused the error
            reason: Reason for the error
            
        Returns:
            ErrorMessage instance
        """
        if argument:
            code = ErrorCode.INVALID_ARGUMENT
            details = f"Command: {command}, Argument: {argument}"
        else:
            code = ErrorCode.INVALID_COMMAND
            details = f"Command: {command}"
        
        if reason:
            details = f"{details}, Reason: {reason}"
        
        return cls.create_error(code, details=details)
    
    @classmethod
    def format_storage_error(cls, operation: str, path: Optional[str] = None,
                           reason: Optional[str] = None) -> ErrorMessage:
        """
        Format a storage error message.
        
        Args:
            operation: Storage operation that failed
            path: File path involved
            reason: Reason for the error
            
        Returns:
            ErrorMessage instance
        """
        details = f"Operation: {operation}"
        if path:
            details = f"{details}, Path: {path}"
        if reason:
            details = f"{details}, Reason: {reason}"
        
        return cls.create_error(ErrorCode.STORAGE_ERROR, details=details)
    
    @classmethod
    def get_help_message(cls, error_code: ErrorCode) -> str:
        """
        Get helpful suggestions for fixing an error.
        
        Args:
            error_code: Error code to get help for
            
        Returns:
            Help message string
        """
        help_messages = {
            ErrorCode.INVALID_AMOUNT: (
                "Examples of valid amounts:\n"
                "  - 12.50\n"
                "  - $25.99\n"
                "  - 100\n"
                "Amounts must be positive numbers."
            ),
            ErrorCode.INVALID_DATE: (
                "Examples of valid dates:\n"
                "  - 2024-01-15\n"
                "  - 2024-12-31\n"
                "Date must be in YYYY-MM-DD format."
            ),
            ErrorCode.INVALID_CATEGORY: (
                "Examples of valid categories:\n"
                "  - Food\n"
                "  - Transportation\n"
                "  - Entertainment\n"
                "Categories must be 1-100 characters long."
            ),
            ErrorCode.INVALID_DESCRIPTION: (
                "Examples of valid descriptions:\n"
                "  - Lunch at restaurant\n"
                "  - Gas for car\n"
                "  - Movie tickets\n"
                "Descriptions must be 1-500 characters long."
            ),
            ErrorCode.MISSING_ARGUMENT: (
                "Make sure to provide all required arguments.\n"
                "Use --help to see command usage."
            ),
            ErrorCode.INVALID_COMMAND: (
                "Available commands:\n"
                "  - add: Add a new expense\n"
                "  - list: List expenses\n"
                "  - delete: Delete an expense\n"
                "Use --help for more information."
            )
        }
        
        return help_messages.get(error_code, "No additional help available.")


class ValidationErrorCollector:
    """Collects multiple validation errors for batch reporting."""
    
    def __init__(self):
        """Initialize empty error collector."""
        self.errors: list[ErrorMessage] = []
    
    def add_error(self, error: ErrorMessage) -> None:
        """
        Add an error to the collection.
        
        Args:
            error: ErrorMessage to add
        """
        self.errors.append(error)
        logger.debug(f"Added validation error: {error.code.value}")
    
    def add_validation_error(self, field: str, value: Any, reason: str) -> None:
        """
        Add a validation error.
        
        Args:
            field: Field name
            value: Invalid value
            reason: Reason for validation failure
        """
        error = ErrorMessageSystem.format_validation_error(field, value, reason)
        self.add_error(error)
    
    def has_errors(self) -> bool:
        """
        Check if there are any errors.
        
        Returns:
            True if there are errors, False otherwise
        """
        return len(self.errors) > 0
    
    def get_error_count(self) -> int:
        """
        Get the number of errors.
        
        Returns:
            Number of errors
        """
        return len(self.errors)
    
    def get_errors(self) -> list[ErrorMessage]:
        """
        Get all errors.
        
        Returns:
            List of ErrorMessage instances
        """
        return self.errors.copy()
    
    def get_error_summary(self) -> str:
        """
        Get a formatted summary of all errors.
        
        Returns:
            Formatted error summary string
        """
        if not self.errors:
            return "No errors"
        
        if len(self.errors) == 1:
            return f"Error: {self.errors[0]}"
        
        summary = f"Found {len(self.errors)} errors:\n"
        for i, error in enumerate(self.errors, 1):
            summary += f"  {i}. {error}\n"
        
        return summary.rstrip()
    
    def clear(self) -> None:
        """Clear all errors."""
        self.errors.clear()
        logger.debug("Cleared validation errors")
    
    def to_dict_list(self) -> list[Dict[str, Any]]:
        """
        Convert errors to list of dictionaries.
        
        Returns:
            List of error dictionaries
        """
        return [error.to_dict() for error in self.errors]


def format_user_friendly_error(error: Exception, context: Optional[str] = None) -> str:
    """
    Format an exception as a user-friendly error message.
    
    Args:
        error: Exception to format
        context: Optional context information
        
    Returns:
        User-friendly error message
    """
    error_type = type(error).__name__
    error_msg = str(error)
    
    # Handle common error types
    if "ValidationError" in error_type:
        prefix = "Invalid input"
    elif "FileNotFoundError" in error_type:
        prefix = "File not found"
    elif "PermissionError" in error_type:
        prefix = "Permission denied"
    elif "JSONDecodeError" in error_type:
        prefix = "Invalid data format"
    else:
        prefix = "Error"
    
    formatted = f"{prefix}: {error_msg}"
    
    if context:
        formatted = f"{formatted} (Context: {context})"
    
    logger.error(f"Formatted error: {formatted}")
    return formatted


def suggest_fix(error_code: ErrorCode, field: Optional[str] = None,
               value: Optional[Any] = None) -> str:
    """
    Suggest a fix for a specific error.
    
    Args:
        error_code: Error code
        field: Field that caused the error
        value: Invalid value
        
    Returns:
        Suggestion string
    """
    suggestions = {
        ErrorCode.INVALID_AMOUNT: "Try using a positive number like 12.50 or $25.99",
        ErrorCode.INVALID_DATE: "Use YYYY-MM-DD format like 2024-01-15",
        ErrorCode.INVALID_CATEGORY: "Use a short descriptive name like 'Food' or 'Transport'",
        ErrorCode.INVALID_DESCRIPTION: "Provide a brief description of the expense",
        ErrorCode.MISSING_FIELD: f"Make sure to provide the {field} field" if field else "Provide all required fields",
        ErrorCode.DUPLICATE_ID: "Use a different ID or let the system generate one automatically",
        ErrorCode.NOT_FOUND: "Check the expense ID and try again"
    }
    
    suggestion = suggestions.get(error_code, "Please check your input and try again")
    
    if field and value is not None:
        suggestion = f"{suggestion} (Current value: '{value}')"
    
    return suggestion