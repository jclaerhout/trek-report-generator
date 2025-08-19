#!/usr/bin/env python3
"""
Générateur de rapport de trek complet
Combine analyses statistiques et cartographiques
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from trek_analyzer import TrekAnalyzer
from map_generator import TrekMapGenerator
import pandas as pd
from datetime import datetime
import numpy as np

def create_poster_summary(analyzer, map_generator):
    """Crée un poster récapitulatif stylé"""
    print("🎨 Création du poster récapitulatif...")
    
    fig = plt.figure(figsize=(16, 20))
    
    # Configuration générale
    fig.patch.set_facecolor('#f8f9fa')
    
    # Titre principal
    title_ax = fig.add_subplot(8, 1, 1)
    title_ax.text(0.5, 0.5, '🏔️ TREK STATS 🏔️', 
                  fontsize=32, fontweight='bold', ha='center', va='center',
                  color='#2c3e50')
    title_ax.text(0.5, 0.2, 'Rapport complet de votre aventure alpine', 
                  fontsize=16, ha='center', va='center', style='italic',
                  color='#34495e')
    title_ax.axis('off')
    
    # Stats principales (grande section)
    stats_ax = fig.add_subplot(8, 2, (3, 4))
    stats_ax.axis('off')
    
    # Boîte des stats principales
    bbox = dict(boxstyle="round,pad=0.3", facecolor='#3498db', alpha=0.1)
    
    stats_text = f"""
📊 STATISTIQUES PRINCIPALES
────────────────────────────
🚶 Distance totale: {analyzer.summary_stats['total_distance']:.1f} km
⏱️  Durée totale: {analyzer._format_time(analyzer.summary_stats['total_time'])}
⛰️  Dénivelé positif: {analyzer.summary_stats['total_ascent']:,} m
⬇️  Dénivelé négatif: {analyzer.summary_stats['total_descent']:,} m
🔥 Calories brûlées: {analyzer.summary_stats['total_calories']:,}
❤️  FC moyenne: {analyzer.summary_stats['avg_hr']:.0f} bpm
🏃 Allure moyenne: {analyzer._format_pace(analyzer.summary_stats['avg_pace'])}/km
🌡️  Température moy.: {analyzer.summary_stats['avg_temp']:.1f}°C
"""
    
    stats_ax.text(0.05, 0.95, stats_text, fontsize=14, va='top', ha='left',
                  bbox=bbox, family='monospace')
    
    # Records (côté droit)
    records_ax = fig.add_subplot(8, 2, (3, 4))
    records_ax.axis('off')
    
    # Trouver les records
    best_day_distance = max(analyzer.data.items(), key=lambda x: x[1]['distance'])
    best_day_ascent = max(analyzer.data.items(), key=lambda x: x[1]['ascension'])
    best_day_pace = min(analyzer.data.items(), key=lambda x: x[1]['allure_moy'])
    
    records_bbox = dict(boxstyle="round,pad=0.3", facecolor='#e74c3c', alpha=0.1)
    
    records_text = f"""
🏆 RECORDS
─────────────────
🥇 Plus longue étape:
   {best_day_distance[1]['distance']:.1f} km
   ({best_day_distance[0].replace('Day', 'Jour ')})

🥇 Plus gros D+:
   {best_day_ascent[1]['ascension']:,} m
   ({best_day_ascent[0].replace('Day', 'Jour ')})

🥇 Meilleure allure:
   {analyzer._format_pace(best_day_pace[1]['allure_moy'])}/km
   ({best_day_pace[0].replace('Day', 'Jour ')})
