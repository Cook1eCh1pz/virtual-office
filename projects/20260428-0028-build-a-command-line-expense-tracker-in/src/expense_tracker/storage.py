"""
JSON file storage operations for expense data.

This module handles file creation, initialization, data loading,
atomic writes, and corruption detection/recovery.
"""

import json
import os
import tempfile
import shutil
import hashlib
import logging
from datetime import datetime
from typing import Dict, Any, List, Optional
from pathlib import Path

from .schema import validate_file_data, get_file_schema


logger = logging.getLogger(__name__)


class ExpenseStorage:
    """Handles JSON file operations for expense data with atomic writes and corruption recovery."""
    
    def __init__(self, file_path: Optional[str] = None):
        """
        Initialize storage with file path.
        
        Args:
            file_path: Path to the JSON file. Defaults to ~/.expense-tracker/expenses.json
            
        Raises:
            ValueError: If file_path is outside allowed directory
        """
        if file_path is None:
            home_dir = Path.home()
            self.data_dir = home_dir / ".expense-tracker"
            self.file_path = self.data_dir / "expenses.json"
        else:
            # Security: Prevent directory traversal attacks
            file_path = Path(file_path).resolve()
            
            # Ensure path is within reasonable bounds (current working directory or home)
            cwd = Path.cwd().resolve()
            home = Path.home().resolve()
            
            if not (str(file_path).startswith(str(cwd)) or str(file_path).startswith(str(home))):
                raise ValueError("File path must be within current directory or home directory")
            
            self.file_path = file_path
            self.data_dir = self.file_path.parent
        
        self.backup_path = self.file_path.with_suffix('.json.backup')
        self.temp_path = self.file_path.with_suffix('.json.tmp')
    
    def initialize_file(self) -> bool:
        """
        Create and initialize the JSON file with empty structure.
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Create directory if it doesn't exist
            self.data_dir.mkdir(parents=True, exist_ok=True)
            
            # Don't overwrite existing file
            if self.file_path.exists():
                logger.info(f"File already exists: {self.file_path}")
                return True
            
            # Create initial data structure
            initial_data = {
                "version": "1.0",
                "created_at": datetime.now().isoformat(),
                "last_modified": datetime.now().isoformat(),
                "expenses": [],
                "metadata": {
                    "total_expenses": 0,
                    "checksum": ""
                }
            }
            
            # Calculate checksum for empty expenses
            initial_data["metadata"]["checksum"] = self._calculate_checksum(initial_data["expenses"])
            
            # Write initial file
            success = self._atomic_write(initial_data)
            if success:
                logger.info(f"Initialized new expense file: {self.file_path}")
            else:
                logger.error(f"Failed to initialize file: {self.file_path}")
            
            return success
            
        except Exception as e:
            logger.error(f"Error initializing file: {e}")
            return False
    
    def load_data(self) -> Optional[Dict[str, Any]]:
        """
        Load data from JSON file with error handling and corruption detection.
        
        Returns:
            Dict containing expense data, or None if loading fails
        """
        try:
            # Try to load main file first
            if self.file_path.exists():
                data = self._load_and_validate_file(self.file_path)
                if data is not None:
                    logger.debug(f"Successfully loaded data from: {self.file_path}")
                    return data
                
                logger.warning("Main file is corrupted, attempting recovery...")
            
            # Try backup file if main file fails
            if self.backup_path.exists():
                logger.info("Attempting to restore from backup...")
                data = self._load_and_validate_file(self.backup_path)
                if data is not None:
                    # Restore from backup
                    try:
                        shutil.copy2(self.backup_path, self.file_path)
                        logger.info("Successfully restored from backup")
                        return data
                    except Exception as e:
                        logger.error(f"Failed to restore from backup: {e}")
                        return data  # Return backup data even if restore failed
                
                logger.error("Backup file is also corrupted")
            
            # If both files fail, initialize new file
            logger.info("Initializing new file...")
            if self.initialize_file():
                return self.load_data()
            
            return None
            
        except Exception as e:
            logger.error(f"Error loading data: {e}")
            return None
    
    def save_data(self, data: Dict[str, Any]) -> bool:
        """
        Save data to JSON file using atomic write operations.
        
        Args:
            data: Dictionary containing expense data to save
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Validate data before saving
            if not validate_file_data(data):
                logger.error("Data validation failed before save")
                return False
            
            # Update metadata
            data["last_modified"] = datetime.now().isoformat()
            data["metadata"]["total_expenses"] = len(data["expenses"])
            data["metadata"]["checksum"] = self._calculate_checksum(data["expenses"])
            
            # Create backup before writing
            if self.file_path.exists():
                try:
                    shutil.copy2(self.file_path, self.backup_path)
                    logger.debug("Created backup before save")
                except Exception as e:
                    logger.warning(f"Failed to create backup: {e}")
                    # Continue with save even if backup fails
            
            # Perform atomic write
            success = self._atomic_write(data)
            if success:
                logger.debug(f"Successfully saved data to: {self.file_path}")
            else:
                logger.error(f"Failed to save data to: {self.file_path}")
            
            return success
            
        except Exception as e:
            logger.error(f"Error saving data: {e}")
            return False
    
    def _load_and_validate_file(self, file_path: Path) -> Optional[Dict[str, Any]]:
        """
        Load and validate a JSON file.
        
        Args:
            file_path: Path to the file to load
            
        Returns:
            Dict containing data if valid, None otherwise
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Validate schema
            if not validate_file_data(data):
                logger.error(f"Schema validation failed for {file_path}")
                return None
            
            # Check data integrity
            if not self._verify_checksum(data):
                logger.error(f"Checksum validation failed for {file_path}")
                return None
            
            return data
            
        except json.JSONDecodeError as e:
            logger.error(f"JSON decode error in {file_path}: {e}")
            return None
        except FileNotFoundError:
            logger.debug(f"File not found: {file_path}")
            return None
        except KeyError as e:
            logger.error(f"Missing required key in {file_path}: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error loading {file_path}: {e}")
            return None
    
    def _atomic_write(self, data: Dict[str, Any]) -> bool:
        """
        Perform atomic write operation using temporary file.
        
        Args:
            data: Data to write
            
        Returns:
            bool: True if successful, False otherwise
        """
        temp_file = None
        try:
            # Write to temporary file first
            with open(self.temp_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            # Verify the temporary file
            temp_data = self._load_and_validate_file(self.temp_path)
            if temp_data is None:
                logger.error("Temporary file validation failed")
                return False
            
            # Atomic move to final location
            shutil.move(str(self.temp_path), str(self.file_path))
            logger.debug("Atomic write completed successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error in atomic write: {e}")
            return False
        finally:
            # Clean up temporary file if it still exists
            try:
                if self.temp_path.exists():
                    self.temp_path.unlink()
            except Exception as e:
                logger.warning(f"Failed to clean up temp file: {e}")
    
    def _calculate_checksum(self, expenses: List[Dict[str, Any]]) -> str:
        """
        Calculate checksum for expense data integrity verification.
        
        Args:
            expenses: List of expense dictionaries
            
        Returns:
            str: Hexadecimal checksum
        """
        try:
            # Sort expenses by ID for consistent checksum
            sorted_expenses = sorted(expenses, key=lambda x: x.get('id', ''))
            
            # Create deterministic string representation
            data_str = json.dumps(sorted_expenses, sort_keys=True, separators=(',', ':'))
            
            # Calculate SHA-256 hash
            return hashlib.sha256(data_str.encode('utf-8')).hexdigest()
        except Exception as e:
            logger.error(f"Error calculating checksum: {e}")
            return ""
    
    def _verify_checksum(self, data: Dict[str, Any]) -> bool:
        """
        Verify data integrity using checksum.
        
        Args:
            data: Data dictionary to verify
            
        Returns:
            bool: True if checksum is valid, False otherwise
        """
        try:
            stored_checksum = data.get("metadata", {}).get("checksum", "")
            if not stored_checksum:
                logger.warning("No checksum found in data")
                return False
            
            calculated_checksum = self._calculate_checksum(data["expenses"])
            is_valid = stored_checksum == calculated_checksum
            
            if not is_valid:
                logger.error(f"Checksum mismatch: stored={stored_checksum[:8]}..., calculated={calculated_checksum[:8]}...")
            
            return is_valid
        except Exception as e:
            logger.error(f"Error verifying checksum: {e}")
            return False
    
    def detect_corruption(self) -> bool:
        """
        Detect if the main data file is corrupted.
        
        Returns:
            bool: True if corruption detected, False otherwise
        """
        if not self.file_path.exists():
            return True
        
        data = self._load_and_validate_file(self.file_path)
        is_corrupted = data is None
        
        if is_corrupted:
            logger.warning(f"Corruption detected in: {self.file_path}")
        
        return is_corrupted
    
    def recover_from_backup(self) -> bool:
        """
        Attempt to recover from backup file.
        
        Returns:
            bool: True if recovery successful, False otherwise
        """
        try:
            if not self.backup_path.exists():
                logger.error("No backup file available for recovery")
                return False
            
            data = self._load_and_validate_file(self.backup_path)
            if data is None:
                logger.error("Backup file is also corrupted")
                return False
            
            # Restore from backup
            shutil.copy2(self.backup_path, self.file_path)
            logger.info("Successfully recovered from backup")
            return True
            
        except Exception as e:
            logger.error(f"Error recovering from backup: {e}")
            return False