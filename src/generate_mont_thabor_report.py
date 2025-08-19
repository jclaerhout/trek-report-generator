#!/usr/bin/env python3
"""
Mont Thabor 2025 - Script principal pour générer le rapport complet
Usage: python generate_mont_thabor_report.py
"""

from mont_thabor_report_generator import MontThaborPDFGenerator

def main():
    """Lance la génération du rapport Mont Thabor 2025"""
    print("Génération du rapport Mont Thabor 2025...")
    
    generator = MontThaborPDFGenerator()
    pdf_file = generator.generate_complete_report()
    
    print(f"\n🏔️ Rapport Mont Thabor 2025 généré avec succès !")
    print(f"📄 Fichier principal: {pdf_file}")
    
    return pdf_file

if __name__ == "__main__":
    main()