# -*- coding: utf-8 -*-
"""
MediDose - PDF Service (Report Generation)
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
# --- Workaround dla błędu 'usedforsecurity' / openssl_md5 --------------------
import hashlib
from reportlab.pdfbase import pdfdoc

def _md5_compat(*args, **kwargs):
    """
    Wrapper na hashlib.md5, który ignoruje keyword 'usedforsecurity'.
    Dzięki temu ReportLab działa również na starszych/Pythonach bez tego
    argumentu.
    """
    kwargs.pop("usedforsecurity", None)
    return hashlib.md5(*args, **kwargs)

# Jeżeli aktualna implementacja md5 NIE obsługuje usedforsecurity,
# to podmieniam md5 używane przez ReportLab na nasz wrapper.
try:
    hashlib.md5(b"test", usedforsecurity=False)
except TypeError:
    pdfdoc.md5 = _md5_compat
# --- koniec workaroundu ------------------------------------------------------

from datetime import datetime
from typing import List, Optional

from ..config import APP_NAME, APP_VERSION, MEDICAL_DISCLAIMER, ASSETS_DIR


class PDFService:
    """Service for generating PDF reports"""

    def __init__(self):
        """Initialize PDF service with fonts (with Polish characters support)"""
        # Szukam fontów w katalogu assets/fonts
        try:
            fonts_dir = ASSETS_DIR / "fonts"
            regular_path = fonts_dir / "DejaVuSans.ttf"
            bold_path = fonts_dir / "DejaVuSans-Bold.ttf"

            if regular_path.exists() and bold_path.exists():
                pdfmetrics.registerFont(TTFont("DejaVuSans", str(regular_path)))
                pdfmetrics.registerFont(TTFont("DejaVuSans-Bold", str(bold_path)))
                self.font_name = "DejaVuSans"
                self.font_bold = "DejaVuSans-Bold"
            else:
                # Jeśli fontów nie ma – łagodny fallback
                self.font_name = "Helvetica"
                self.font_bold = "Helvetica-Bold"
        except Exception:
            # Gdyby coś mimo wszystko poszło nie tak, też wracam do Helvetica
            self.font_name = "Helvetica"
            self.font_bold = "Helvetica-Bold"


    def generate_dose_history_report(
        self,
        child_data: dict,
        history_records: List[dict],
        filepath: str
    ) -> dict:
        """
        Generate PDF report of dose history

        Args:
            child_data: Dict with child info (name, age, weight, etc.)
            history_records: List of dose history dicts
            filepath: Output PDF path

        Returns:
            Dict with 'success' and optional 'error'
        """
        try:
            # Create PDF
            doc = SimpleDocTemplate(
                filepath,
                pagesize=A4,
                rightMargin=2*cm,
                leftMargin=2*cm,
                topMargin=2*cm,
                bottomMargin=2*cm
            )

            # Container for content
            story = []

            # Styles
            styles = getSampleStyleSheet()
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontName=self.font_bold,
                fontSize=18,
                textColor=colors.HexColor('#0d6efd'),
                spaceAfter=12
            )
            heading_style = ParagraphStyle(
                'CustomHeading',
                parent=styles['Heading2'],
                fontName=self.font_bold,
                fontSize=14,
                spaceAfter=10
            )
            normal_style = ParagraphStyle(
                'CustomNormal',
                parent=styles['Normal'],
                fontName=self.font_name,
                fontSize=10
            )

            # Title
            story.append(Paragraph(f"{APP_NAME} - Raport historii dawkowania", title_style))
            story.append(Spacer(1, 0.5*cm))

            # Generated date
            date_str = datetime.now().strftime("%d.%m.%Y %H:%M")
            story.append(Paragraph(f"Data wygenerowania: {date_str}", normal_style))
            story.append(Spacer(1, 0.3*cm))

            # Child info box
            story.append(Paragraph("Dane pacjenta:", heading_style))

            child_info_data = [
                ['Imie:', child_data.get('name', 'N/A')],
                ['Wiek:', f"{child_data.get('age', 'N/A')} lat"],
                ['Waga:', f"{child_data.get('weight', 'N/A')} kg"],
            ]
            if child_data.get('height'):
                child_info_data.append(['Wzrost:', f"{child_data['height']} cm"])

            child_table = Table(child_info_data, colWidths=[4*cm, 10*cm])
            child_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e7f1ff')),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (0, -1), self.font_bold),
                ('FONTNAME', (1, 0), (1, -1), self.font_name),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('LEFTPADDING', (0, 0), (-1, -1), 8),
                ('RIGHTPADDING', (0, 0), (-1, -1), 8),
                ('TOPPADDING', (0, 0), (-1, -1), 6),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ]))
            story.append(child_table)
            story.append(Spacer(1, 0.8*cm))

            # History table
            story.append(Paragraph("Historia dawkowania:", heading_style))

            if not history_records:
                story.append(Paragraph("Brak zapisanych dawek.", normal_style))
            else:
                # Table header
                table_data = [
                    ['Data i godzina', 'Lek', 'Dawka', 'Uwagi']
                ]

                # Table rows
                for record in history_records:
                    timestamp = record.get('timestamp', '')
                    if isinstance(timestamp, datetime):
                        timestamp = timestamp.strftime("%d.%m.%Y %H:%M")

                    medicine = record.get('medicine_name', 'N/A')
                    dose = f"{record.get('dose', 'N/A')} {record.get('unit', '')}"
                    notes = record.get('notes', '') or '-'

                    table_data.append([timestamp, medicine, dose, notes])

                # Create table
                history_table = Table(
                    table_data,
                    colWidths=[4*cm, 5*cm, 3*cm, 5*cm]
                )
                history_table.setStyle(TableStyle([
                    # Header
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0d6efd')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
                    ('FONTNAME', (0, 0), (-1, 0), self.font_bold),
                    ('FONTSIZE', (0, 0), (-1, 0), 11),
                    # Body
                    ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                    ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
                    ('FONTNAME', (0, 1), (-1, -1), self.font_name),
                    ('FONTSIZE', (0, 1), (-1, -1), 9),
                    # Grid
                    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                    # Padding
                    ('LEFTPADDING', (0, 0), (-1, -1), 6),
                    ('RIGHTPADDING', (0, 0), (-1, -1), 6),
                    ('TOPPADDING', (0, 0), (-1, -1), 5),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
                    # Alternating rows
                    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
                ]))
                story.append(history_table)

            story.append(Spacer(1, 1*cm))

            # Disclaimer
            story.append(PageBreak())
            story.append(Paragraph("DISCLAIMER MEDYCZNY", heading_style))
            disclaimer_para = Paragraph(
                MEDICAL_DISCLAIMER.replace('\n', '<br/>'),
                normal_style
            )
            story.append(disclaimer_para)

            # Footer
            story.append(Spacer(1, 0.5*cm))
            footer_text = f"Wygenerowano przez {APP_NAME} v{APP_VERSION}"
            story.append(Paragraph(footer_text, normal_style))

            # Build PDF
            doc.build(story)

            return {
                'success': True,
                'filepath': filepath
            }

        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }


# Singleton instance
pdf_service = PDFService()
