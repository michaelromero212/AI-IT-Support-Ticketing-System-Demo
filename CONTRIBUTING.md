# 🤝 Contributing to AI IT Support Ticketing System

Thank you for your interest in contributing! This guide will help you get started.

## 🚀 Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/AI-IT-Support-Ticketing-System-Demo.git
   cd AI-IT-Support-Ticketing-System-Demo
   ```

3. **Set up development environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## 💡 Ideas for Contributions

### Easy (Good First Issues)
- Add more ticket categories (e.g., hardware, software installation)
- Improve solution templates for each category
- Add more sample tickets for testing
- Enhance UI styling and themes
- Add export functionality (CSV, PDF)
- Improve error messages and user feedback

### Medium
- Add ticket priority levels (low, medium, high, critical)
- Implement ticket assignment to support agents
- Add search and filter capabilities
- Create ticket status tracking (open, in-progress, resolved)
- Add email notifications for new tickets
- Implement ticket commenting/notes system

### Advanced
- Fine-tune classification model on custom dataset
- Add multi-language support
- Implement user authentication and roles
- Create REST API for ticket management
- Add real-time ticket dashboard with WebSockets
- Integrate with external ticketing systems (Jira, ServiceNow)
- Add sentiment analysis for ticket urgency
- Implement automated ticket routing

## 🏗️ Project Structure

```
src/
├── database.py     # SQLite operations
├── model.py        # AI model logic
├── utils.py        # Helper functions
└── main.py         # CLI interface

ui/
└── app.py         # Streamlit web interface
```

## 🧪 Testing Your Changes

1. **Test imports**:
   ```bash
   python test_setup.py
   ```

2. **Test CLI**:
   ```bash
   python src/main.py submit --ticket "Test ticket"
   python src/main.py list
   python src/main.py stats
   ```

3. **Test Streamlit UI**:
   ```bash
   streamlit run ui/app.py
   ```

## 📝 Code Style Guidelines

### Python
- Follow PEP 8 style guide
- Use type hints where appropriate
- Add docstrings to all functions and classes
- Keep functions small and focused
- Use meaningful variable names

### Example:
```python
def process_ticket(ticket_text: str, category: str) -> Dict[str, Any]:
    """
    Process a support ticket and generate a solution.
    
    Args:
        ticket_text: The ticket description
        category: The classified category
    
    Returns:
        Dictionary containing processing results
    """
    # Implementation here
    pass
```

### Documentation
- Update README.md if adding new features
- Add inline comments for complex logic
- Update SAMPLE_TICKETS.md with new examples if relevant

## 🐛 Reporting Bugs

When reporting bugs, please include:
- Python version
- Operating system
- Steps to reproduce
- Expected behavior
- Actual behavior
- Error messages (if any)
- Screenshots (if applicable)

## 🎯 Pull Request Process

1. **Update documentation** as needed
2. **Test your changes** thoroughly
3. **Commit with clear messages**:
   ```bash
   git commit -m "Add feature: ticket priority levels"
   ```

4. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

5. **Open a Pull Request** with:
   - Clear title describing the change
   - Description of what changed and why
   - Screenshots/examples if applicable
   - Reference any related issues

## 🔍 Code Review

Pull requests will be reviewed for:
- ✅ Code quality and style
- ✅ Test coverage
- ✅ Documentation updates
- ✅ No breaking changes (or clearly documented)
- ✅ Security considerations

## 📊 Adding New Features

### Adding a New Ticket Category

1. Update `CATEGORIES` in `src/model.py`:
   ```python
   CATEGORIES = [
       "networking",
       "login_issues",
       "performance",
       "billing",
       "hardware",  # New category
       "other"
   ]
   ```

2. Add template solution in `_get_template_solution()`:
   ```python
   "hardware": (
       "1. Check physical connections...\n"
       "2. Verify device power...\n"
       # More steps
   )
   ```

3. Update UI emoji mapping in `src/utils.py`:
   ```python
   def get_category_emoji(category: str) -> str:
       emojis = {
           # ... existing categories
           "hardware": "🖥️"
       }
   ```

### Adding a New AI Model

1. Add model initialization in `src/model.py`:
   ```python
   def _init_new_model(self):
       self.new_model = pipeline(
           "task-type",
           model="model-name",
           device=self.device
       )
   ```

2. Use the model in processing:
   ```python
   def new_feature(self, text: str):
       result = self.new_model(text)
       return result
   ```

## 🔐 Security Guidelines

- Never commit API keys or tokens
- Use environment variables for sensitive data
- Validate all user inputs
- Sanitize database queries (use parameterized queries)
- Keep dependencies updated

## 📚 Resources

- [Hugging Face Transformers Docs](https://huggingface.co/docs/transformers)
- [Streamlit Documentation](https://docs.streamlit.io)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [Python Best Practices](https://docs.python-guide.org/)

## ❓ Questions?

- Open an issue for discussion
- Check existing issues and PRs first
- Be respectful and constructive

## 📜 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing! 🎉**
