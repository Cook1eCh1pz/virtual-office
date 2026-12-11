"""
Data models for the habit tracker application.
"""

from datetime import datetime, date
from typing import Dict, List, Optional, Set
from dataclasses import dataclass, field
import json


@dataclass
class Habit:
    """Represents a single habit."""
    name: str
    created_date: date
    completion_dates: Set[date] = field(default_factory=set)
    
    def __post_init__(self):
        """Ensure completion_dates is a set and validate data."""
        if isinstance(self.completion_dates, list):
            self.completion_dates = set(self.completion_dates)
        
        # Validate name is not empty
        if not self.name or not self.name.strip():
            raise ValueError("Habit name cannot be empty")
        
        # Validate created_date is a date object
        if not isinstance(self.created_date, date):
            raise ValueError("created_date must be a date object")
        
        # Ensure completion_dates only contains date objects
        if not all(isinstance(d, date) for d in self.completion_dates):
            raise ValueError("All completion dates must be date objects")
    
    def is_completed_today(self) -> bool:
        """Check if the habit was completed today."""
        return date.today() in self.completion_dates
    
    def mark_done_today(self) -> bool:
        """Mark the habit as done for today. Returns True if newly marked, False if already done."""
        today = date.today()
        if today in self.completion_dates:
            return False
        self.completion_dates.add(today)
        return True
    
    def get_current_streak(self) -> int:
        """Calculate the current consecutive streak of completions."""
        if not self.completion_dates:
            return 0
        
        current_date = date.today()
        streak = 0
        
        # Check if completed today, if not, start from yesterday
        if current_date not in self.completion_dates:
            current_date = date.fromordinal(current_date.toordinal() - 1)
        
        # Count backwards from current date
        while current_date in self.completion_dates:
            streak += 1
            current_date = date.fromordinal(current_date.toordinal() - 1)
        
        return streak
    
    def get_best_streak(self) -> int:
        """Calculate the best (longest) streak ever achieved."""
        if not self.completion_dates:
            return 0
        
        sorted_dates = sorted(self.completion_dates)
        
        # Handle single completion date
        if len(sorted_dates) == 1:
            return 1
            
        best_streak = 1
        current_streak = 1
        
        for i in range(1, len(sorted_dates)):
            # Check if dates are consecutive
            if sorted_dates[i].toordinal() - sorted_dates[i-1].toordinal() == 1:
                current_streak += 1
                best_streak = max(best_streak, current_streak)
            else:
                current_streak = 1
        
        return best_streak
    
    def to_dict(self) -> Dict:
        """Convert habit to dictionary for JSON serialization."""
        return {
            'name': self.name,
            'created_date': self.created_date.isoformat(),
            'completion_dates': [d.isoformat() for d in self.completion_dates]
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Habit':
        """Create habit from dictionary loaded from JSON."""
        # Validate required fields
        if not isinstance(data, dict):
            raise ValueError("Habit data must be a dictionary")
        
        required_fields = ['name', 'created_date', 'completion_dates']
        for field in required_fields:
            if field not in data:
                raise ValueError(f"Missing required field: {field}")
        
        try:
            return cls(
                name=data['name'],
                created_date=date.fromisoformat(data['created_date']),
                completion_dates={date.fromisoformat(d) for d in data['completion_dates']}
            )
        except (ValueError, TypeError) as e:
            raise ValueError(f"Invalid habit data format: {e}")


class HabitTracker:
    """Main habit tracker that manages all habits."""
    
    def __init__(self, storage):
        """Initialize with a storage backend."""
        if storage is None:
            raise ValueError("Storage backend cannot be None")
        
        self.storage = storage
        self._habits: Dict[str, Habit] = {}
        self._load_habits()
    
    def _load_habits(self):
        """Load habits from storage."""
        data = self.storage.load()
        self._habits = {}
        
        for habit_data in data.get('habits', []):
            try:
                habit = Habit.from_dict(habit_data)
                # Use lowercase name as key for case-insensitive lookup
                self._habits[habit.name.lower()] = habit
            except ValueError as e:
                print(f"Warning: Skipping invalid habit data: {e}")
                continue
    
    def _save_habits(self):
        """Save habits to storage."""
        data = {
            'habits': [habit.to_dict() for habit in self._habits.values()]
        }
        self.storage.save(data)
    
    def add_habit(self, name: str) -> bool:
        """
        Add a new habit. Returns True if added, False if already exists.
        Performs case-insensitive duplicate checking.
        """
        if not isinstance(name, str):
            raise ValueError("Habit name must be a string")
        
        name = name.strip()
        if not name:
            raise ValueError("Habit name cannot be empty")
        
        name_lower = name.lower()
        if name_lower in self._habits:
            return False
        
        habit = Habit(name=name, created_date=date.today())
        self._habits[name_lower] = habit
        self._save_habits()
        return True
    
    def get_habit(self, name: str) -> Optional[Habit]:
        """Get a habit by name (case-insensitive)."""
        if not isinstance(name, str):
            return None
        return self._habits.get(name.lower())
    
    def mark_habit_done(self, name: str) -> bool:
        """
        Mark a habit as done for today.
        Returns True if newly marked, False if already done.
        Raises ValueError if habit doesn't exist.
        """
        if not isinstance(name, str):
            raise ValueError("Habit name must be a string")
        
        habit = self.get_habit(name)
        if not habit:
            raise ValueError(f"Habit '{name}' not found")
        
        result = habit.mark_done_today()
        if result:  # Only save if something changed
            self._save_habits()
        return result
    
    def list_habits(self) -> List[Habit]:
        """Get all habits sorted by name."""
        return sorted(self._habits.values(), key=lambda h: h.name.lower())
    
    def get_habit_names(self) -> List[str]:
        """Get all habit names for error messages and help."""
        return [habit.name for habit in self.list_habits()]