"""
    
    records_ax.text(0.55, 0.95, records_text, fontsize=12, va='top', ha='left',
                    bbox=records_bbox, family='monospace')
    
    # Tableau détaillé (sections 5-6)
    table_ax = fig.add_subplot(8, 1, (5, 6))
    table_ax.axis('off')
    
    # Créer un tableau stylé
    table_data = []
    for day, data in sorted(analyzer.data.items()):
        table_data.append([
            day.replace('Day', 'Jour '),
            f"{data['distance']:.1f} km",
            analyzer._format_time(data['duree']),
            f"{data['ascension']} m",
            f"{data['descente']} m",
            f"{data['fc_moyenne']} bpm",
            analyzer._format_pace(data['allure_moy']),
            f"{data['calories']:,}",
            f"{data['temperature']:.1f}°C"
        ])
    
    # Ligne totale
    table_data.append([
        'TOTAL',
        f"{analyzer.summary_stats['total_distance']:.1f} km",
        analyzer._format_time(analyzer.summary_stats['total_time']),
        f"{analyzer.summary_stats['total_ascent']:,} m",
        f"{analyzer.summary_stats['total_descent']:,} m",
        f"{analyzer.summary_stats['avg_hr']:.0f} bpm",
        analyzer._format_pace(analyzer.summary_stats['avg_pace']),
        f"{analyzer.summary_stats['total_calories']:,}",
        f"{analyzer.summary_stats['avg_temp']:.1f}°C"
    ])
    
    table = table_ax.table(cellText=table_data,
                          colLabels=['Jour', 'Distance', 'Durée', 'D+', 'D-', 'FC moy', 'Allure', 'Calories', 'Temp'],
                          cellLoc='center',
                          loc='center',
                          bbox=[0, 0, 1, 1])
    
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2)
    
    # Colorer la ligne TOTAL
    for i in range(len(table_data[0])):
        table[(len(table_data), i)].set_facecolor('#f39c12')
        table[(len(table_data), i)].set_text_props(weight='bold')
    
    # En-têtes en gras
    for i in range(len(table_data[0])):
        table[(0, i)].set_facecolor('#34495e')
        table[(0, i)].set_text_props(weight='bold', color='white')
    
    # Graphiques en bas (sections 7-8)
    graph_ax1 = fig.add_subplot(8, 2, (13, 14))
    graph_ax2 = fig.add_subplot(8, 2, (15, 16))
    
    # Distance par jour
    days = [d.replace('Day', 'J') for d in sorted(analyzer.data.keys())]
    distances = [analyzer.data[day.replace('J', 'Day')]['distance'] for day in days]
    
    bars1 = graph_ax1.bar(days, distances, color='#3498db', alpha=0.8)
    graph_ax1.set_title('Distance par jour', fontweight='bold')
    graph_ax1.set_ylabel('km')
    
    for bar, dist in zip(bars1, distances):
        height = bar.get_height()
        graph_ax1.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                       f'{dist:.1f}', ha='center', va='bottom', fontweight='bold')
    
    # Dénivelé par jour
    ascents = [analyzer.data[day.replace('J', 'Day')]['ascension'] for day in days]
    descents = [analyzer.data[day.replace('J', 'Day')]['descente'] for day in days]
    
    width = 0.35
    x = np.arange(len(days))
    bars2 = graph_ax2.bar(x - width/2, ascents, width, label='D+', color='#27ae60', alpha=0.8)
    bars3 = graph_ax2.bar(x + width/2, descents, width, label='D-', color='#e74c3c', alpha=0.8)
    
    graph_ax2.set_title('Dénivelé par jour', fontweight='bold')
    graph_ax2.set_ylabel('mètres')
    graph_ax2.set_xticks(x)
    graph_ax2.set_xticklabels(days)
    graph_ax2.legend()
    
    # Footer
    footer_ax = fig.add_subplot(20, 1, 20)
    footer_ax.text(0.5, 0.5, f'Généré le {datetime.now().strftime("%d/%m/%Y à %H:%M")} avec trek-report-generator', 
                   fontsize=10, ha='center', va='center', style='italic', color='#7f8c8d')
    footer_ax.axis('off')
    
    plt.tight_layout()
    plt.savefig('trek_poster.png', dpi=300, bbox_inches='tight', facecolor='#f8f9fa')
    print("✅ Poster sauvegardé: trek_poster.png")
    
    return fig

def main():
    """Fonction principale"""
    print("🏔️  TREKSTATS - Générateur de rapport complet")
    print("=" * 60)
    
    # Analyse statistique
    print("\n📊 PHASE 1: Analyse statistique")
    analyzer = TrekAnalyzer()
    summary_table = analyzer.run_analysis()
    
    # Génération de carte
    print("\n🗺️  PHASE 2: Génération cartographique")
    map_generator = TrekMapGenerator()
    map_generator.generate_map_report()
    
    # Poster récapitulatif
    print("\n🎨 PHASE 3: Création du poster")
    create_poster_summary(analyzer, map_generator)
    
    print("\n✅ RAPPORT COMPLET GÉNÉRÉ!")
    print("📁 Fichiers générés:")
    print("   - trek_analysis.png (graphiques détaillés)")
    print("   - trek_poster.png (poster récapitulatif)")
    print("   - trek_map.html (carte interactive)")
    print("   - elevation_profile.png (profil d'altitude)")
    
    return analyzer, map_generator

if __name__ == "__main__":
    analyzer, map_gen = main()