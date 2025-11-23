# -*- coding: utf-8 -*-
"""
MediDose - Dose Calculation Engine
"""
from dataclasses import dataclass
from datetime import date
from typing import List, Optional

from ..database.models import Medicine, Child


@dataclass
class DoseResult:
    """Result of dose calculation"""
    dose: float
    max_daily_dose: float
    frequency: str
    unit: str
    warnings: List[str]
    medicine_name: str


class DoseCalculator:
    """Calculates medication doses based on child profile and medicine parameters"""

    @staticmethod
    def calculate_age(birth_date: Optional[date]) -> int:
        """Calculate age in years from birth date"""
        if not birth_date:
            return 0

        today = date.today()
        age = today.year - birth_date.year

        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1

        return age

    @staticmethod
    def safe_eval(formula: str, variables: dict) -> float:
        """Safely evaluate mathematical formula with restricted scope"""
        safe_builtins = {
            'min': min,
            'max': max,
            'round': round,
            'abs': abs,
        }

        try:
            result = eval(formula, {"__builtins__": safe_builtins}, variables)
            return float(result)
        except Exception as e:
            raise ValueError(f"Blad w formule dawkowania: {formula} - {str(e)}")

    @classmethod
    def calculate_dose(cls, medicine: Medicine, child: Child) -> DoseResult:
        """Calculate dose for given medicine and child profile"""
        age = cls.calculate_age(child.birth_date)
        weight = child.weight

        warnings = []
        if weight <= 0:
            warnings.append("UWAGA: Waga musi byc wieksza od 0!")
            return DoseResult(
                dose=0,
                max_daily_dose=0,
                frequency=medicine.frequency,
                unit=medicine.unit,
                warnings=warnings,
                medicine_name=medicine.name
            )

        if age < 0:
            warnings.append("UWAGA: Nieprawidlowa data urodzenia!")

        formula_vars = {
            'age': age,
            'weight': weight,
            'gender': child.gender,
        }

        try:
            dose = cls.safe_eval(medicine.dose_formula, formula_vars)
            max_daily = cls.safe_eval(medicine.max_daily_dose_formula, formula_vars)

            dose = round(dose, 2)
            max_daily = round(max_daily, 2)

            warnings.extend(cls.check_warnings(dose, max_daily, age, weight, medicine))

            return DoseResult(
                dose=dose,
                max_daily_dose=max_daily,
                frequency=medicine.frequency,
                unit=medicine.unit,
                warnings=warnings,
                medicine_name=medicine.name
            )

        except ValueError as e:
            warnings.append(f"BLAD OBLICZEN: {str(e)}")
            return DoseResult(
                dose=0,
                max_daily_dose=0,
                frequency=medicine.frequency,
                unit=medicine.unit,
                warnings=warnings,
                medicine_name=medicine.name
            )

    @staticmethod
    def check_warnings(dose: float, max_daily: float, age: int, weight: float, medicine: Medicine) -> List[str]:
        """Check for warnings based on calculated dose"""
        warnings = []

        if dose > max_daily:
            warnings.append(
                f"UWAGA: Obliczona dawka ({dose} {medicine.unit}) "
                f"przekracza maksymalna dawke dobowa ({max_daily} {medicine.unit})!"
            )

        if age < 2:
            warnings.append(
                "Dla dzieci ponizej 2 lat zawsze skonsultuj dawke z lekarzem przed podaniem!"
            )

        if age < 6 and "NLPZ" in medicine.category:
            warnings.append(
                "Leki NLPZ u malych dzieci - podawaj ostroznie, najlepiej po konsultacji z lekarzem"
            )

        if weight < 5:
            warnings.append(
                "Bardzo niska waga - skonsultuj dawkowanie z lekarzem!"
            )

        if weight > 100:
            warnings.append(
                "Wysoka waga - zweryfikuj dawke, moze wymagac dostosowania"
            )

        if "Antybiotyk" in medicine.category:
            warnings.append(
                "Antybiotyk: Dokoncz pelna kuracje nawet przy ustapieniu objawow!"
            )

        if "Kortykosteroid" in medicine.category:
            warnings.append(
                "Kortykosteroid: NIE odstawiaj nagle! Wymagane stopniowe zmniejszanie dawki."
            )

        if dose < 1 and dose > 0:
            warnings.append(
                f"Bardzo niska dawka ({dose} {medicine.unit}) - sprawdz czy prawidlowa"
            )

        return warnings


# Singleton instance
calculator = DoseCalculator()
