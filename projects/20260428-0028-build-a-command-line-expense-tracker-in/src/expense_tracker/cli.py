"""
CLI command structure and parsing for expense tracker.

This module provides the command-line interface for adding expenses,
including command parsing, validation, and user feedback.
"""

import argparse
import sys
import logging
from datetime import datetime
from typing import Optional, List, Dict, Any

from .models import Expense, ExpenseCollection
from .storage import ExpenseStorage
from .validation import ValidationError
from .error_messages import (
    ErrorMessageSystem, ValidationErrorCollector, ErrorCode,
    format_user_friendly_error, suggest_fix
)


logger = logging.getLogger(__name__)


class CLIError(Exception):
    """Custom exception for CLI-specific errors."""
    pass


class ExpenseCommandParser:
    """Parser for expense-related CLI commands."""
    
    def __init__(self):
        """Initialize the command parser."""
        self.parser = self._create_parser()
        self.error_collector = ValidationErrorCollector()
        logger.debug("Initialized ExpenseCommandParser")
    
    def _create_parser(self) -> argparse.ArgumentParser:
        """
        Create the main argument parser.
        
        Returns:
            Configured ArgumentParser instance
        """
        parser = argparse.ArgumentParser(
            prog='expense-tracker',
            description='CLI Expense Tracker - Track your expenses from the command line',
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  expense-tracker add 12.50 "Lunch" --category Food --date 2024-01-15
  expense-tracker add 25.99 "Gas" -c Transportation
  expense-tracker add 100 "Groceries" --category Food --date today
            """
        )
        
        # Add subcommands
        subparsers = parser.add_subparsers(dest='command', help='Available commands')
        
        # Add expense command
        self._add_expense_subparser(subparsers)
        
        return parser
    
    def _add_expense_subparser(self, subparsers) -> None:
        """
        Add the 'add' subcommand parser.
        
        Args:
            subparsers: Subparser group to add to
        """
        add_parser = subparsers.add_parser(
            'add',
            help='Add a new expense',
            description='Add a new expense entry',
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  add 12.50 "Lunch at cafe" --category Food
  add 25.99 "Gas for car" -c Transportation --date 2024-01-15
  add 100 "Weekly groceries" --category Food --date today
            """
        )
        
        # Required arguments
        add_parser.add_argument(
            'amount',
            type=str,
            help='Expense amount (e.g., 12.50, $25.99)'
        )
        
        add_parser.add_argument(
            'description',
            type=str,
            help='Expense description (e.g., "Lunch at restaurant")'
        )
        
        # Optional arguments
        add_parser.add_argument(
            '-c', '--category',
            type=str,
            required=True,
            help='Expense category (e.g., Food, Transportation, Entertainment)'
        )
        
        add_parser.add_argument(
            '-d', '--date',
            type=str,
            default=None,
            help='Expense date in YYYY-MM-DD format (default: today)'
        )
        
        add_parser.add_argument(
            '--id',
            type=str,
            default=None,
            help='Custom expense ID (optional, auto-generated if not provided)'
        )
        
        add_parser.add_argument(
            '-v', '--verbose',
            action='store_true',
            help='Show detailed output'
        )
    
    def parse_args(self, args: Optional[List[str]] = None) -> argparse.Namespace:
        """
        Parse command line arguments.
        
        Args:
            args: Optional list of arguments (uses sys.argv if None)
            
        Returns:
            Parsed arguments namespace
            
        Raises:
            CLIError: If parsing fails
        """
        try:
            parsed_args = self.parser.parse_args(args)
            logger.debug(f"Parsed CLI args: {parsed_args}")
            return parsed_args
        except SystemExit as e:
            if e.code != 0:
                raise CLIError("Invalid command line arguments") from e
            raise
    
    def validate_add_command(self, args: argparse.Namespace) -> Dict[str, Any]:
        """
        Validate arguments for the add command.
        
        Args:
            args: Parsed command arguments
            
        Returns:
            Dictionary of validated expense data
            
        Raises:
            ValidationError: If validation fails
        """
        self.error_collector.clear()
        validated_data = {}
        
        # Validate amount
        try:
            from .validation import validate_amount
            validated_data['amount'] = validate_amount(args.amount)
        except ValidationError as e:
            self.error_collector.add_validation_error('amount', args.amount, str(e))
        
        # Validate description
        try:
            from .validation import validate_description
            validated_data['description'] = validate_description(args.description)
        except ValidationError as e:
            self.error_collector.add_validation_error('description', args.description, str(e))
        
        # Validate category
        try:
            from .validation import validate_category
            validated_data['category'] = validate_category(args.category)
        except ValidationError as e:
            self.error_collector.add_validation_error('category', args.category, str(e))
        
        # Validate date
        date_value = args.date
        if date_value is None or date_value.lower() == 'today':
            date_value = datetime.now().strftime('%Y-%m-%d')
        
        try:
            from .validation import validate_date
            validated_data['date'] = validate_date(date_value)
        except ValidationError as e:
            self.error_collector.add_validation_error('date', date_value, str(e))
        
        # Validate ID if provided
        if args.id is not None:
            try:
                from .validation import validate_expense_id
                validated_data['id'] = validate_expense_id(args.id)
            except ValidationError as e:
                self.error_collector.add_validation_error('id', args.id, str(e))
        else:
            validated_data['id'] = None
        
        # Check for validation errors
        if self.error_collector.has_errors():
            error_summary = self.error_collector.get_error_summary()
            logger.error(f"Validation failed: {error_summary}")
            raise ValidationError(error_summary)
        
        logger.debug(f"Validated expense data: {validated_data}")
        return validated_data


