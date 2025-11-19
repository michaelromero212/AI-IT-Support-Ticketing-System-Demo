"""
Utility functions for the IT Support Ticketing System.
Includes logging setup, timestamp formatting, and helper functions.
"""

import logging
import os
from datetime import datetime
from typing import Optional
from dotenv import load_dotenv


def setup_logging(log_level: str = "INFO") -> None:
    """
    Configure logging for the application.
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    """
    # Create logs directory if it doesn't exist
    os.makedirs("logs", exist_ok=True)
    
    # Configure logging format
    log_format = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    date_format = "%Y-%m-%d %H:%M:%S"
    
    # Set up file handler
    log_file = f"logs/app_{datetime.now().strftime('%Y%m%d')}.log"
    
    # Configure root logger
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format=log_format,
        datefmt=date_format,
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
    
    logger = logging.getLogger(__name__)
    logger.info(f"Logging initialized at {log_level} level")
    logger.info(f"Log file: {log_file}")


def load_environment() -> dict:
    """
    Load environment variables from .env file.
    
    Returns:
        Dictionary of environment variables
    """
    load_dotenv()
    
    env_vars = {
        "HF_TOKEN": os.getenv("HF_TOKEN"),
        "LOG_LEVEL": os.getenv("LOG_LEVEL", "INFO")
    }
    
    return env_vars


def format_timestamp(iso_timestamp: str) -> str:
    """
    Format ISO timestamp to human-readable format.
    
    Args:
        iso_timestamp: ISO format timestamp string
    
    Returns:
        Formatted timestamp string
    """
    try:
        dt = datetime.fromisoformat(iso_timestamp)
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        return iso_timestamp


def format_category(category: str) -> str:
    """
    Format category name for display.
    
    Args:
        category: Category string (e.g., "login_issues")
    
    Returns:
        Formatted category string (e.g., "Login Issues")
    """
    return category.replace("_", " ").title()


def truncate_text(text: str, max_length: int = 100) -> str:
    """
    Truncate text to specified length with ellipsis.
    
    Args:
        text: Text to truncate
        max_length: Maximum length
    
    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def validate_ticket_text(text: str) -> tuple[bool, Optional[str]]:
    """
    Validate ticket text input.
    
    Args:
        text: Ticket text to validate
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not text or not text.strip():
        return False, "Ticket text cannot be empty"
    
    if len(text.strip()) < 10:
        return False, "Ticket text must be at least 10 characters"
    
    if len(text) > 5000:
        return False, "Ticket text must be less than 5000 characters"
    
    return True, None


def get_project_root() -> str:
    """
    Get the project root directory.
    
    Returns:
        Absolute path to project root
    """
    current_file = os.path.abspath(__file__)
    src_dir = os.path.dirname(current_file)
    project_root = os.path.dirname(src_dir)
    return project_root


def ensure_data_directory() -> str:
    """
    Ensure the data directory exists.
    
    Returns:
        Path to data directory
    """
    project_root = get_project_root()
    data_dir = os.path.join(project_root, "data")
    os.makedirs(data_dir, exist_ok=True)
    return data_dir


def format_confidence(confidence: Optional[float]) -> str:
    """
    Format confidence score for display.
    
    Args:
        confidence: Confidence score (0-1)
    
    Returns:
        Formatted confidence string
    """
    if confidence is None:
        return "N/A"
    return f"{confidence * 100:.1f}%"


def get_category_color(category: str) -> str:
    """
    Get a color code for a category (for UI styling).
    
    Args:
        category: Category name
    
    Returns:
        Color code or name
    """
    colors = {
        "networking": "#3498db",      # Blue
        "login_issues": "#e74c3c",    # Red
        "performance": "#f39c12",     # Orange
        "billing": "#2ecc71",         # Green
        "other": "#95a5a6"            # Gray
    }
    return colors.get(category, "#95a5a6")


def get_category_emoji(category: str) -> str:
    """
    Get an emoji for a category.
    
    Args:
        category: Category name
    
    Returns:
        Emoji string
    """
    emojis = {
        "networking": "🌐",
        "login_issues": "🔐",
        "performance": "⚡",
        "billing": "💰",
        "other": "❓"
    }
    return emojis.get(category, "❓")


class TicketLogger:
    """Custom logger for ticket processing."""
    
    def __init__(self, name: str = "TicketSystem"):
        self.logger = logging.getLogger(name)
    
    def log_ticket_creation(self, ticket_id: int, category: str):
        """Log ticket creation."""
        self.logger.info(f"Created ticket #{ticket_id} - Category: {category}")
    
    def log_classification(self, category: str, confidence: float):
        """Log classification result."""
        self.logger.info(f"Classified as '{category}' with {confidence:.2%} confidence")
    
    def log_solution_generation(self, solution_length: int):
        """Log solution generation."""
        self.logger.info(f"Generated solution ({solution_length} characters)")
    
    def log_error(self, operation: str, error: Exception):
        """Log an error."""
        self.logger.error(f"Error during {operation}: {str(error)}", exc_info=True)
    
    def log_database_operation(self, operation: str, success: bool):
        """Log database operation."""
        status = "successful" if success else "failed"
        self.logger.info(f"Database {operation} {status}")
