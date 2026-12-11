"""
Storage layer for the habit tracker application.
Handles JSON file persistence to ~/.habits.json
"""

import json
import os
from pathlib import Path
from typing import Dict, Any
import tempfile
import shutil


class HabitStorage:
    """Handles reading and writing habit data to JSON file."""
    
    def __init__(self, file_path: str = None):
        """Initialize storage with optional custom file path."""
        if file_path:
            self.file_path = Path(file_path)
        else:
            self.file_path = Path.home() / '.habits.json'
    
    def load(self) -> Dict[str, Any]:
        """
        Load habit data from JSON file.
        Returns empty structure if file doesn't exist or is corrupted.
        """
        if not self.file_path.exists():
            return {'habits': []}
        
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
            # Validate basic structure
            if not isinstance(data, dict):
                raise ValueError("Invalid data format: expected dictionary")
            
            if 'habits' not in data:
                data['habits'] = []
            
            if not isinstance(data['habits'], list):
                raise ValueError("Invalid data format: habits must be a list")
            
            return data
            
        except (json.JSONDecodeError, ValueError, IOError) as e:
            print(f"Warning: Could not load habits file ({e}). Starting fresh.")
            return {'habits': []}
    
    def save(self, data: Dict[str, Any]):
        """
        Save habit data to JSON file using atomic write to prevent corruption.
        """
        if not isinstance(data, dict):
            raise ValueError("Data must be a dictionary")
        
        try:
            # Create parent directory if it doesn't exist
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Use atomic write: write to temp file then move
            with tempfile.NamedTemporaryFile(
                mode='w',
                encoding='utf-8',
                dir=self.file_path.parent,
                delete=False,
                suffix='.tmp'
            ) as temp_file:
                json.dump(data, temp_file, indent=2, ensure_ascii=False, default=str)
                temp_file_path = temp_file.name
            
            # Atomic move
            shutil.move(temp_file_path, self.file_path)
            
        except (IOError, OSError) as e:
            # Clean up temp file if it exists
            try:
                if 'temp_file_path' in locals():
                    os.unlink(temp_file_path)
            except:
                pass
            raise IOError(f"Could not save habits file: {e}")
    
    def backup(self) -> bool:
        """
        Create a backup of the current habits file.
        Returns True if backup was created, False if no file exists.
        """
        if not self.file_path.exists():
            return False
        
        backup_path = self.file_path.with_suffix('.json.backup')
        try:
            shutil.copy2(self.file_path, backup_path)
            return True
        except (IOError, OSError):
            return False