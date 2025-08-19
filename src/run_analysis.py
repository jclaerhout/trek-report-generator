#!/usr/bin/env python3
"""
Script simplifié pour analyser les données de trek
"""

from trek_analyzer import TrekAnalyzer
import matplotlib.pyplot as plt

def main():
    print("🏔️  TREKSTATS - Analyse simplifiée")
    print("=" * 50)
    
    # Analyse statistique
    analyzer = TrekAnalyzer()
    summary_table = analyzer.run_analysis()
    
    print("\n📊 Analyse terminée avec succès!")
    print("📁 Fichiers générés:")
    print("   - trek_analysis.png (graphiques détaillés)")
    
    return analyzer

if __name__ == "__main__":
    analyzer = main()