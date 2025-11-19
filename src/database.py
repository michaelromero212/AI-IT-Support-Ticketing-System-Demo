"""
Database module for managing IT support tickets.
Handles SQLite operations for storing and retrieving ticket data.
"""

import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Optional
import os


class TicketDatabase:
    """Manages ticket storage and retrieval using SQLite."""
    
    def __init__(self, db_path: str = "data/tickets.db"):
        """Initialize database connection and create tables if needed."""
        self.db_path = db_path
        
        # Create data directory if it doesn't exist
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        
        self._create_tables()
    
    def _create_tables(self):
        """Create the tickets table if it doesn't exist."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tickets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ticket_text TEXT NOT NULL,
                    category TEXT NOT NULL,
                    recommended_solution TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    confidence_score REAL
                )
            """)
            conn.commit()
    
    def add_ticket(
        self, 
        ticket_text: str, 
        category: str, 
        recommended_solution: str,
        confidence_score: Optional[float] = None
    ) -> int:
        """
        Add a new ticket to the database.
        
        Args:
            ticket_text: The original ticket description
            category: The classified category
            recommended_solution: The AI-generated solution
            confidence_score: Classification confidence (optional)
        
        Returns:
            The ID of the newly created ticket
        """
        timestamp = datetime.now().isoformat()
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO tickets 
                (ticket_text, category, recommended_solution, timestamp, confidence_score)
                VALUES (?, ?, ?, ?, ?)
            """, (ticket_text, category, recommended_solution, timestamp, confidence_score))
            conn.commit()
            return cursor.lastrowid
    
    def get_all_tickets(self) -> List[Dict]:
        """
        Retrieve all tickets from the database.
        
        Returns:
            List of ticket dictionaries
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, ticket_text, category, recommended_solution, 
                       timestamp, confidence_score
                FROM tickets
                ORDER BY timestamp DESC
            """)
            
            rows = cursor.fetchall()
            
            tickets = []
            for row in rows:
                tickets.append({
                    "id": row[0],
                    "ticket_text": row[1],
                    "category": row[2],
                    "recommended_solution": row[3],
                    "timestamp": row[4],
                    "confidence_score": row[5]
                })
            
            return tickets
    
    def get_ticket_by_id(self, ticket_id: int) -> Optional[Dict]:
        """
        Retrieve a specific ticket by ID.
        
        Args:
            ticket_id: The ticket ID to retrieve
        
        Returns:
            Ticket dictionary or None if not found
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, ticket_text, category, recommended_solution, 
                       timestamp, confidence_score
                FROM tickets
                WHERE id = ?
            """, (ticket_id,))
            
            row = cursor.fetchone()
            
            if row:
                return {
                    "id": row[0],
                    "ticket_text": row[1],
                    "category": row[2],
                    "recommended_solution": row[3],
                    "timestamp": row[4],
                    "confidence_score": row[5]
                }
            
            return None
    
    def get_tickets_by_category(self, category: str) -> List[Dict]:
        """
        Retrieve all tickets of a specific category.
        
        Args:
            category: The category to filter by
        
        Returns:
            List of ticket dictionaries
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT id, ticket_text, category, recommended_solution, 
                       timestamp, confidence_score
                FROM tickets
                WHERE category = ?
                ORDER BY timestamp DESC
            """, (category,))
            
            rows = cursor.fetchall()
            
            tickets = []
            for row in rows:
                tickets.append({
                    "id": row[0],
                    "ticket_text": row[1],
                    "category": row[2],
                    "recommended_solution": row[3],
                    "timestamp": row[4],
                    "confidence_score": row[5]
                })
            
            return tickets
    
    def get_category_statistics(self) -> Dict[str, int]:
        """
        Get ticket count by category.
        
        Returns:
            Dictionary mapping category names to ticket counts
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT category, COUNT(*) as count
                FROM tickets
                GROUP BY category
                ORDER BY count DESC
            """)
            
            rows = cursor.fetchall()
            
            return {row[0]: row[1] for row in rows}
    
    def get_average_solution_length(self) -> float:
        """
        Calculate the average length of recommended solutions.
        
        Returns:
            Average solution length in characters
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT AVG(LENGTH(recommended_solution)) as avg_length
                FROM tickets
            """)
            
            result = cursor.fetchone()
            return result[0] if result[0] else 0.0
    
    def get_total_ticket_count(self) -> int:
        """
        Get the total number of tickets in the database.
        
        Returns:
            Total ticket count
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM tickets")
            result = cursor.fetchone()
            return result[0] if result else 0
    
    def export_to_json(self, output_path: str = "data/tickets_export.json"):
        """
        Export all tickets to a JSON file.
        
        Args:
            output_path: Path to save the JSON file
        """
        tickets = self.get_all_tickets()
        
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        with open(output_path, 'w') as f:
            json.dump(tickets, f, indent=2)
        
        return output_path
