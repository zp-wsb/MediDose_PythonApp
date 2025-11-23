# -*- coding: utf-8 -*-
"""
MediDose - GPT Service (OpenAI Integration)
"""
import os
from typing import Optional, List, Dict
from openai import OpenAI
from ..config import DEFAULT_GPT_SYSTEM_PROMPT


class GPTService:
    """Service for interacting with OpenAI GPT API"""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize GPT service

        Args:
            api_key: OpenAI API key (if None, reads from env OPENAI_API_KEY)
        """
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        self.client = None
        self.init_error = None
        self.system_prompt = DEFAULT_GPT_SYSTEM_PROMPT

        if self.api_key:
            try:
                self.client = OpenAI(api_key=self.api_key)
            except Exception as e:
                self.init_error = str(e)
                print(f"Error initializing OpenAI client: {e}")
        else:
            self.init_error = "Brak klucza API. Skonfiguruj w Ustawieniach."

    def is_available(self) -> bool:
        """Check if GPT service is available"""
        return self.client is not None

    def set_system_prompt(self, prompt: str):
        """Set custom system prompt"""
        self.system_prompt = prompt

    def ask(
        self,
        question: str,
        context: Optional[Dict] = None,
        conversation_history: Optional[List[Dict]] = None
    ) -> Dict[str, any]:
        """
        Ask GPT a question

        Args:
            question: User's question
            context: Optional context (child info, last dose, etc.)
            conversation_history: Optional previous messages

        Returns:
            Dict with 'success', 'response', and optional 'error'
        """
        if not self.is_available():
            error_msg = self.init_error or 'Serwis GPT niedostępny. Sprawdź klucz API w Ustawieniach.'
            return {
                'success': False,
                'error': error_msg,
                'response': ''
            }

        try:
            # Build messages
            messages = [
                {"role": "system", "content": self.system_prompt}
            ]

            # Add context if provided
            if context:
                context_text = self._format_context(context)
                messages.append({
                    "role": "system",
                    "content": f"Kontekst pacjenta:\n{context_text}"
                })

            # Add conversation history
            if conversation_history:
                messages.extend(conversation_history)

            # Add current question
            messages.append({"role": "user", "content": question})

            # Call API
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",  # Cost-effective model
                messages=messages,
                temperature=0.7,
                max_tokens=800
            )

            answer = response.choices[0].message.content

            return {
                'success': True,
                'response': answer,
                'error': None
            }

        except Exception as e:
            error_msg = str(e)

            # Handle common errors
            if 'invalid_api_key' in error_msg.lower():
                error_msg = 'Nieprawidłowy klucz API. Sprawdź konfigurację w Ustawieniach.'
            elif 'rate_limit' in error_msg.lower():
                error_msg = 'Przekroczono limit zapytań. Spróbuj ponownie za chwilę.'
            elif 'network' in error_msg.lower() or 'connection' in error_msg.lower():
                error_msg = 'Brak połączenia z internetem.'

            return {
                'success': False,
                'error': error_msg,
                'response': ''
            }

    def _format_context(self, context: Dict) -> str:
        """Format context dict into readable text"""
        lines = []

        if 'child_name' in context:
            lines.append(f"Imię dziecka: {context['child_name']}")
        if 'age' in context:
            lines.append(f"Wiek: {context['age']} lat")
        if 'weight' in context:
            lines.append(f"Waga: {context['weight']} kg")
        if 'height' in context:
            lines.append(f"Wzrost: {context['height']} cm")

        if 'last_medicine' in context:
            lines.append(f"\nOstatni lek: {context['last_medicine']}")
        if 'last_dose' in context:
            lines.append(f"Ostatnia dawka: {context['last_dose']}")

        return '\n'.join(lines)

    def test_connection(self) -> Dict[str, any]:
        """Test API connection"""
        if not self.is_available():
            return {
                'success': False,
                'error': 'Brak klucza API'
            }

        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "user", "content": "Test connection. Reply with OK."}
                ],
                max_tokens=10
            )

            return {
                'success': True,
                'message': 'Połączenie z OpenAI działa poprawnie'
            }

        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }


# Singleton instance
gpt_service = GPTService()
