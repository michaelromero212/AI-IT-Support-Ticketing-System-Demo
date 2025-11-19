# 🎫 AI IT Support Ticketing System Demo

A fully functional AI-powered IT support ticketing system that automatically classifies support tickets and generates recommended solutions using free Hugging Face models. Features both a CLI tool and a beautiful Streamlit web interface.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![AI](https://img.shields.io/badge/AI-Hugging%20Face-yellow.svg)

## 🌟 Features

- **🤖 AI-Powered Classification**: Automatically categorizes tickets into:
  - 🌐 Networking
  - 🔐 Login Issues
  - ⚡ Performance
  - 💰 Billing
  - ❓ Other

- **💡 Smart Solution Generation**: AI generates context-aware recommended solutions
- **📊 Analytics Dashboard**: View ticket statistics and trends
- **💾 Local Storage**: SQLite database for ticket history
- **🖥️ Dual Interface**: 
  - CLI tool for quick ticket submission
  - Streamlit web UI for comprehensive ticket management
- **🔒 Secure**: No hardcoded secrets, environment-based configuration
- **🆓 100% Free**: Uses only free Hugging Face models (no API keys required)

## 🏗️ Project Structure

```
AI-IT-Support-Ticketing-System-Demo/
├── README.md                    # This file
├── .gitignore                   # Git ignore rules
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variable template
├── data/
│   └── tickets.db              # SQLite database (auto-created)
├── src/
│   ├── main.py                 # CLI entry point
│   ├── model.py                # AI model logic
│   ├── database.py             # Database operations
│   └── utils.py                # Helper functions
└── ui/
    └── app.py                  # Streamlit web interface
```

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- 4GB+ RAM recommended for AI models

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd AI-IT-Support-Ticketing-System-Demo
```

### 2. Create Virtual Environment ⚠️ **REQUIRED**

**This step is essential!** Always use a virtual environment to avoid conflicts with system Python packages.

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` at the beginning of your terminal prompt when activated.

### 3. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Note:** First installation may take 5-10 minutes as it downloads AI models (~500MB).

### 4. Configure Environment (Optional)

The system works without any configuration! However, if you want to use gated Hugging Face models:

```bash
cp .env.example .env
```

Edit `.env` and add your Hugging Face token (get one at https://huggingface.co/settings/tokens):

```env
HF_TOKEN=your_token_here
LOG_LEVEL=INFO
```

**For this demo, no token is required** as we use free, open models.

## 📖 Usage

### Option 1: Streamlit Web Interface (Recommended)

Start the web application:

```bash
streamlit run ui/app.py
```

The app will open in your browser at `http://localhost:8501`

**Features:**
- ✍️ Submit tickets with instant AI analysis
- 📚 Browse complete ticket history
- 📈 View analytics and statistics
- 🎨 Beautiful, intuitive interface

### Option 2: Command Line Interface

#### Submit a New Ticket

```bash
python src/main.py submit --ticket "I cannot connect to the office WiFi network"
```

Example output:
```
============================================================
Processing Ticket...
============================================================

📝 Ticket Text:
I cannot connect to the office WiFi network

🤖 Analyzing ticket with AI...

✅ Classification Complete!
   Category: Networking
   Confidence: 92.3%

💡 Recommended Solution:
------------------------------------------------------------
1. Check if the device is connected to the network.
2. Restart the router/modem and wait 30 seconds.
3. Verify network settings and DNS configuration.
4. Test connectivity with ping command.
5. Contact network administrator if issue persists.
------------------------------------------------------------

💾 Saving to database...
✅ Ticket #1 created successfully!
============================================================
```

#### List Recent Tickets

```bash
python src/main.py list
```

Show more tickets:
```bash
python src/main.py list --limit 20
```

#### View Statistics

```bash
python src/main.py stats
```

## 🎯 Example Tickets to Try

Test the system with these example tickets:

1. **Networking Issue:**
   ```
   "I cannot connect to the VPN. It keeps saying authentication failed."
   ```

2. **Login Problem:**
   ```
   "I forgot my password and the reset link isn't working. Please help!"
   ```

3. **Performance Issue:**
   ```
   "My computer is running very slow. Applications take forever to open."
   ```

4. **Billing Question:**
   ```
   "I was charged twice for my subscription this month. Can you check?"
   ```

## 🧠 AI Models Used

This project uses **100% free** Hugging Face models:

1. **Classification**: `facebook/bart-large-mnli` or `typeform/distilbert-base-uncased-mnli`
   - Zero-shot classification for ticket categorization
   - No training required
   - High accuracy across domains

2. **Solution Generation**: `distilgpt2`
   - Lightweight text generation model
   - Runs efficiently on CPU
   - Template-enhanced responses

**Why These Models?**
- ✅ Completely free
- ✅ No API keys required
- ✅ Run locally on your machine
- ✅ Privacy-friendly (no data sent to external APIs)
- ✅ Production-ready performance

## 📊 Database Schema

The system uses SQLite with the following schema:

```sql
CREATE TABLE tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_text TEXT NOT NULL,
    category TEXT NOT NULL,
    recommended_solution TEXT NOT NULL,
    timestamp TEXT NOT NULL,
    confidence_score REAL
);
```

## 🔧 Advanced Configuration

### Custom Database Path

```bash
python src/main.py submit --ticket "Your issue" --db-path "custom/path/tickets.db"
```

### Logging

Logs are automatically saved to `logs/app_YYYYMMDD.log`

Adjust log level in `.env`:
```env
LOG_LEVEL=DEBUG  # Options: DEBUG, INFO, WARNING, ERROR, CRITICAL
```

## 🐛 Troubleshooting

### Issue: "Import error: torch not found"

**Solution:** Reinstall dependencies:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Issue: "Model download is slow"

**Solution:** First run downloads ~500MB of models. Subsequent runs use cached models.

### Issue: "Out of memory error"

**Solution:** The models require ~2GB RAM. Close other applications or use a machine with more memory.

### Issue: "Streamlit won't start"

**Solution:** Make sure port 8501 is available:
```bash
# Kill any process using port 8501
lsof -ti:8501 | xargs kill -9
streamlit run ui/app.py
```

## 📦 Requirements Breakdown

- `transformers`: Hugging Face transformers library for AI models
- `torch`: PyTorch for model inference
- `streamlit`: Web interface framework
- `python-dotenv`: Environment variable management
- `pandas`: Data manipulation for analytics
- `accelerate`: Model loading optimization
- `plotly`: Interactive charts and graphs

## 🔐 Security Best Practices

- ✅ `.env` is gitignored (never commit secrets)
- ✅ Environment variables for sensitive data
- ✅ No hardcoded credentials
- ✅ Local processing (no external API calls)
- ✅ `.env.example` provided for reference

## 🚀 Deployment Options

### Local Development
Follow the Quick Start guide above.

### Docker (Optional)
Create a `Dockerfile`:
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "ui/app.py"]
```

### Production Considerations
- Use PostgreSQL instead of SQLite for multi-user scenarios
- Add authentication for web interface
- Implement rate limiting
- Set up proper logging and monitoring
- Use larger/fine-tuned models for better accuracy

## 🎓 Learning Resources

- [Hugging Face Transformers Documentation](https://huggingface.co/docs/transformers)
- [Streamlit Documentation](https://docs.streamlit.io)
- [PyTorch Documentation](https://pytorch.org/docs)

## 📝 License

MIT License - feel free to use this project for learning, development, or production!

## 🤝 Contributing

This is a demo project, but suggestions and improvements are welcome!

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 🙏 Acknowledgments

- **Hugging Face** for providing free, open-source AI models
- **Streamlit** for the amazing web framework
- **PyTorch** for the deep learning foundation

## 📞 Support

If you encounter any issues:
1. Check the Troubleshooting section above
2. Review the logs in `logs/` directory
3. Open an issue on GitHub

---

**Built with ❤️ using free and open-source tools**

*Ready to deploy to GitHub and start automating IT support!* 🚀
