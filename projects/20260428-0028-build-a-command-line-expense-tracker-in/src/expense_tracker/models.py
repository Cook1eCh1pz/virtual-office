"""
Data models for expense tracker.

This module defines the core data structures and models
for expense management.
"""

import uuid
import logging
from datetime import datetime
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, asdict

from .validation import (
    validate_amount, validate_date, validate_description,
    validate_category, validate_expense_id, validate_timestamp, ValidationError
)


logger = logging.getLogger(__name__)


@dataclass
class Expense:
    """Data model for an individual expense entry."""
    
    id: str
    amount: float
    description: str
    category: str
    date: str
    created_at: str
    updated_at: Optional[str] = None
    
    @classmethod
    def create(cls, amount: Any, description: str, category: str, date: str, 
               expense_id: Optional[str] = None) -> 'Expense':
        """
        Create a new expense with validation.
        
        Args:
            amount: Expense amount
            description: Expense description
            category: Expense category
            date: Expense date (YYYY-MM-DD)
            expense_id: Optional custom ID, generates UUID if not provided
            
        Returns:
            Expense: New validated expense instance
            
        Raises:
            ValidationError: If any field is invalid
        """
        try:
            # Generate ID if not provided
            if expense_id is None:
                expense_id = str(uuid.uuid4())
            
            # Validate all fields
            validated_id = validate_expense_id(expense_id)
            validated_amount = validate_amount(amount)
            validated_description = validate_description(description)
            validated_category = validate_category(category)
            validated_date = validate_date(date)
            
            # Create timestamp
            created_at = datetime.now().isoformat()
            
            expense = cls(
                id=validated_id,
                amount=validated_amount,
                description=validated_description,
                category=validated_category,
                date=validated_date,
                created_at=created_at
            )
            
            logger.debug(f"Created new expense: {expense.id}")
            return expense
            
        except Exception as e:
            logger.error(f"Failed to create expense: {e}")
            raise
    
    def update(self, amount: Optional[Any] = None, description: Optional[str] = None,
               category: Optional[str] = None, date: Optional[str] = None) -> 'Expense':
        """
        Update expense fields with validation.
        
        Args:
            amount: New amount (optional)
            description: New description (optional)
            category: New category (optional)
            date: New date (optional)
            
        Returns:
            Expense: Updated expense instance
            
        Raises:
            ValidationError: If any field is invalid
        """
        try:
            # Use existing values if not provided
            new_amount = validate_amount(amount) if amount is not None else self.amount
            new_description = validate_description(description) if description is not None else self.description
            new_category = validate_category(category) if category is not None else self.category
            new_date = validate_date(date) if date is not None else self.date
            
            # Update timestamp
            updated_at = datetime.now().isoformat()
            
            updated_expense = Expense(
                id=self.id,
                amount=new_amount,
                description=new_description,
                category=new_category,
                date=new_date,
                created_at=self.created_at,
                updated_at=updated_at
            )
            
            logger.debug(f"Updated expense: {self.id}")
            return updated_expense
            
        except Exception as e:
            logger.error(f"Failed to update expense {self.id}: {e}")
            raise
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert expense to dictionary."""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Expense':
        """
        Create expense from dictionary with validation.
        
        Args:
            data: Dictionary containing expense data
            
        Returns:
            Expense: Expense instance
            
        Raises:
            ValidationError: If data is invalid
        """
        if not isinstance(data, dict):
            raise ValidationError("Data must be a dictionary")
        
        required_fields = ['id', 'amount', 'description', 'category', 'date', 'created_at']
        
        # Check required fields
        missing_fields = [field for field in required_fields if field not in data]
        if missing_fields:
            raise ValidationError(f"Missing required fields: {missing_fields}")
        
        try:
            # Validate fields
            validated_id = validate_expense_id(data['id'])
            validated_amount = validate_amount(data['amount'])
            validated_description = validate_description(data['description'])
            validated_category = validate_category(data['category'])
            validated_date = validate_date(data['date'])
            
            # Validate timestamps
            validated_created_at = validate_timestamp(data['created_at'])
            validated_updated_at = None
            if 'updated_at' in data and data['updated_at'] is not None:
                validated_updated_at = validate_timestamp(data['updated_at'])
            
            expense = cls(
                id=validated_id,
                amount=validated_amount,
                description=validated_description,
                category=validated_category,
                date=validated_date,
                created_at=validated_created_at,
                updated_at=validated_updated_at
            )
            
            logger.debug(f"Created expense from dict: {expense.id}")
            return expense
            
        except Exception as e:
            logger.error(f"Failed to create expense from dict: {e}")
            raise
    
    def __str__(self) -> str:
        """String representation of expense."""
        return f"Expense({self.id}: ${self.amount:.2f} - {self.description} [{self.category}] on {self.date})"
    
    def __repr__(self) -> str:
        """Detailed string representation."""
        return (f"Expense(id='{self.id}', amount={self.amount}, "
                f"description='{self.description}', category='{self.category}', "
                f"date='{self.date}', created_at='{self.created_at}', "
                f"updated_at={self.updated_at})")


@dataclass
class ExpenseCollection:
    """Collection of expenses with utility methods."""
    
    expenses: List[Expense]
    
    def __init__(self, expenses: Optional[List[Expense]] = None):
        """Initialize collection with optional list of expenses."""
        self.expenses = expenses or []
        logger.debug(f"Initialized expense collection with {len(self.expenses)} expenses")
    
    def add_expense(self, expense: Expense) -> None:
        """
        Add an expense to the collection.
        
        Args:
            expense: Expense instance to add
            
        Raises:
            ValidationError: If expense is invalid or ID already exists
        """
        if not isinstance(expense, Expense):
            raise ValidationError("Must provide Expense instance")
        
        # Check for duplicate IDs
        if any(e.id == expense.id for e in self.expenses):
            raise ValidationError(f"Expense with ID {expense.id} already exists")
        
        self.expenses.append(expense)
        logger.debug(f"Added expense to collection: {expense.id}")
    
    def remove_expense(self, expense_id: str) -> bool:
        """
        Remove expense by ID.
        
        Args:
            expense_id: ID of expense to remove
            
        Returns:
            bool: True if expense was removed, False if not found
        """
        if not expense_id or not isinstance(expense_id, str):
            logger.warning("Invalid expense ID provided for removal")
            return False
        
        for i, expense in enumerate(self.expenses):
            if expense.id == expense_id:
                del self.expenses[i]
                logger.debug(f"Removed expense from collection: {expense_id}")
                return True
        
        logger.debug(f"Expense not found for removal: {expense_id}")
        return False
    
    def get_expense(self, expense_id: str) -> Optional[Expense]:
        """
        Get expense by ID.
        
        Args:
            expense_id: ID of expense to retrieve
            
        Returns:
            Expense instance if found, None otherwise
        """
        if not expense_id or not isinstance(expense_id, str):
            return None
        
        for expense in self.expenses:
            if expense.id == expense_id:
                return expense
        return None
    
    def update_expense(self, expense_id: str, **kwargs) -> bool:
        """
        Update expense by ID.
        
        Args:
            expense_id: ID of expense to update
            **kwargs: Fields to update
            
        Returns:
            bool: True if expense was updated, False if not found
        """
        if not expense_id or not isinstance(expense_id, str):
            logger.warning("Invalid expense ID provided for update")
            return False
        
        for i, expense in enumerate(self.expenses):
            if expense.id == expense_id:
                try:
                    self.expenses[i] = expense.update(**kwargs)
                    logger.debug(f"Updated expense in collection: {expense_id}")
                    return True
                except ValidationError as e:
                    logger.error(f"Failed to update expense {expense_id}: {e}")
                    raise
        
        logger.debug(f"Expense not found for update: {expense_id}")
        return False
    
    def filter_by_category(self, category: str) -> List[Expense]:
        """
        Filter expenses by category.
        
        Args:
            category: Category to filter by
            
        Returns:
            List of expenses in the specified category
        """
        if not category or not isinstance(category, str):
            return []
        
        return [e for e in self.expenses if e.category.lower() == category.lower()]
    
    def filter_by_date_range(self, start_date: str, end_date: str) -> List[Expense]:
        """
        Filter expenses by date range.
        
        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            
        Returns:
            List of expenses within the date range
        """
        try:
            # Validate date formats
            validate_date(start_date)
            validate_date(end_date)
            
            if start_date > end_date:
                logger.warning(f"Start date {start_date} is after end date {end_date}")
                return []
            
            return [e for e in self.expenses if start_date <= e.date <= end_date]
            
        except ValidationError as e:
            logger.error(f"Invalid date range for filtering: {e}")
            return []
    
    def get_total_amount(self) -> float:
        """
        Get total amount of all expenses.
        
        Returns:
            Total amount as float
        """
        total = sum(e.amount for e in self.expenses)
        return round(total, 2)  # Ensure proper decimal precision
    
    def get_categories(self) -> List[str]:
        """
        Get unique categories.
        
        Returns:
            Sorted list of unique categories
        """
        categories = list(set(e.category for e in self.expenses))
        return sorted(categories)
    
    def sort_by_date(self, reverse: bool = False) -> None:
        """
        Sort expenses by date.
        
        Args:
            reverse: If True, sort in descending order
        """
        self.expenses.sort(key=lambda e: e.date, reverse=reverse)
        logger.debug(f"Sorted expenses by date (reverse={reverse})")
    
    def sort_by_amount(self, reverse: bool = False) -> None:
        """
        Sort expenses by amount.
        
        Args:
            reverse: If True, sort in descending order
        """
        self.expenses.sort(key=lambda e: e.amount, reverse=reverse)
        logger.debug(f"Sorted expenses by amount (reverse={reverse})")
    
    def to_dict_list(self) -> List[Dict[str, Any]]:
        """Convert collection to list of dictionaries."""
        return [expense.to_dict() for expense in self.expenses]
    
    @classmethod
    def from_dict_list(cls, data_list: List[Dict[str, Any]]) -> 'ExpenseCollection':
        """
        Create collection from list of dictionaries.
        
        Args:
            data_list: List of expense dictionaries
            
        Returns:
            ExpenseCollection instance
            
        Raises:
            ValidationError: If any expense data is invalid
        """
        if not isinstance(data_list, list):
            raise ValidationError("Data must be a list")
        
        try:
            expenses = [Expense.from_dict(data) for data in data_list]
            collection = cls(expenses)
            logger.debug(f"Created collection from dict list with {len(expenses)} expenses")
            return collection
        except Exception as e:
            logger.error(f"Failed to create collection from dict list: {e}")
            raise
    
    def __len__(self) -> int:
        """Return number of expenses."""
        return len(self.expenses)
    
    def __iter__(self):
        """Make collection iterable."""
        return iter(self.expenses)
    
    def __getitem__(self, index):
        """Allow indexing."""
        return self.expenses[index]