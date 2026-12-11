"""
Async task manager for polling infrastructure.

Implements an async task scheduler with configurable intervals, non-blocking
polling, and task overlap prevention.
"""

import asyncio
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import Enum
from typing import Callable, Dict, List, Optional


class TaskState(Enum):
    """Enumeration of task states."""

    IDLE = "idle"
    RUNNING = "running"
    FAILED = "failed"
    COMPLETED = "completed"


@dataclass
class TaskResult:
    """Result of a task execution."""

    task_id: str
    success: bool
    state: TaskState
    start_time: datetime
    end_time: datetime
    error: Optional[str] = None
    data: Optional[dict] = None

    @property
    def duration_ms(self) -> float:
        """Get task duration in milliseconds."""
        delta = self.end_time - self.start_time
        return delta.total_seconds() * 1000

    def __repr__(self) -> str:
        """Get string representation."""
        status = "OK" if self.success else "FAILED"
        return (
            f"TaskResult({self.task_id}, {status}, "
            f"{self.duration_ms:.1f}ms)"
        )


class Task(ABC):
    """
    Abstract base class for async tasks.

    Subclasses should implement the execute() method.
    """

    def __init__(self, task_id: str, interval_seconds: float):
        """
        Initialize a task.

        Args:
            task_id: Unique identifier for the task.
            interval_seconds: How often to run the task (in seconds).
        """
        self.task_id = task_id
        self.interval_seconds = interval_seconds
        self.state = TaskState.IDLE
        self.last_run: Optional[datetime] = None
        self.last_result: Optional[TaskResult] = None
        self._running = False

    @abstractmethod
    async def execute(self) -> dict:
        """
        Execute the task.

        Subclasses must implement this method.

        Returns:
            Dictionary with task results.

        Raises:
            Exception: Any exception raised will be caught and recorded.
        """
        pass

    async def run(self) -> TaskResult:
        """
        Run the task and record the result.

        Returns:
            TaskResult containing execution details.
        """
        if self._running:
            # Skip if task is already running (overlap prevention)
            return self.last_result or TaskResult(
                task_id=self.task_id,
                success=False,
                state=TaskState.IDLE,
                start_time=datetime.now(),
                end_time=datetime.now(),
                error="Task already running",
            )

        self._running = True
        self.state = TaskState.RUNNING
        start_time = datetime.now()

        try:
            data = await self.execute()
            end_time = datetime.now()

            result = TaskResult(
                task_id=self.task_id,
                success=True,
                state=TaskState.COMPLETED,
                start_time=start_time,
                end_time=end_time,
                data=data,
            )
            self.last_run = start_time
            self.last_result = result
            self.state = TaskState.COMPLETED
            return result

        except Exception as e:
            end_time = datetime.now()
            error_msg = str(e)

            result = TaskResult(
                task_id=self.task_id,
                success=False,
                state=TaskState.FAILED,
                start_time=start_time,
                end_time=end_time,
                error=error_msg,
            )
            self.last_result = result
            self.state = TaskState.FAILED
            return result

        finally:
            self._running = False

    def is_due(self) -> bool:
        """
        Check if the task is due to run.

        Returns:
            True if enough time has passed since the last run.
        """
        if self.last_run is None:
            return True

        elapsed = (datetime.now() - self.last_run).total_seconds()
        return elapsed >= self.interval_seconds

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"Task({self.task_id}, interval={self.interval_seconds}s, "
            f"state={self.state.value})"
        )


class AsyncTaskManager:
    """
    Manages a collection of async tasks with configurable intervals.

    Handles non-blocking polling and task overlap prevention.
    """

    def __init__(self):
        """Initialize the async task manager."""
        self._tasks: Dict[str, Task] = {}
        self._running = False
        self._poll_interval = 0.1  # Check every 100ms if tasks are due
        self._retry_failed_interval = 30  # Retry failed tasks every 30 seconds
        self._failed_tasks: Dict[str, datetime] = {}

    def register_task(self, task: Task) -> None:
        """
        Register a task with the manager.

        Args:
            task: The Task object to register.

        Raises:
            ValueError: If a task with the same ID is already registered.
        """
        if task.task_id in self._tasks:
            raise ValueError(f"Task {task.task_id} is already registered")
        self._tasks[task.task_id] = task

    def unregister_task(self, task_id: str) -> None:
        """
        Unregister a task from the manager.

        Args:
            task_id: The ID of the task to unregister.
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
        if task_id in self._failed_tasks:
            del self._failed_tasks[task_id]

    def get_task(self, task_id: str) -> Optional[Task]:
        """
        Get a task by ID.

        Args:
            task_id: The ID of the task.

        Returns:
            The Task object, or None if not found.
        """
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all registered tasks.

        Returns:
            List of all Task objects.
        """
        return list(self._tasks.values())

    async def _process_due_tasks(self) -> None:
        """
        Process all tasks that are due to run.

        This method checks each task and runs it if enough time has passed
        since the last run.
        """
        tasks_to_run = []

        for task in self._tasks.values():
            if task.is_due():
                tasks_to_run.append(task)

        # Run all due tasks concurrently
        if tasks_to_run:
            await asyncio.gather(*[task.run() for task in tasks_to_run])

    async def _process_failed_task_retries(self) -> None:
        """
        Process retries for failed tasks.

        Failed tasks are retried every 30 seconds.
        """
        now = datetime.now()
        tasks_to_retry = []

        for task_id, last_retry in list(self._failed_tasks.items()):
            elapsed = (now - last_retry).total_seconds()
            if elapsed >= self._retry_failed_interval:
                task = self._tasks.get(task_id)
                if task:
                    tasks_to_retry.append(task)
                    self._failed_tasks[task_id] = now

        # Run retry tasks concurrently
        if tasks_to_retry:
            await asyncio.gather(*[task.run() for task in tasks_to_retry])

    async def run(self) -> None:
        """
        Run the task manager main loop.

        This method continuously polls for due tasks and executes them.
        Should be called as an async task in the application event loop.
        """
        self._running = True

        try:
            while self._running:
                await self._process_due_tasks()
                await self._process_failed_task_retries()

                # Update failed tasks tracking
                for task in self._tasks.values():
                    if task.state == TaskState.FAILED:
                        if task.task_id not in self._failed_tasks:
                            self._failed_tasks[task.task_id] = datetime.now()
                    elif task.task_id in self._failed_tasks:
                        del self._failed_tasks[task.task_id]

                # Sleep briefly to avoid busy waiting
                await asyncio.sleep(self._poll_interval)

        except asyncio.CancelledError:
            self._running = False

    def stop(self) -> None:
        """Stop the task manager."""
        self._running = False

    def get_task_states(self) -> Dict[str, dict]:
        """
        Get the current state of all tasks.

        Returns:
            Dictionary mapping task IDs to state information.
        """
        states = {}
        for task_id, task in self._tasks.items():
            states[task_id] = {
                "state": task.state.value,
                "last_run": task.last_run.isoformat() if task.last_run else None,
                "interval": task.interval_seconds,
                "is_due": task.is_due(),
                "last_result": (
                    {
                        "success": task.last_result.success,
                        "duration_ms": task.last_result.duration_ms,
                        "error": task.last_result.error,
                    }
                    if task.last_result
                    else None
                ),
            }
        return states

    def __repr__(self) -> str:
        """Get string representation."""
        return (
            f"AsyncTaskManager(tasks={len(self._tasks)}, "
            f"failed={len(self._failed_tasks)}, running={self._running})"
        )
