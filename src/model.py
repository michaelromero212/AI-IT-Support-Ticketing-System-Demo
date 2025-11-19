"""
AI Model module for ticket classification and solution generation.
Uses free Hugging Face models without requiring paid API keys.
"""

import os
from typing import Dict, Tuple
import logging
from transformers import (
    pipeline, 
    AutoTokenizer, 
    AutoModelForSequenceClassification,
    AutoModelForCausalLM
)
import torch


logger = logging.getLogger(__name__)


class TicketAI:
    """
    Handles AI-powered ticket classification and solution generation
    using free Hugging Face models.
    """
    
    # Category mapping for classification
    CATEGORIES = [
        "networking",
        "login_issues",
        "performance",
        "billing",
        "other"
    ]
    
    def __init__(self, hf_token: str = None):
        """
        Initialize the AI models.
        
        Args:
            hf_token: Hugging Face token (optional, for gated models)
        """
        self.hf_token = hf_token
        self.device = 0 if torch.cuda.is_available() else -1
        
        logger.info(f"Initializing models on device: {'GPU' if self.device == 0 else 'CPU'}")
        
        # Initialize classification model
        self.classifier = None
        self._init_classifier()
        
        # Initialize text generation model
        self.generator = None
        self._init_generator()
    
    def _init_classifier(self):
        """Initialize the zero-shot classification model."""
        try:
            logger.info("Loading zero-shot classification model...")
            self.classifier = pipeline(
                "zero-shot-classification",
                model="facebook/bart-large-mnli",
                device=self.device,
                token=self.hf_token
            )
            logger.info("Classification model loaded successfully")
        except Exception as e:
            logger.error(f"Error loading classification model: {e}")
            logger.info("Falling back to simpler classification model...")
            try:
                self.classifier = pipeline(
                    "zero-shot-classification",
                    model="typeform/distilbert-base-uncased-mnli",
                    device=self.device,
                    token=self.hf_token
                )
                logger.info("Fallback classification model loaded successfully")
            except Exception as e2:
                logger.error(f"Error loading fallback model: {e2}")
                raise
    
    def _init_generator(self):
        """Initialize the text generation model for solutions."""
        try:
            logger.info("Loading text generation model...")
            self.generator = pipeline(
                "text-generation",
                model="distilgpt2",
                device=self.device,
                token=self.hf_token
            )
            logger.info("Text generation model loaded successfully")
        except Exception as e:
            logger.error(f"Error loading text generation model: {e}")
            raise
    
    def classify_ticket(self, ticket_text: str) -> Tuple[str, float]:
        """
        Classify a support ticket into a category.
        
        Args:
            ticket_text: The ticket description text
        
        Returns:
            Tuple of (category, confidence_score)
        """
        try:
            # Use zero-shot classification with predefined categories
            result = self.classifier(
                ticket_text,
                candidate_labels=self.CATEGORIES,
                multi_label=False
            )
            
            category = result['labels'][0]
            confidence = result['scores'][0]
            
            logger.info(f"Classified ticket as '{category}' with confidence {confidence:.2f}")
            
            return category, confidence
        
        except Exception as e:
            logger.error(f"Error during classification: {e}")
            return "other", 0.0
    
    def generate_solution(self, ticket_text: str, category: str) -> str:
        """
        Generate a recommended solution for the ticket.
        
        Args:
            ticket_text: The ticket description text
            category: The classified category
        
        Returns:
            Recommended solution text
        """
        try:
            # Create a prompt with context
            prompt = self._build_solution_prompt(ticket_text, category)
            
            # Generate solution with parameters tuned for helpful responses
            result = self.generator(
                prompt,
                max_length=200,
                num_return_sequences=1,
                temperature=0.7,
                do_sample=True,
                top_p=0.9,
                pad_token_id=50256
            )
            
            # Extract the generated text
            full_text = result[0]['generated_text']
            
            # Extract only the solution part (after "Solution:")
            solution = self._extract_solution(full_text, prompt)
            
            logger.info("Generated solution successfully")
            
            return solution
        
        except Exception as e:
            logger.error(f"Error during solution generation: {e}")
            return self._get_template_solution(category)
    
    def _build_solution_prompt(self, ticket_text: str, category: str) -> str:
        """
        Build a prompt for solution generation.
        
        Args:
            ticket_text: The ticket description
            category: The classified category
        
        Returns:
            Formatted prompt string
        """
        category_name = category.replace("_", " ").title()
        
        prompt = f"""IT Support Ticket Analysis:
Category: {category_name}
Issue: {ticket_text[:200]}

Solution:"""
        
        return prompt
    
    def _extract_solution(self, full_text: str, prompt: str) -> str:
        """
        Extract the solution from generated text.
        
        Args:
            full_text: The complete generated text
            prompt: The original prompt
        
        Returns:
            Extracted solution text
        """
        # Remove the prompt part
        solution = full_text[len(prompt):].strip()
        
        # Clean up the solution
        if not solution or len(solution) < 20:
            # If generation didn't produce good results, use template
            return self._get_template_solution(None)
        
        # Take only the first few sentences
        sentences = solution.split('.')
        cleaned_solution = '. '.join(sentences[:3]).strip()
        if cleaned_solution and not cleaned_solution.endswith('.'):
            cleaned_solution += '.'
        
        return cleaned_solution if cleaned_solution else solution[:200]
    
    def _get_template_solution(self, category: str) -> str:
        """
        Get a template-based solution when generation fails.
        
        Args:
            category: The ticket category
        
        Returns:
            Template solution text
        """
        templates = {
            "networking": (
                "1. Check if the device is connected to the network.\n"
                "2. Restart the router/modem and wait 30 seconds.\n"
                "3. Verify network settings and DNS configuration.\n"
                "4. Test connectivity with ping command.\n"
                "5. Contact network administrator if issue persists."
            ),
            "login_issues": (
                "1. Verify username and password are correct (check caps lock).\n"
                "2. Clear browser cache and cookies.\n"
                "3. Try password reset if available.\n"
                "4. Check if account is locked or expired.\n"
                "5. Contact IT support for account unlock or reset."
            ),
            "performance": (
                "1. Check system resource usage (CPU, memory, disk).\n"
                "2. Close unnecessary applications and browser tabs.\n"
                "3. Clear temporary files and cache.\n"
                "4. Restart the application or system.\n"
                "5. Check for system updates and install if available."
            ),
            "billing": (
                "1. Review recent billing statements and invoices.\n"
                "2. Verify payment method and billing information.\n"
                "3. Check for any pending or failed transactions.\n"
                "4. Contact billing department with specific invoice details.\n"
                "5. Request itemized breakdown if charges are unclear."
            ),
            "other": (
                "1. Document the exact steps to reproduce the issue.\n"
                "2. Gather relevant error messages or screenshots.\n"
                "3. Note when the issue first occurred.\n"
                "4. Try restarting the application or system.\n"
                "5. Contact IT support with detailed information for further assistance."
            )
        }
        
        return templates.get(category, templates["other"])
    
    def process_ticket(self, ticket_text: str) -> Dict[str, any]:
        """
        Process a ticket end-to-end: classify and generate solution.
        
        Args:
            ticket_text: The ticket description text
        
        Returns:
            Dictionary with category, confidence, and solution
        """
        # Classify the ticket
        category, confidence = self.classify_ticket(ticket_text)
        
        # Generate a solution
        solution = self.generate_solution(ticket_text, category)
        
        return {
            "category": category,
            "confidence_score": confidence,
            "recommended_solution": solution
        }


def load_model(hf_token: str = None) -> TicketAI:
    """
    Factory function to load and return the TicketAI model.
    
    Args:
        hf_token: Hugging Face token (optional)
    
    Returns:
        Initialized TicketAI instance
    """
    return TicketAI(hf_token=hf_token)
