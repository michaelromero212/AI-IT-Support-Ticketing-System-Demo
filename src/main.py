"""
Main orchestration module for the IT Support Ticketing System.
Provides CLI interface for ticket submission and processing.
"""

import argparse
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.database import TicketDatabase
from src.model import load_model
from src.utils import (
    setup_logging,
    load_environment,
    validate_ticket_text,
    format_category,
    format_confidence,
    TicketLogger
)


def process_ticket(ticket_text: str, db: TicketDatabase, ai_model, logger: TicketLogger):
    """
    Process a single ticket through the system.
    
    Args:
        ticket_text: The ticket description
        db: Database instance
        ai_model: AI model instance
        logger: Logger instance
    
    Returns:
        Ticket ID of created ticket
    """
    print("\n" + "="*60)
    print("Processing Ticket...")
    print("="*60)
    
    # Validate input
    is_valid, error_msg = validate_ticket_text(ticket_text)
    if not is_valid:
        print(f"❌ Error: {error_msg}")
        logger.log_error("validation", Exception(error_msg))
        return None
    
    print(f"\n📝 Ticket Text:\n{ticket_text}\n")
    
    # Process with AI
    try:
        print("🤖 Analyzing ticket with AI...")
        result = ai_model.process_ticket(ticket_text)
        
        category = result['category']
        confidence = result['confidence_score']
        solution = result['recommended_solution']
        
        logger.log_classification(category, confidence)
        logger.log_solution_generation(len(solution))
        
        # Display results
        print(f"\n✅ Classification Complete!")
        print(f"   Category: {format_category(category)}")
        print(f"   Confidence: {format_confidence(confidence)}")
        
        print(f"\n💡 Recommended Solution:\n")
        print("-" * 60)
        print(solution)
        print("-" * 60)
        
        # Save to database
        print("\n💾 Saving to database...")
        ticket_id = db.add_ticket(
            ticket_text=ticket_text,
            category=category,
            recommended_solution=solution,
            confidence_score=confidence
        )
        
        logger.log_ticket_creation(ticket_id, category)
        
        print(f"✅ Ticket #{ticket_id} created successfully!")
        print("="*60 + "\n")
        
        return ticket_id
    
    except Exception as e:
        print(f"\n❌ Error processing ticket: {str(e)}")
        logger.log_error("ticket_processing", e)
        return None


def list_tickets(db: TicketDatabase, limit: int = 10):
    """
    List recent tickets from the database.
    
    Args:
        db: Database instance
        limit: Maximum number of tickets to display
    """
    tickets = db.get_all_tickets()
    
    if not tickets:
        print("\n📭 No tickets found in the database.")
        return
    
    print(f"\n📊 Recent Tickets (showing {min(limit, len(tickets))} of {len(tickets)}):")
    print("="*80)
    
    for i, ticket in enumerate(tickets[:limit], 1):
        print(f"\n#{ticket['id']} - {format_category(ticket['category'])}")
        print(f"   Confidence: {format_confidence(ticket['confidence_score'])}")
        print(f"   Timestamp: {ticket['timestamp']}")
        print(f"   Issue: {ticket['ticket_text'][:100]}...")
        print(f"   Solution: {ticket['recommended_solution'][:100]}...")
    
    print("\n" + "="*80)


def show_statistics(db: TicketDatabase):
    """
    Display ticket statistics.
    
    Args:
        db: Database instance
    """
    total = db.get_total_ticket_count()
    avg_solution_length = db.get_average_solution_length()
    category_stats = db.get_category_statistics()
    
    print("\n📈 Ticket Statistics")
    print("="*60)
    print(f"Total Tickets: {total}")
    print(f"Average Solution Length: {avg_solution_length:.0f} characters")
    
    if category_stats:
        print("\nTickets by Category:")
        for category, count in category_stats.items():
            percentage = (count / total * 100) if total > 0 else 0
            print(f"  {format_category(category)}: {count} ({percentage:.1f}%)")
    
    print("="*60 + "\n")


def main():
    """Main entry point for the CLI application."""
    parser = argparse.ArgumentParser(
        description="AI-powered IT Support Ticketing System"
    )
    
    parser.add_argument(
        "action",
        choices=["submit", "list", "stats"],
        help="Action to perform"
    )
    
    parser.add_argument(
        "-t", "--ticket",
        help="Ticket text (required for 'submit' action)"
    )
    
    parser.add_argument(
        "-l", "--limit",
        type=int,
        default=10,
        help="Number of tickets to list (default: 10)"
    )
    
    parser.add_argument(
        "--db-path",
        default="data/tickets.db",
        help="Path to database file (default: data/tickets.db)"
    )
    
    args = parser.parse_args()
    
    # Load environment and setup logging
    env = load_environment()
    setup_logging(env.get("LOG_LEVEL", "INFO"))
    logger = TicketLogger()
    
    # Initialize database
    db = TicketDatabase(db_path=args.db_path)
    
    # Handle actions
    if args.action == "submit":
        if not args.ticket:
            print("❌ Error: --ticket argument is required for 'submit' action")
            print("Example: python src/main.py submit --ticket 'Cannot connect to WiFi'")
            sys.exit(1)
        
        print("\n🚀 AI IT Support Ticketing System")
        print("   Loading AI models (this may take a moment)...\n")
        
        # Load AI model
        try:
            ai_model = load_model(hf_token=env.get("HF_TOKEN"))
            process_ticket(args.ticket, db, ai_model, logger)
        except Exception as e:
            print(f"\n❌ Error loading AI model: {str(e)}")
            print("Please ensure you have installed all requirements:")
            print("  pip install -r requirements.txt")
            sys.exit(1)
    
    elif args.action == "list":
        list_tickets(db, limit=args.limit)
    
    elif args.action == "stats":
        show_statistics(db)


if __name__ == "__main__":
    main()
