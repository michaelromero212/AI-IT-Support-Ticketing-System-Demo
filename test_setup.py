"""
Quick test script to verify the installation and basic functionality.
Run this after installing requirements to ensure everything works.
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def test_imports():
    """Test that all required packages can be imported."""
    print("Testing imports...")
    
    try:
        import torch
        print("✅ PyTorch imported successfully")
    except ImportError as e:
        print(f"❌ PyTorch import failed: {e}")
        return False
    
    try:
        import transformers
        print("✅ Transformers imported successfully")
    except ImportError as e:
        print(f"❌ Transformers import failed: {e}")
        return False
    
    try:
        import streamlit
        print("✅ Streamlit imported successfully")
    except ImportError as e:
        print(f"❌ Streamlit import failed: {e}")
        return False
    
    try:
        import pandas
        print("✅ Pandas imported successfully")
    except ImportError as e:
        print(f"❌ Pandas import failed: {e}")
        return False
    
    try:
        from src.database import TicketDatabase
        print("✅ Database module imported successfully")
    except ImportError as e:
        print(f"❌ Database module import failed: {e}")
        return False
    
    try:
        from src.utils import setup_logging, load_environment
        print("✅ Utils module imported successfully")
    except ImportError as e:
        print(f"❌ Utils module import failed: {e}")
        return False
    
    return True


def test_database():
    """Test database functionality."""
    print("\nTesting database...")
    
    try:
        from src.database import TicketDatabase
        
        # Create test database
        db = TicketDatabase(db_path="data/test_tickets.db")
        print("✅ Database connection successful")
        
        # Test adding a ticket
        ticket_id = db.add_ticket(
            ticket_text="Test ticket",
            category="other",
            recommended_solution="Test solution",
            confidence_score=0.95
        )
        print(f"✅ Ticket #{ticket_id} created successfully")
        
        # Test retrieving tickets
        tickets = db.get_all_tickets()
        print(f"✅ Retrieved {len(tickets)} ticket(s)")
        
        # Test statistics
        stats = db.get_category_statistics()
        print(f"✅ Category statistics: {stats}")
        
        return True
    
    except Exception as e:
        print(f"❌ Database test failed: {e}")
        return False


def test_model_loading():
    """Test that models can be loaded (may take time on first run)."""
    print("\nTesting model loading (this may take a few minutes on first run)...")
    print("Note: Models will be downloaded (~500MB) if not cached.")
    
    try:
        from src.model import load_model
        
        print("Loading AI models...")
        model = load_model()
        print("✅ AI model loaded successfully")
        
        # Test classification
        print("\nTesting classification...")
        category, confidence = model.classify_ticket("I cannot connect to WiFi")
        print(f"✅ Classification successful: {category} ({confidence:.2%} confidence)")
        
        return True
    
    except Exception as e:
        print(f"❌ Model loading failed: {e}")
        print("This is usually due to:")
        print("  1. First-time model download (try again)")
        print("  2. Insufficient memory (need ~2GB RAM)")
        print("  3. Network issues during download")
        return False


def main():
    """Run all tests."""
    print("="*60)
    print("AI IT Support Ticketing System - Installation Test")
    print("="*60)
    print()
    
    # Test imports
    if not test_imports():
        print("\n❌ Import tests failed. Please run:")
        print("   pip install -r requirements.txt")
        return
    
    # Test database
    if not test_database():
        print("\n❌ Database tests failed.")
        return
    
    # Ask user if they want to test model loading (takes time)
    print("\n" + "="*60)
    response = input("Test AI model loading? This will download ~500MB (y/n): ")
    
    if response.lower() == 'y':
        if test_model_loading():
            print("\n" + "="*60)
            print("✅ ALL TESTS PASSED!")
            print("="*60)
            print("\nYou're ready to use the system!")
            print("\nNext steps:")
            print("  1. Start the web UI: streamlit run ui/app.py")
            print("  2. Or use the CLI: python src/main.py submit --ticket 'Your issue'")
        else:
            print("\n⚠️  Model loading failed, but other components work.")
            print("You may need to troubleshoot model loading.")
    else:
        print("\n" + "="*60)
        print("✅ Basic tests passed!")
        print("="*60)
        print("\nNote: AI models not tested. They will be loaded on first use.")
        print("\nNext steps:")
        print("  1. Start the web UI: streamlit run ui/app.py")
        print("  2. Or use the CLI: python src/main.py submit --ticket 'Your issue'")


if __name__ == "__main__":
    main()
