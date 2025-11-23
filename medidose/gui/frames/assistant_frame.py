# -*- coding: utf-8 -*-
"""
MediDose - Assistant Frame (GPT Chat)
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox

from ...services.gpt_service import gpt_service
from ...calculator.dose_engine import calculator


class AssistantFrame(ttk.Frame):
    """Assistant tab with GPT chat interface"""

    def __init__(self, parent, app):
        super().__init__(parent, padding=20)
        self.app = app

        # Conversation history
        self.conversation_history = []

        # Create layout
        self.create_widgets()
        self.check_api_status()

    def create_widgets(self):
        """Create chat interface"""
        # Header
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=X, pady=(0, 20))

        ttk.Label(
            header_frame,
            text="🤖 Asystent farmaceutyczny GPT",
            font=("Helvetica", 18, "bold"),
            bootstyle=PRIMARY
        ).pack(side=LEFT)

        # API status indicator
        self.status_label = ttk.Label(
            header_frame,
            text="",
            font=("Helvetica", 10),
            bootstyle=INFO
        )
        self.status_label.pack(side=RIGHT)

        # Disclaimer
        disclaimer_frame = ttk.Frame(self, bootstyle=WARNING)
        disclaimer_frame.pack(fill=X, pady=(0, 15))

        ttk.Label(
            disclaimer_frame,
            text="⚠️ UWAGA: Odpowiedzi asystenta służą wyłącznie celom informacyjnym. Zawsze konsultuj się z lekarzem!",
            font=("Helvetica", 10),
            bootstyle=f"{WARNING}-inverse",
            wraplength=900
        ).pack(pady=10, padx=15)

        # Chat display area
        chat_frame = ttk.Frame(self)
        chat_frame.pack(fill=BOTH, expand=YES, pady=(0, 15))

        scrollbar = ttk.Scrollbar(chat_frame)
        scrollbar.pack(side=RIGHT, fill=Y)

        self.chat_text = ttk.Text(
            chat_frame,
            wrap=WORD,
            font=("Helvetica", 11),
            height=12,  # Limit height so input controls are visible in default window size
            yscrollcommand=scrollbar.set,
            state=DISABLED
        )
        self.chat_text.pack(side=LEFT, fill=BOTH, expand=YES)
        scrollbar.config(command=self.chat_text.yview)

        # Configure text tags for styling
        self.chat_text.tag_config('user', foreground='#0d6efd', font=("Helvetica", 11, "bold"))
        self.chat_text.tag_config('assistant', foreground='#198754', font=("Helvetica", 11, "bold"))
        self.chat_text.tag_config('system', foreground='#6c757d', font=("Helvetica", 10, "italic"))
        self.chat_text.tag_config('error', foreground='#dc3545', font=("Helvetica", 11))

        # Input area
        input_frame = ttk.Frame(self)
        input_frame.pack(fill=X, side=BOTTOM)

        # Context checkbox
        context_frame = ttk.Frame(input_frame)
        context_frame.pack(fill=X, pady=(0, 10))

        self.use_context_var = ttk.BooleanVar(value=True)
        ttk.Checkbutton(
            context_frame,
            text="Dołącz informacje o aktywnym profilu dziecka",
            variable=self.use_context_var,
            bootstyle="primary-round-toggle"
        ).pack(side=LEFT)

        # Question entry
        entry_container = ttk.Frame(input_frame)
        entry_container.pack(fill=X)

        self.question_var = ttk.StringVar()
        self.question_entry = ttk.Entry(
            entry_container,
            textvariable=self.question_var,
            font=("Helvetica", 12)
        )
        self.question_entry.pack(side=LEFT, fill=X, expand=YES, padx=(0, 10))
        self.question_entry.bind('<Return>', lambda e: self.send_question())

        # Send button
        self.send_btn = ttk.Button(
            entry_container,
            text="📤 Wyślij",
            command=self.send_question,
            bootstyle=SUCCESS,
            width=15
        )
        self.send_btn.pack(side=RIGHT)

        # Quick action buttons
        actions_frame = ttk.Frame(input_frame)
        actions_frame.pack(fill=X, pady=(10, 0))

        ttk.Button(
            actions_frame,
            text="🗑️ Wyczyść konwersację",
            command=self.clear_chat,
            bootstyle=SECONDARY,
            width=20
        ).pack(side=LEFT, padx=(0, 10))

        ttk.Button(
            actions_frame,
            text="🔄 Test połączenia",
            command=self.test_connection,
            bootstyle=INFO,
            width=18
        ).pack(side=LEFT)

        # Welcome message
        self.add_system_message("Witaj! Jestem asystentem farmaceutycznym. Możesz zapytać mnie o leki, dawkowanie, objawy i inne kwestie medyczne związane z pediatrią.")

    def check_api_status(self):
        """Check if GPT API is available"""
        if gpt_service.is_available():
            self.status_label.config(
                text="✓ API aktywne",
                bootstyle=SUCCESS
            )
        else:
            self.status_label.config(
                text="✗ Brak klucza API",
                bootstyle=DANGER
            )
            self.send_btn.config(state=DISABLED)
            self.add_system_message("Asystent niedostępny: brak klucza OpenAI API. Skonfiguruj w zakładce Ustawienia.")

    def send_question(self):
        """Send question to GPT"""
        question = self.question_var.get().strip()
        if not question:
            return

        # Clear input
        self.question_var.set("")

        # Display user question
        self.add_message("Ty", question, 'user')

        # Disable send while processing
        self.send_btn.config(state=DISABLED, text="⏳ Przetwarzam...")

        # Build context if enabled
        context = None
        if self.use_context_var.get() and self.app.active_child:
            age = calculator.calculate_age(self.app.active_child.birth_date)
            context = {
                'child_name': self.app.active_child.name,
                'age': age,
                'weight': self.app.active_child.weight
            }
            if self.app.active_child.height:
                context['height'] = self.app.active_child.height

        # Call GPT (this should ideally be async, but keeping it simple)
        result = gpt_service.ask(
            question=question,
            context=context,
            conversation_history=self.conversation_history
        )

        # Re-enable send button
        self.send_btn.config(state=NORMAL, text="📤 Wyślij")

        if result['success']:
            # Display response
            self.add_message("Asystent", result['response'], 'assistant')

            # Update conversation history
            self.conversation_history.append({"role": "user", "content": question})
            self.conversation_history.append({"role": "assistant", "content": result['response']})

            # Limit history to last 10 messages (5 exchanges)
            if len(self.conversation_history) > 10:
                self.conversation_history = self.conversation_history[-10:]
        else:
            # Display error
            error_msg = result.get('error', 'Nieznany błąd')
            self.add_message("System", f"Błąd: {error_msg}", 'error')

    def add_message(self, sender: str, message: str, tag: str):
        """Add message to chat display"""
        self.chat_text.config(state=NORMAL)

        # Sender
        self.chat_text.insert(END, f"{sender}:\n", tag)

        # Message
        self.chat_text.insert(END, f"{message}\n\n")

        # Scroll to bottom
        self.chat_text.see(END)

        self.chat_text.config(state=DISABLED)

    def add_system_message(self, message: str):
        """Add system message"""
        self.chat_text.config(state=NORMAL)
        self.chat_text.insert(END, f"ℹ️ {message}\n\n", 'system')
        self.chat_text.see(END)
        self.chat_text.config(state=DISABLED)

    def clear_chat(self):
        """Clear chat history"""
        if messagebox.askyesno(
            "Wyczyść konwersację",
            "Czy na pewno chcesz wyczyścić całą konwersację?"
        ):
            self.chat_text.config(state=NORMAL)
            self.chat_text.delete(1.0, END)
            self.chat_text.config(state=DISABLED)

            self.conversation_history = []
            self.add_system_message("Konwersacja wyczyszczona. Możesz zadać nowe pytanie.")

    def test_connection(self):
        """Test GPT API connection"""
        self.add_system_message("Testuję połączenie z OpenAI API...")

        result = gpt_service.test_connection()

        if result['success']:
            self.add_system_message("✓ " + result['message'])
        else:
            self.add_system_message("✗ Błąd: " + result['error'])
