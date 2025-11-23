# -*- coding: utf-8 -*-
"""
MediDose - Welcome Dialog
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *


class WelcomeDialog:
    """Simple welcome screen shown on first app start"""

    def __init__(self, parent):
        self.parent = parent
        self.result = None

        # Create welcome window
        self.window = ttk.Toplevel(parent)
        self.window.title("Witaj w MediDose!")
        self.window.geometry("550x650")
        self.window.transient(parent)
        self.window.grab_set()

        # Center window
        self.window.update_idletasks()
        x = (self.window.winfo_screenwidth() // 2) - (550 // 2)
        y = (self.window.winfo_screenheight() // 2) - (650 // 2)
        self.window.geometry(f"550x650+{x}+{y}")

        # Prevent closing
        self.window.protocol("WM_DELETE_WINDOW", self.on_close)

        # Create content
        self.create_widgets()

    def create_widgets(self):
        """Create welcome screen widgets"""
        main_frame = ttk.Frame(self.window, padding=30)
        main_frame.pack(fill=BOTH, expand=YES)

        # Logo/Title
        logo = ttk.Label(
            main_frame,
            text="💊",
            font=("Helvetica", 80)
        )
        logo.pack(pady=(20, 10))

        title = ttk.Label(
            main_frame,
            text="MediDose",
            font=("Helvetica", 36, "bold"),
            bootstyle=PRIMARY
        )
        title.pack(pady=(0, 10))

        subtitle = ttk.Label(
            main_frame,
            text="Kalkulator Dawek Leków Pediatrycznych",
            font=("Helvetica", 12)
        )
        subtitle.pack(pady=(0, 30))

        # Description
        desc_text = (
            "Witamy w MediDose - nowoczesnej aplikacji do obliczania\n"
            "bezpiecznych dawek leków dla dzieci.\n\n"
            "Aplikacja zawiera bazę 20 popularnych leków pediatrycznych,\n"
            "automatycznie oblicza dawki na podstawie wagi i wieku dziecka,\n"
            "oraz dostarcza ważnych ostrzeżeń bezpieczeństwa."
        )

        desc = ttk.Label(
            main_frame,
            text=desc_text,
            font=("Helvetica", 11),
            justify=CENTER
        )
        desc.pack(pady=(0, 40))

        # Warning
        warning = ttk.Label(
            main_frame,
            text="⚠️ Aplikacja nie zastępuje konsultacji z lekarzem",
            font=("Helvetica", 10, "italic"),
            bootstyle=WARNING
        )
        warning.pack(pady=(0, 30))

        # Start button
        start_btn = ttk.Button(
            main_frame,
            text="🚀 Rozpocznij konfigurację",
            command=self.start_setup,
            bootstyle=SUCCESS,
            width=30
        )
        start_btn.pack(pady=10)
        start_btn.focus()

        # Bind Enter key
        start_btn.bind('<Return>', lambda e: self.start_setup())

    def start_setup(self):
        """Start configuration wizard"""
        self.result = True
        self.window.destroy()

    def on_close(self):
        """Handle window close attempt"""
        # Don't allow closing - must click button
        pass
