# -*- coding: utf-8 -*-
"""
MediDose - Data Models (dataclasses for easy ORM-like usage)
"""
from dataclasses import dataclass
from datetime import datetime, date
from typing import Optional


@dataclass
class User:
    """Parent/Guardian profile"""
    id: Optional[int] = None
    name: str = ""
    created_at: Optional[datetime] = None


@dataclass
class Child:
    """Child profile"""
    id: Optional[int] = None
    user_id: int = 0
    name: str = ""
    birth_date: Optional[date] = None
    weight: float = 0.0  # kg
    height: Optional[float] = None  # cm
    gender: str = "other"  # 'male', 'female', 'other'
    is_active: bool = False  # Currently selected profile


@dataclass
class Medicine:
    """Medicine/Drug definition"""
    id: Optional[int] = None
    name: str = ""
    active_substance: str = ""
    category: str = ""  # "Przeciwb�lowy", "Antybiotyk", etc.
    icon: str = "=�"  # Emoji icon
    form: str = ""  # "syrop", "tabletki", "czopki", etc.

    # Dosing parameters
    dose_formula: str = ""  # Python expression: "weight * 15"
    max_daily_dose_formula: str = ""  # Python expression: "weight * 60"
    frequency: str = ""  # "co 4-6h, max 4x/dob"
    unit: str = "mg"

    # Wiki information
    description: str = ""
    contraindications: str = ""
    side_effects: str = ""

    is_active: bool = True


@dataclass
class DoseHistory:
    """Dosing calculation history"""
    id: Optional[int] = None
    child_id: int = 0
    medicine_id: int = 0
    age_at_calc: int = 0  # Age in years at calculation
    weight_at_calc: float = 0.0  # Weight in kg at calculation
    calculated_dose: float = 0.0
    max_daily_dose: float = 0.0
    unit: str = "mg"
    notes: str = ""
    timestamp: Optional[datetime] = None

    # Populated by joins
    child_name: str = ""
    medicine_name: str = ""


@dataclass
class Setting:
    """Application setting key-value pair"""
    key: str = ""
    value: str = ""
