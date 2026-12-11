#!/usr/bin/env python3
"""
Command-Line Habit Tracker
Main entry point for the habit tracking application.
"""

import sys
import argparse
from typing import List, Optional
from .commands import add_habit, list_habits, mark_done, show_weekly
from .storage import HabitStorage
from .models import HabitTracker


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        prog='habits',
        description='Command-line habit tracker',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  habits add "Read for 30 minutes"
  habits add Exercise
  habits done "Read for 30 minutes"
  habits list
  habits weekly
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Add command
    add_parser = subparsers.add_parser('add', help='Add a new habit')
    add_parser.add_argument('habit_name', help='Name of the habit to add')
    
    # Done command
    done_parser = subparsers.add_parser('done', help='Mark a habit as done for today')
    done_parser.add_argument('habit_name', help='Name of the habit to mark as done')
    
    # List command
    subparsers.add_parser('list', help='List all habits with their status')
    
    # Weekly command
    subparsers.add_parser('weekly', help='Show weekly summary for all habits')
    
    return parser


def main():
    """Main entry point for the habit tracker."""
    parser = create_parser()
    
    if len(sys.argv) == 1:
        parser.print_help()
        return
    
    args = parser.parse_args()
    
    try:
        storage = HabitStorage()
        tracker = HabitTracker(storage)
        
        if args.command == 'add':
            add_habit(tracker, args.habit_name)
        elif args.command == 'done':
            mark_done(tracker, args.habit_name)
        elif args.command == 'list':
            list_habits(tracker)
        elif args.command == 'weekly':
            show_weekly(tracker)
        else:
            parser.print_help()
            
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()