"""
Script to populate the database with realistic sample tickets.
Run this to add demo data for testing and demonstration.
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from src.database import TicketDatabase
from src.model import load_model
from src.utils import setup_logging, load_environment

# Sample tickets with realistic IT issues
SAMPLE_TICKETS = [
    # Networking Issues
    "I cannot connect to the office WiFi. My laptop detects the network but when I enter the password, it says 'Unable to join network'. Other colleagues can connect fine from the same location.",
    
    "The VPN connection keeps dropping every 10-15 minutes. I have to reconnect multiple times during meetings which is very disruptive. I'm using the Cisco AnyConnect client on macOS.",
    
    "Internet speed is extremely slow today. Websites take forever to load and video calls are constantly buffering. My speed test shows only 2 Mbps download when we should have 100 Mbps.",
    
    "I'm getting a 'DNS server not responding' error when trying to access internal company resources. External websites work fine but I can't reach anything on our intranet.",
    
    # Login Issues
    "I forgot my password and the reset link isn't working. When I click 'Forgot Password', it says an email was sent but I haven't received anything in over an hour. Checked spam folder too.",
    
    "My account has been locked after too many failed login attempts. I was sure I was using the correct password but it kept rejecting it. Now I can't log in at all and need urgent access.",
    
    "Two-factor authentication stopped working. I'm entering the correct code from my authenticator app but the system says it's invalid or expired. I've tried multiple times.",
    
    "I can't log into my email account on my phone. It works fine on my laptop but on mobile it says 'Authentication failed'. I've tried deleting and re-adding the account.",
    
    # Performance Issues
    "My computer has been running extremely slow for the past week. It takes 15 minutes to boot up and applications freeze constantly. The fan is also running at full speed all the time.",
    
    "Excel crashes every time I try to open our Q4 sales spreadsheet. The file has about 100,000 rows. I get an error saying 'Excel has stopped working' and it just closes.",
    
    "The CRM software is unbearably slow. It takes 30+ seconds to load each customer record and sometimes it times out completely. This is seriously impacting my ability to help customers.",
    
    "My Outlook is freezing whenever I try to search for old emails. The search box becomes unresponsive and I have to force quit and restart. This happens multiple times per day.",
    
    # Billing Issues
    "I was charged twice for my monthly subscription this month. I see two identical charges of $99.99 on my credit card statement both dated November 15th. Please refund the duplicate charge.",
    
    "I cancelled my subscription on October 20th and received a confirmation email, but I was still charged on November 1st. Can you please process a refund and confirm the cancellation?",
    
    "The invoice I received doesn't match the quote I was given. I was quoted $500/month for the Enterprise plan but the invoice shows $750. Can someone provide an itemized breakdown?",
    
    "My payment method on file expired and I tried to update it but the system won't accept my new card. It keeps saying 'Invalid card number' even though the card works everywhere else.",
    
    # Other Issues
    "I can't print to the office printer on Floor 3. The print jobs get stuck in the queue and never actually print. I've tried restarting both my computer and the printer with no luck.",
    
    "Outlook keeps showing 'Disconnected' status and I'm not receiving new emails. I can send emails but nothing is coming in. This started around 9 AM this morning.",
    
    "I accidentally deleted an important presentation file from the shared drive yesterday around 3 PM. The file was called 'Q4_Results_Final.pptx'. Is there any way to recover it?",
    
    "The conference room booking system isn't working. When I try to book a room, I get an error message saying 'Service unavailable'. I need to book a room for a meeting in 2 hours.",
]

def populate_database():
    """Populate the database with sample tickets."""
    print("=" * 70)
    print("AI IT Support Ticketing System - Database Population")
    print("=" * 70)
    print()
    
    # Initialize system
    env = load_environment()
    setup_logging(env.get("LOG_LEVEL", "INFO"))
    
    print("📦 Initializing database...")
    db = TicketDatabase()
    
    # Check if database already has tickets
    existing_count = db.get_total_ticket_count()
    if existing_count > 0:
        print(f"\n⚠️  Database already contains {existing_count} tickets.")
        response = input("Do you want to add more sample tickets? (y/n): ")
        if response.lower() != 'y':
            print("Cancelled.")
            return
    
    print("\n🤖 Loading AI models...")
    print("   (This may take a moment on first run)")
    try:
        ai_model = load_model(hf_token=env.get("HF_TOKEN"))
        print("✅ Models loaded successfully\n")
    except Exception as e:
        print(f"❌ Error loading models: {e}")
        return
    
    print(f"📝 Processing {len(SAMPLE_TICKETS)} sample tickets...\n")
    print("-" * 70)
    
    success_count = 0
    
    for i, ticket_text in enumerate(SAMPLE_TICKETS, 1):
        try:
            # Show progress
            print(f"\n[{i}/{len(SAMPLE_TICKETS)}] Processing ticket...")
            print(f"Preview: {ticket_text[:80]}...")
            
            # Process with AI
            result = ai_model.process_ticket(ticket_text)
            
            category = result['category']
            confidence = result['confidence_score']
            solution = result['recommended_solution']
            
            # Save to database
            ticket_id = db.add_ticket(
                ticket_text=ticket_text,
                category=category,
                recommended_solution=solution,
                confidence_score=confidence
            )
            
            print(f"✅ Ticket #{ticket_id} created - Category: {category} ({confidence:.1%} confidence)")
            success_count += 1
            
        except Exception as e:
            print(f"❌ Error processing ticket: {e}")
            continue
    
    print("\n" + "=" * 70)
    print(f"✅ Successfully added {success_count}/{len(SAMPLE_TICKETS)} tickets to the database!")
    print("=" * 70)
    print()
    
    # Show final statistics
    print("📊 Database Statistics:")
    print(f"   Total Tickets: {db.get_total_ticket_count()}")
    
    category_stats = db.get_category_statistics()
    print("\n   Tickets by Category:")
    for category, count in category_stats.items():
        print(f"      • {category.replace('_', ' ').title()}: {count}")
    
    print("\n🚀 Ready to use! Start the Streamlit app with:")
    print("   streamlit run ui/app.py")
    print()


if __name__ == "__main__":
    populate_database()
