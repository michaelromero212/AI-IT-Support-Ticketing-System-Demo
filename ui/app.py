"""
Streamlit UI for the AI IT Support Ticketing System.
Provides a web interface for submitting tickets and viewing history.
"""

import streamlit as st
import pandas as pd
import sys
from pathlib import Path
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go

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
    get_category_emoji,
    TicketLogger
)


# Page configuration
st.set_page_config(
    page_title="AI IT Support System",
    page_icon="🎫",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .ticket-card {
        padding: 1rem;
        border-radius: 0.5rem;
        border: 1px solid #ddd;
        margin-bottom: 1rem;
        background-color: #f9f9f9;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def initialize_system():
    """Initialize the system components (cached)."""
    env = load_environment()
    setup_logging(env.get("LOG_LEVEL", "INFO"))
    
    db = TicketDatabase()
    logger = TicketLogger()
    
    return db, logger, env


@st.cache_resource
def load_ai_model(_env):
    """Load the AI model (cached)."""
    with st.spinner("🤖 Loading AI models... (this may take a moment on first run)"):
        model = load_model(hf_token=_env.get("HF_TOKEN"))
    return model


def display_header():
    """Display the application header."""
    st.markdown('<div class="main-header">🎫 AI IT Support Ticketing System</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Automated ticket classification and solution generation powered by AI</div>', unsafe_allow_html=True)


def submit_ticket_tab(db, ai_model, logger):
    """Display the ticket submission interface."""
    st.header("📝 Submit New Ticket")
    
    # Ticket input form
    with st.form("ticket_form"):
        ticket_text = st.text_area(
            "Describe your issue:",
            height=150,
            placeholder="Example: I cannot access my email account. When I try to login, it says my password is incorrect, but I'm sure it's right. I've tried resetting it but haven't received the email."
        )
        
        col1, col2, col3 = st.columns([1, 1, 2])
        with col1:
            submit_button = st.form_submit_button("🚀 Submit Ticket", use_container_width=True)
        with col2:
            clear_button = st.form_submit_button("🗑️ Clear", use_container_width=True)
    
    if clear_button:
        st.rerun()
    
    if submit_button:
        # Validate input
        is_valid, error_msg = validate_ticket_text(ticket_text)
        
        if not is_valid:
            st.error(f"❌ {error_msg}")
        else:
            # Process ticket
            with st.spinner("🤖 Analyzing your ticket..."):
                try:
                    result = ai_model.process_ticket(ticket_text)
                    
                    category = result['category']
                    confidence = result['confidence_score']
                    solution = result['recommended_solution']
                    
                    logger.log_classification(category, confidence)
                    logger.log_solution_generation(len(solution))
                    
                    # Save to database
                    ticket_id = db.add_ticket(
                        ticket_text=ticket_text,
                        category=category,
                        recommended_solution=solution,
                        confidence_score=confidence
                    )
                    
                    logger.log_ticket_creation(ticket_id, category)
                    
                    # Display results
                    st.success(f"✅ Ticket #{ticket_id} created successfully!")
                    
                    st.markdown("---")
                    
                    # Results in columns
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("📊 Classification")
                        st.markdown(f"**Category:** {get_category_emoji(category)} {format_category(category)}")
                        st.markdown(f"**Confidence:** {format_confidence(confidence)}")
                        
                        # Confidence progress bar
                        st.progress(confidence if confidence else 0.0)
                    
                    with col2:
                        st.subheader("💡 Recommended Solution")
                        st.info(solution)
                    
                    st.balloons()
                    
                except Exception as e:
                    st.error(f"❌ Error processing ticket: {str(e)}")
                    logger.log_error("ticket_processing", e)


def view_history_tab(db):
    """Display ticket history."""
    st.header("📚 Ticket History")
    
    tickets = db.get_all_tickets()
    
    if not tickets:
        st.info("📭 No tickets found. Submit your first ticket to get started!")
        return
    
    # Filters
    col1, col2 = st.columns([1, 3])
    
    with col1:
        categories = ["All"] + list(set(t['category'] for t in tickets))
        selected_category = st.selectbox("Filter by category:", categories)
    
    # Filter tickets
    filtered_tickets = tickets
    if selected_category != "All":
        filtered_tickets = [t for t in tickets if t['category'] == selected_category]
    
    st.markdown(f"**Showing {len(filtered_tickets)} of {len(tickets)} tickets**")
    
    # Display tickets
    for ticket in filtered_tickets:
        with st.expander(
            f"{get_category_emoji(ticket['category'])} Ticket #{ticket['id']} - {format_category(ticket['category'])} "
            f"({format_confidence(ticket['confidence_score'])})"
        ):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown(f"**Issue:**")
                st.write(ticket['ticket_text'])
                
                st.markdown(f"**Recommended Solution:**")
                st.info(ticket['recommended_solution'])
            
            with col2:
                st.markdown(f"**Details**")
                st.markdown(f"**ID:** {ticket['id']}")
                st.markdown(f"**Category:** {format_category(ticket['category'])}")
                st.markdown(f"**Confidence:** {format_confidence(ticket['confidence_score'])}")
                st.markdown(f"**Timestamp:** {ticket['timestamp'][:19].replace('T', ' ')}")


def analytics_tab(db):
    """Display analytics and statistics."""
    st.header("📈 Analytics & Statistics")
    
    tickets = db.get_all_tickets()
    
    if not tickets:
        st.info("📭 No data available yet. Submit some tickets to see analytics!")
        return
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    total_tickets = db.get_total_ticket_count()
    avg_solution_length = db.get_average_solution_length()
    category_stats = db.get_category_statistics()
    
    with col1:
        st.metric("Total Tickets", total_tickets)
    
    with col2:
        st.metric("Categories", len(category_stats))
    
    with col3:
        st.metric("Avg Solution Length", f"{avg_solution_length:.0f} chars")
    
    with col4:
        if tickets:
            avg_confidence = sum(t['confidence_score'] or 0 for t in tickets) / len(tickets)
            st.metric("Avg Confidence", f"{avg_confidence*100:.1f}%")
    
    st.markdown("---")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Tickets by Category")
        
        if category_stats:
            # Prepare data for pie chart
            categories = [format_category(cat) for cat in category_stats.keys()]
            counts = list(category_stats.values())
            
            fig = px.pie(
                values=counts,
                names=categories,
                title="Distribution of Tickets by Category",
                hole=0.3
            )
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📅 Tickets Over Time")
        
        # Create timeline data
        df = pd.DataFrame(tickets)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df['date'] = df['timestamp'].dt.date
        
        daily_counts = df.groupby('date').size().reset_index(name='count')
        
        fig = px.line(
            daily_counts,
            x='date',
            y='count',
            title="Tickets Submitted Per Day",
            markers=True
        )
        fig.update_xaxes(title_text="Date")
        fig.update_yaxes(title_text="Number of Tickets")
        st.plotly_chart(fig, use_container_width=True)
    
    # Detailed statistics table
    st.subheader("📋 Category Statistics")
    
    category_data = []
    for category, count in category_stats.items():
        category_tickets = [t for t in tickets if t['category'] == category]
        avg_conf = sum(t['confidence_score'] or 0 for t in category_tickets) / len(category_tickets)
        
        category_data.append({
            "Category": f"{get_category_emoji(category)} {format_category(category)}",
            "Count": count,
            "Percentage": f"{count/total_tickets*100:.1f}%",
            "Avg Confidence": f"{avg_conf*100:.1f}%"
        })
    
    df_stats = pd.DataFrame(category_data)
    st.dataframe(df_stats, use_container_width=True, hide_index=True)


def main():
    """Main application entry point."""
    # Initialize system
    db, logger, env = initialize_system()
    
    # Display header
    display_header()
    
    # Sidebar
    with st.sidebar:
        st.image("https://img.icons8.com/fluency/96/000000/support.png", width=80)
        st.title("Navigation")
        st.markdown("---")
        
        # Display system info
        st.subheader("ℹ️ System Info")
        st.caption(f"Total Tickets: {db.get_total_ticket_count()}")
        st.caption(f"Database: tickets.db")
        st.markdown("---")
        
        st.subheader("📚 Help")
        with st.expander("How to use"):
            st.markdown("""
            1. **Submit Ticket**: Enter your IT issue and get instant AI-powered classification and solutions
            2. **View History**: Browse all submitted tickets and their solutions
            3. **Analytics**: View insights and statistics about your tickets
            """)
        
        with st.expander("Categories"):
            st.markdown("""
            - 🌐 **Networking**: WiFi, VPN, connectivity issues
            - 🔐 **Login Issues**: Password, authentication problems
            - ⚡ **Performance**: Slow systems, lag, crashes
            - 💰 **Billing**: Payment, invoices, charges
            - ❓ **Other**: General IT support requests
            """)
    
    # Main content tabs
    tab1, tab2, tab3 = st.tabs(["📝 Submit Ticket", "📚 Ticket History", "📈 Analytics"])
    
    with tab1:
        # Load AI model only when needed
        ai_model = load_ai_model(env)
        submit_ticket_tab(db, ai_model, logger)
    
    with tab2:
        view_history_tab(db)
    
    with tab3:
        analytics_tab(db)
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: #666;'>"
        "AI IT Support Ticketing System | Powered by Hugging Face Transformers"
        "</div>",
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
