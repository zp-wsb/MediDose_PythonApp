# -*- coding: utf-8 -*-
"""
MediDose - Wiki Frame (Medicine Database)
"""
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

from ...database.db_manager import db
from ..widgets.cards import MedicineInfoCard


class WikiFrame(ttk.Frame):
    """Wiki tab with full medicine database"""

    def __init__(self, parent, app):
        super().__init__(parent, padding=20)
        self.app = app

        # Create layout
        self.create_widgets()
        self.load_medicines()

    def create_widgets(self):
        """Create wiki interface"""
        # Header
        header_frame = ttk.Frame(self)
        header_frame.pack(fill=X, pady=(0, 20))

        ttk.Label(
            header_frame,
            text="📚 Baza leków pediatrycznych",
            font=("Helvetica", 18, "bold"),
            bootstyle=PRIMARY
        ).pack(side=LEFT)

        # Search bar
        search_frame = ttk.Frame(self)
        search_frame.pack(fill=X, pady=(0, 20))

        ttk.Label(
            search_frame,
            text="Szukaj:",
            font=("Helvetica", 12)
        ).pack(side=LEFT, padx=(0, 10))

        self.search_var = ttk.StringVar()
        self.search_var.trace('w', self.on_search_changed)
        search_entry = ttk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=("Helvetica", 12),
            width=40
        )
        search_entry.pack(side=LEFT, padx=(0, 20))

        # Category filter
        ttk.Label(
            search_frame,
            text="Kategoria:",
            font=("Helvetica", 12)
        ).pack(side=LEFT, padx=(0, 10))

        self.category_var = ttk.StringVar(value="Wszystkie")
        self.category_combo = ttk.Combobox(
            search_frame,
            textvariable=self.category_var,
            state='readonly',
            width=25
        )
        self.category_combo.pack(side=LEFT)
        self.category_combo.bind('<<ComboboxSelected>>', self.on_filter_changed)

        # Two column layout
        content_frame = ttk.Frame(self)
        content_frame.pack(fill=BOTH, expand=YES)

        # LEFT - Medicine list
        left_frame = ttk.Frame(content_frame)
        left_frame.pack(side=LEFT, fill=BOTH, expand=YES, padx=(0, 10))

        list_label = ttk.Label(
            left_frame,
            text="Lista leków",
            font=("Helvetica", 14, "bold")
        )
        list_label.pack(anchor=W, pady=(0, 10))

        # Scrollable list
        list_container = ttk.Frame(left_frame)
        list_container.pack(fill=BOTH, expand=YES)

        scrollbar = ttk.Scrollbar(list_container)
        scrollbar.pack(side=RIGHT, fill=Y)

        self.medicine_listbox = ttk.Treeview(
            list_container,
            columns=('name', 'category', 'substance'),
            show='tree headings',
            yscrollcommand=scrollbar.set,
            height=20
        )
        self.medicine_listbox.pack(side=LEFT, fill=BOTH, expand=YES)
        scrollbar.config(command=self.medicine_listbox.yview)

        # Configure columns
        self.medicine_listbox.heading('#0', text='')
        self.medicine_listbox.heading('name', text='Nazwa')
        self.medicine_listbox.heading('category', text='Kategoria')
        self.medicine_listbox.heading('substance', text='Substancja')

        self.medicine_listbox.column('#0', width=40, stretch=NO)
        self.medicine_listbox.column('name', width=200)
        self.medicine_listbox.column('category', width=180)
        self.medicine_listbox.column('substance', width=150)

        self.medicine_listbox.bind('<<TreeviewSelect>>', self.on_medicine_selected)

        # RIGHT - Medicine details
        right_frame = ttk.Frame(content_frame)
        right_frame.pack(side=RIGHT, fill=BOTH, expand=YES, padx=(10, 0))

        detail_label = ttk.Label(
            right_frame,
            text="Szczegóły leku",
            font=("Helvetica", 14, "bold")
        )
        detail_label.pack(anchor=W, pady=(0, 10))

        # Medicine info card
        self.info_card = MedicineInfoCard(right_frame)
        self.info_card.pack(fill=BOTH, expand=YES)

        # Storage
        self.all_medicines = []
        self.filtered_medicines = []

    def load_medicines(self):
        """Load all medicines from database"""
        self.all_medicines = db.get_all_medicines(active_only=True)

        # Extract categories
        categories = set()
        for med in self.all_medicines:
            categories.add(med.category)

        category_list = ["Wszystkie"] + sorted(list(categories))
        self.category_combo['values'] = category_list

        # Initial display
        self.update_medicine_list()

    def update_medicine_list(self):
        """Update medicine list based on filters"""
        # Clear current list
        for item in self.medicine_listbox.get_children():
            self.medicine_listbox.delete(item)

        # Apply filters
        search_text = self.search_var.get().lower()
        category = self.category_var.get()

        self.filtered_medicines = []
        for med in self.all_medicines:
            # Category filter
            if category != "Wszystkie" and med.category != category:
                continue

            # Search filter
            if search_text and not (
                search_text in med.name.lower() or
                search_text in med.active_substance.lower() or
                search_text in med.category.lower()
            ):
                continue

            self.filtered_medicines.append(med)

        # Populate list
        for med in self.filtered_medicines:
            self.medicine_listbox.insert(
                '',
                'end',
                text=med.icon,
                values=(med.name, med.category, med.active_substance),
                tags=(str(med.id),)
            )

        # Update count
        count_text = f"Znaleziono: {len(self.filtered_medicines)} leków"
        # Could add a label for this if needed

    def on_search_changed(self, *args):
        """Handle search text change"""
        self.update_medicine_list()

    def on_filter_changed(self, event):
        """Handle category filter change"""
        self.update_medicine_list()

    def on_medicine_selected(self, event):
        """Handle medicine selection from list"""
        selection = self.medicine_listbox.selection()
        if not selection:
            return

        item = selection[0]
        values = self.medicine_listbox.item(item, 'values')
        if not values:
            return

        medicine_name = values[0]

        # Find medicine
        medicine = None
        for med in self.filtered_medicines:
            if med.name == medicine_name:
                medicine = med
                break

        if medicine:
            self.info_card.set_medicine(medicine)
