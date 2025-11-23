# -*- coding: utf-8 -*-
"""
MediDose - Custom Card Widgets
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *


class DoseResultCard(ttk.Frame):
    """Card widget for displaying dose calculation results"""

    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.configure(bootstyle=LIGHT, relief=SOLID, borderwidth=1)
        self.pack_configure(padx=10, pady=10, fill=BOTH, expand=YES)

        # Header
        header_frame = ttk.Frame(self, bootstyle=SUCCESS)
        header_frame.pack(fill=X, padx=2, pady=2)

        self.title_label = ttk.Label(
            header_frame,
            text="Obliczona dawka",
            font=("Helvetica", 16, "bold"),
            bootstyle=f"{SUCCESS}-inverse"
        )
        self.title_label.pack(pady=10, padx=15)

        # Content
        self.content_frame = ttk.Frame(self)
        self.content_frame.pack(fill=BOTH, expand=YES, padx=20, pady=20)

        # Result fields
        self.medicine_label = ttk.Label(
            self.content_frame,
            text="",
            font=("Helvetica", 14, "bold")
        )
        self.medicine_label.pack(anchor=W, pady=(0, 15))

        self.dose_label = ttk.Label(
            self.content_frame,
            text="",
            font=("Helvetica", 18, "bold"),
            bootstyle=PRIMARY
        )
        self.dose_label.pack(anchor=W, pady=5)

        self.max_dose_label = ttk.Label(
            self.content_frame,
            text="",
            font=("Helvetica", 13)
        )
        self.max_dose_label.pack(anchor=W, pady=5)

        self.frequency_label = ttk.Label(
            self.content_frame,
            text="",
            font=("Helvetica", 13)
        )
        self.frequency_label.pack(anchor=W, pady=5)

        # Warnings section
        self.warnings_frame = ttk.Frame(self.content_frame)
        self.warnings_frame.pack(fill=X, pady=(15, 0))

    def set_result(self, result):
        """Update card with dose calculation result"""
        self.medicine_label.config(text=f"💊 {result.medicine_name}")
        self.dose_label.config(text=f"Dawka jednorazowa: {result.dose} {result.unit}")
        self.max_dose_label.config(text=f"Maksymalna dawka dobowa: {result.max_daily_dose} {result.unit}")
        self.frequency_label.config(text=f"Częstotliwość: {result.frequency}")

        # Clear old warnings
        for widget in self.warnings_frame.winfo_children():
            widget.destroy()

        # Add warnings
        if result.warnings:
            warning_header = ttk.Label(
                self.warnings_frame,
                text="⚠️ OSTRZEŻENIA:",
                font=("Helvetica", 12, "bold"),
                bootstyle=WARNING
            )
            warning_header.pack(anchor=W, pady=(0, 10))

            for warning in result.warnings:
                warning_label = ttk.Label(
                    self.warnings_frame,
                    text=f"• {warning}",
                    font=("Helvetica", 11),
                    bootstyle=WARNING,
                    wraplength=500
                )
                warning_label.pack(anchor=W, pady=2)

    def clear(self):
        """Clear card content"""
        self.medicine_label.config(text="")
        self.dose_label.config(text="")
        self.max_dose_label.config(text="")
        self.frequency_label.config(text="")

        for widget in self.warnings_frame.winfo_children():
            widget.destroy()


class MedicineInfoCard(ttk.Frame):
    """Card widget for displaying medicine information"""

    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.configure(bootstyle=LIGHT, relief=SOLID, borderwidth=1)

        # Header
        header_frame = ttk.Frame(self, bootstyle=INFO)
        header_frame.pack(fill=X, padx=2, pady=2)

        self.title_label = ttk.Label(
            header_frame,
            text="",
            font=("Helvetica", 16, "bold"),
            bootstyle=f"{INFO}-inverse"
        )
        self.title_label.pack(pady=10, padx=15)

        # Scrollable content
        content_container = ttk.Frame(self)
        content_container.pack(fill=BOTH, expand=YES, padx=2, pady=2)

        scrollbar = ttk.Scrollbar(content_container)
        scrollbar.pack(side=RIGHT, fill=Y)

        self.canvas = ttk.Canvas(content_container, yscrollcommand=scrollbar.set)
        self.canvas.pack(side=LEFT, fill=BOTH, expand=YES)
        scrollbar.config(command=self.canvas.yview)

        self.content_frame = ttk.Frame(self.canvas)
        self.canvas_window = self.canvas.create_window((0, 0), window=self.content_frame, anchor=NW)

        self.content_frame.bind('<Configure>', self._on_frame_configure)
        self.canvas.bind('<Configure>', self._on_canvas_configure)

    def _on_frame_configure(self, event=None):
        """Update scrollregion when content changes"""
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def _on_canvas_configure(self, event):
        """Update content width when canvas resizes"""
        self.canvas.itemconfig(self.canvas_window, width=event.width)

    def set_medicine(self, medicine):
        """Update card with medicine information"""
        # Clear old content
        for widget in self.content_frame.winfo_children():
            widget.destroy()

        # Header
        self.title_label.config(text=f"{medicine.icon} {medicine.name}")

        # Content sections
        padding = {'padx': 20, 'pady': 10}

        # Active substance
        ttk.Label(
            self.content_frame,
            text="Substancja czynna:",
            font=("Helvetica", 11, "bold")
        ).pack(anchor=W, **padding)
        ttk.Label(
            self.content_frame,
            text=medicine.active_substance,
            font=("Helvetica", 11)
        ).pack(anchor=W, padx=(20, 20), pady=(0, 10))

        # Category
        ttk.Label(
            self.content_frame,
            text="Kategoria:",
            font=("Helvetica", 11, "bold")
        ).pack(anchor=W, **padding)
        ttk.Label(
            self.content_frame,
            text=medicine.category,
            font=("Helvetica", 11),
            bootstyle=INFO
        ).pack(anchor=W, padx=(20, 20), pady=(0, 10))

        # Description
        ttk.Label(
            self.content_frame,
            text="Opis:",
            font=("Helvetica", 11, "bold")
        ).pack(anchor=W, **padding)
        desc_label = ttk.Label(
            self.content_frame,
            text=medicine.description,
            font=("Helvetica", 11),
            wraplength=500,
            justify=LEFT
        )
        desc_label.pack(anchor=W, padx=(20, 20), pady=(0, 10), fill=X)

        # Contraindications
        if medicine.contraindications:
            ttk.Label(
                self.content_frame,
                text="Przeciwwskazania:",
                font=("Helvetica", 11, "bold"),
                bootstyle=DANGER
            ).pack(anchor=W, **padding)
            contra_label = ttk.Label(
                self.content_frame,
                text=medicine.contraindications,
                font=("Helvetica", 11),
                wraplength=500,
                justify=LEFT,
                bootstyle=DANGER
            )
            contra_label.pack(anchor=W, padx=(20, 20), pady=(0, 10), fill=X)

        # Side effects
        if medicine.side_effects:
            ttk.Label(
                self.content_frame,
                text="Działania niepożądane:",
                font=("Helvetica", 11, "bold"),
                bootstyle=WARNING
            ).pack(anchor=W, **padding)
            side_label = ttk.Label(
                self.content_frame,
                text=medicine.side_effects,
                font=("Helvetica", 11),
                wraplength=500,
                justify=LEFT,
                bootstyle=WARNING
            )
            side_label.pack(anchor=W, padx=(20, 20), pady=(0, 10), fill=X)

        # Dosing info
        ttk.Label(
            self.content_frame,
            text="Informacje o dawkowaniu:",
            font=("Helvetica", 11, "bold")
        ).pack(anchor=W, **padding)
        ttk.Label(
            self.content_frame,
            text=f"Częstotliwość: {medicine.frequency}",
            font=("Helvetica", 11)
        ).pack(anchor=W, padx=(20, 20), pady=(0, 5))
        ttk.Label(
            self.content_frame,
            text=f"Forma: {medicine.form}",
            font=("Helvetica", 11)
        ).pack(anchor=W, padx=(20, 20), pady=(0, 20))


class ProfileCard(ttk.Frame):
    """Card widget for displaying child profile"""

    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.configure(bootstyle=LIGHT, relief=SOLID, borderwidth=1)
        self.pack_configure(padx=10, pady=10, fill=X)

        # Header
        header_frame = ttk.Frame(self, bootstyle=PRIMARY)
        header_frame.pack(fill=X, padx=2, pady=2)

        ttk.Label(
            header_frame,
            text="Aktywny profil",
            font=("Helvetica", 14, "bold"),
            bootstyle=f"{PRIMARY}-inverse"
        ).pack(pady=8, padx=15)

        # Content
        self.content_frame = ttk.Frame(self)
        self.content_frame.pack(fill=X, padx=20, pady=15)

        self.info_label = ttk.Label(
            self.content_frame,
            text="",
            font=("Helvetica", 12),
            justify=LEFT
        )
        self.info_label.pack(anchor=W)

    def set_child(self, child, age):
        """Update card with child information"""
        if not child:
            self.info_label.config(text="Brak aktywnego profilu dziecka")
            return

        info_text = f"""👶 Imię: {child.name}
🎂 Wiek: {age} lat
⚖️ Waga: {child.weight} kg"""

        if child.height:
            info_text += f"\n📏 Wzrost: {child.height} cm"

        gender_map = {'male': '👦 Płeć: Chłopiec', 'female': '👧 Płeć: Dziewczynka', 'other': ''}
        if child.gender in gender_map:
            info_text += f"\n{gender_map[child.gender]}"

        self.info_label.config(text=info_text)
