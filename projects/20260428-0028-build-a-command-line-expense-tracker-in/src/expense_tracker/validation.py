"""
Data validation utilities for expense tracker.

This module provides validation functions for amounts, dates,
and other expense data fields.
"""

import re
import logging
from datetime import datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Any, Union


logger = logging.getLogger(__name__)


class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass


def validate_amount(amount: Any) -> float:
    """
    Validate and convert amount to positive decimal.
    
    Args:
        amount: Amount value to validate (can be string, int, float, or Decimal)
        
    Returns:
        float: Validated positive amount
        
    Raises:
        ValidationError: If amount is invalid or not positive
    """
    if amount is None:
        raise ValidationError("Amount cannot be None")
    
    try:
        # Handle string input
        if isinstance(amount, str):
            amount = amount.strip()
            if not amount:
                raise ValidationError("Amount cannot be empty")
            
            # Remove currency symbols and whitespace
            amount = re.sub(r'[$€£¥₹,\s]', '', amount)
            
            # Convert to Decimal for precise decimal handling
            decimal_amount = Decimal(amount)
        else:
            # Handle numeric input
            decimal_amount = Decimal(str(amount))
        
        # Check if positive
        if decimal_amount <= 0:
            raise ValidationError("Amount must be positive")
        
        # Check reasonable bounds (not too large)
        if decimal_amount > Decimal('999999999.99'):
            raise ValidationError("Amount is too large")
        
        # Ensure proper decimal precision with banker's rounding
        decimal_amount = decimal_amount.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        
        return float(decimal_amount)
        
    except (InvalidOperation, ValueError, TypeError) as e:
        logger.error(f"Amount validation failed for value: {amount}")
        raise ValidationError(f"Invalid amount format: {amount}") from e


def validate_date(date_str: Any) -> str:
    """
    Validate date format (YYYY-MM-DD).
    
    Args:
        date_str: Date string to validate
        
    Returns:
        str: Validated date string in YYYY-MM-DD format
        
    Raises:
        ValidationError: If date format is invalid
    """
    if date_str is None:
        raise ValidationError("Date cannot be None")
    
    if not isinstance(date_str, str):
        raise ValidationError("Date must be a string")
    
    date_str = date_str.strip()
    if not date_str:
        raise ValidationError("Date cannot be empty")
    
    # Check format with regex
    date_pattern = r'^\d{4}-\d{2}-\d{2}$'
    if not re.match(date_pattern, date_str):
        raise ValidationError("Date must be in YYYY-MM-DD format")
    
    # Validate actual date
    try:
        year, month, day = map(int, date_str.split('-'))
        datetime(year, month, day)
    except ValueError as e:
        logger.error(f"Date validation failed for: {date_str}")
        raise ValidationError(f"Invalid date: {date_str}") from e
    
    # Check reasonable bounds
    current_year = datetime.now().year
    if year < 1900 or year > current_year + 10:
        raise ValidationError(f"Year {year} is outside reasonable range")
    
    return date_str


def validate_description(description: Any) -> str:
    """
    Validate expense description.
    
    Args:
        description: Description to validate
        
    Returns:
        str: Validated description
        
    Raises:
        ValidationError: If description is invalid
    """
    if description is None:
        raise ValidationError("Description cannot be None")
    
    if not isinstance(description, str):
        raise ValidationError("Description must be a string")
    
    description = description.strip()
    if not description:
        raise ValidationError("Description cannot be empty")
    
    if len(description) > 500:
        raise ValidationError("Description cannot exceed 500 characters")
    
    # Sanitize potentially dangerous characters
    if any(char in description for char in ['<', '>', '&', '"', "'"]):
        logger.warning(f"Description contains potentially unsafe characters: {description[:50]}...")
    
    return description


def validate_category(category: Any) -> str:
    """
    Validate expense category.
    
    Args:
        category: Category to validate
        
    Returns:
        str: Validated category
        
    Raises:
        ValidationError: If category is invalid
    """
    if category is None:
        raise ValidationError("Category cannot be None")
    
    if not isinstance(category, str):
        raise ValidationError("Category must be a string")
    
    category = category.strip()
    if not category:
        raise ValidationError("Category cannot be empty")
    
    if len(category) > 100:
        raise ValidationError("Category cannot exceed 100 characters")
    
    # Sanitize category name
    if any(char in category for char in ['<', '>', '&', '"', "'"]):
        logger.warning(f"Category contains potentially unsafe characters: {category}")
    
    return category


