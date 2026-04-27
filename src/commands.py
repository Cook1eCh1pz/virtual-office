"""
Command implementations for the habit tracker application.
"""

from datetime import date, timedelta
from typing import List
from .models import HabitTracker, Habit


def add_habit(tracker: HabitTracker, habit_name: str):
    """
    Add a new habit to the tracker.
    Handles validation and deduplication.
    """
    try:
        # Strip whitespace and validate
        habit_name = habit_name.strip()
        if not habit_name:
            print("Error: Habit name cannot be empty")
            return
        
        # Try to add the habit
        if tracker.add_habit(habit_name):
            print(f"Added habit: {habit_name}")
        else:
            print(f"Warning: Habit '{habit_name}' already exists")
            
    except ValueError as e:
        print(f"Error: {e}")


def mark_done(tracker: HabitTracker, habit_name: str):
    """
    Mark a habit as done for today.
    """
    try:
        habit_name = habit_name.strip()
        if not habit_name:
            print("Error: Habit name cannot be empty")
            return
        
        if tracker.mark_habit_done(habit_name):
            print(f"Marked '{habit_name}' as done for today!")
        else:
            print(f"'{habit_name}' was already marked as done today")
            
    except ValueError as e:
        print(f"Error: {e}")
        # Show available habits to help user
        habit_names = tracker.get_habit_names()
        if habit_names:
            print("Available habits:")
            for name in habit_names:
                print(f"  - {name}")


def list_habits(tracker: HabitTracker):
    """
    List all habits with their completion status and streak information.
    """
    habits = tracker.list_habits()
    
    if not habits:
        print("No habits found. Add some habits with 'habits add <habit_name>'")
        return
    
    print("Your habits:")
    print()
    
    for habit in habits:
        # Determine checkbox status
        checkbox = "[x]" if habit.is_completed_today() else "[ ]"
        
        # Get streak information
        current_streak = habit.get_current_streak()
        best_streak = habit.get_best_streak()
        
        # Format streak info
        if current_streak > 0:
            streak_info = f"Current: {current_streak}"
        else:
            streak_info = "Current: 0"
        
        if best_streak > 0:
            streak_info += f", Best: {best_streak}"
        
        print(f"{checkbox} {habit.name} ({streak_info})")


def show_weekly(tracker: HabitTracker):
    """
    Show weekly summary for all habits with a 7-day grid.
    """
    habits = tracker.list_habits()
    
    if not habits:
        print("No habits found. Add some habits with 'habits add <habit_name>'")
        return
    
    # Calculate the last 7 days
    today = date.today()
    days = []
    for i in range(6, -1, -1):  # 6 days ago to today
        days.append(today - timedelta(days=i))
    
    # Print header
    print("Weekly Summary:")
    print()
    
    # Print day headers
    day_headers = []
    for day in days:
        day_headers.append(day.strftime("%a")[0])  # First letter of day name
    
    # Calculate max habit name length for alignment
    max_name_length = max(len(habit.name) for habit in habits)
    
    # Print column headers
    header = " " * (max_name_length + 2) + "  ".join(day_headers)
    print(header)
    print("-" * len(header))
    
    # Print each habit's weekly data
    for habit in habits:
        row = habit.name.ljust(max_name_length + 2)
        
        for day in days:
            if day in habit.completion_dates:
                symbol = "✓"
            else:
                symbol = "✗"
            row += symbol + " "
        
        print(row.rstrip())
    
    print()
    print("✓ = completed, ✗ = missed")