class ExpenseCLI:
    """Main CLI application for expense management."""
    
    def __init__(self, storage_path: Optional[str] = None):
        """
        Initialize the CLI application.
        
        Args:
            storage_path: Optional path to storage file
        """
        self.parser = ExpenseCommandParser()
        self.storage = ExpenseStorage(storage_path)
        logger.debug("Initialized ExpenseCLI")
    
    def run(self, args: Optional[List[str]] = None) -> int:
        """
        Run the CLI application.
        
        Args:
            args: Optional command line arguments
            
        Returns:
            Exit code (0 for success, non-zero for error)
        """
        try:
            parsed_args = self.parser.parse_args(args)
            
            if parsed_args.command == 'add':
                return self._handle_add_command(parsed_args)
            else:
                print("Error: No command specified. Use --help for usage information.")
                return 1
                
        except CLIError as e:
            print(f"CLI Error: {e}")
            return 1
        except KeyboardInterrupt:
            print("\nOperation cancelled by user.")
            return 130
        except Exception as e:
            error_msg = format_user_friendly_error(e, "CLI operation")
            print(f"Unexpected error: {error_msg}")
            logger.exception("Unexpected error in CLI")
            return 1
    
    def _handle_add_command(self, args: argparse.Namespace) -> int:
        """
        Handle the add expense command.
        
        Args:
            args: Parsed command arguments
            
        Returns:
            Exit code
        """
        try:
            # Validate command arguments
            validated_data = self.parser.validate_add_command(args)
            
            # Create expense
            expense = Expense.create(
                amount=validated_data['amount'],
                description=validated_data['description'],
                category=validated_data['category'],
                date=validated_data['date'],
                expense_id=validated_data['id']
            )
            
            # Store expense
            success = self._store_expense(expense)
            
            if success:
                self._show_success_message(expense, args.verbose)
                return 0
            else:
                print("Error: Failed to store expense")
                return 1
                
        except ValidationError as e:
            self._show_validation_errors(str(e))
            return 1
        except Exception as e:
            error_msg = format_user_friendly_error(e, "adding expense")
            print(f"Error: {error_msg}")
            logger.exception("Error in add command")
            return 1
    
    def _store_expense(self, expense: Expense) -> bool:
        """
        Store an expense using the storage system.
        
        Args:
            expense: Expense to store
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Load existing expenses
            data = self.storage.load_data()
            if data is None:
                from datetime import datetime as _dt
                now = _dt.now().isoformat()
                data = {"version": "1.0", "created_at": now, "last_modified": now, "expenses": [], "metadata": {"total_expenses": 0, "checksum": ""}}
            collection = ExpenseCollection.from_dict_list(data.get("expenses", []))

            # Add new expense
            collection.add_expense(expense)

            # Save updated collection
            data["expenses"] = collection.to_dict_list()
            self.storage.save_data(data)
            
            logger.info(f"Successfully stored expense: {expense.id}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to store expense: {e}")
            return False
    
    def _show_success_message(self, expense: Expense, verbose: bool = False) -> None:
        """
        Show success message after adding expense.
        
        Args:
            expense: Added expense
            verbose: Whether to show detailed information
        """
        print("OK Expense added successfully!")
        
        if verbose:
            print(f"  ID: {expense.id}")
            print(f"  Amount: ${expense.amount:.2f}")
            print(f"  Description: {expense.description}")
            print(f"  Category: {expense.category}")
            print(f"  Date: {expense.date}")
            print(f"  Created: {expense.created_at}")
        else:
            print(f"  ${expense.amount:.2f} - {expense.description} [{expense.category}] on {expense.date}")
    
    def _show_validation_errors(self, error_message: str) -> None:
        """
        Show validation errors with helpful suggestions.
        
        Args:
            error_message: Error message to display
        """
        print("Validation Error:")
        print(error_message)
        print()
        print("Need help? Here are some examples:")
        print("  expense-tracker add 12.50 \"Lunch\" --category Food")
        print("  expense-tracker add 25.99 \"Gas\" -c Transportation --date 2024-01-15")
        print("  expense-tracker add 100 \"Groceries\" --category Food --date today")


def create_cli_app(storage_path: Optional[str] = None) -> ExpenseCLI:
    """
    Create a CLI application instance.
    
    Args:
        storage_path: Optional path to storage file
        
    Returns:
        ExpenseCLI instance
    """
    return ExpenseCLI(storage_path)


def main(args: Optional[List[str]] = None) -> int:
    """
    Main entry point for the CLI application.
    
    Args:
        args: Optional command line arguments
        
    Returns:
        Exit code
    """
    # Set up logging
    logging.basicConfig(
        level=logging.WARNING,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Create and run CLI app
    app = create_cli_app()
    return app.run(args)


if __name__ == '__main__':
    sys.exit(main())