def validate_expense_id(expense_id: Any) -> str:
    """
    Validate expense ID.
    
    Args:
        expense_id: ID to validate
        
    Returns:
        str: Validated ID
        
    Raises:
        ValidationError: If ID is invalid
    """
    if expense_id is None:
        raise ValidationError("ID cannot be None")
    
    if not isinstance(expense_id, str):
        raise ValidationError("ID must be a string")
    
    expense_id = expense_id.strip()
    if not expense_id:
        raise ValidationError("ID cannot be empty")
    
    # Check format (alphanumeric with hyphens/underscores)
    if not re.match(r'^[a-zA-Z0-9_-]+$', expense_id):
        raise ValidationError("ID can only contain letters, numbers, hyphens, and underscores")
    
    if len(expense_id) > 50:
        raise ValidationError("ID cannot exceed 50 characters")
    
    return expense_id


def validate_timestamp(timestamp_str: str) -> str:
    """
    Validate ISO timestamp format.
    
    Args:
        timestamp_str: Timestamp string to validate
        
    Returns:
        str: Validated timestamp string
        
    Raises:
        ValidationError: If timestamp format is invalid
    """
    if not isinstance(timestamp_str, str):
        raise ValidationError("Timestamp must be a string")
    
    try:
        # Handle both with and without timezone info
        if timestamp_str.endswith('Z'):
            datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
        else:
            datetime.fromisoformat(timestamp_str)
        return timestamp_str
    except ValueError as e:
        logger.error(f"Timestamp validation failed for: {timestamp_str}")
        raise ValidationError(f"Invalid timestamp format: {timestamp_str}") from e


def validate_positive_decimal(value: Any, field_name: str = "value") -> float:
    """
    Generic validation for positive decimal values.
    
    Args:
        value: Value to validate
        field_name: Name of the field for error messages
        
    Returns:
        float: Validated positive decimal value
        
    Raises:
        ValidationError: If value is invalid
    """
    if value is None:
        raise ValidationError(f"{field_name} cannot be None")
    
    try:
        if isinstance(value, str):
            value = value.strip()
            if not value:
                raise ValidationError(f"{field_name} cannot be empty")
            decimal_value = Decimal(value)
        else:
            decimal_value = Decimal(str(value))
        
        if decimal_value <= 0:
            raise ValidationError(f"{field_name} must be positive")
        
        # Apply proper rounding
        decimal_value = decimal_value.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        
        return float(decimal_value)
        
    except (InvalidOperation, ValueError, TypeError) as e:
        logger.error(f"{field_name} validation failed for value: {value}")
        raise ValidationError(f"Invalid {field_name} format: {value}") from e


def is_valid_amount(amount: Any) -> bool:
    """
    Check if amount is valid without raising exception.
    
    Args:
        amount: Amount to check
        
    Returns:
        bool: True if valid, False otherwise
    """
    try:
        validate_amount(amount)
        return True
    except ValidationError:
        return False


def is_valid_date(date_str: Any) -> bool:
    """
    Check if date is valid without raising exception.
    
    Args:
        date_str: Date string to check
        
    Returns:
        bool: True if valid, False otherwise
    """
    try:
        validate_date(date_str)
        return True
    except ValidationError:
        return False


def sanitize_input(value: Any) -> str:
    """
    Sanitize input by converting to string and stripping whitespace.
    
    Args:
        value: Value to sanitize
        
    Returns:
        str: Sanitized string value
    """
    if value is None:
        return ""
    
    # Convert to string and strip whitespace
    sanitized = str(value).strip()
    
    # Remove potentially dangerous characters for basic XSS prevention
    dangerous_chars = ['<', '>', '&', '"', "'", '\x00', '\r', '\n']
    for char in dangerous_chars:
        sanitized = sanitized.replace(char, '')
    
    return sanitized