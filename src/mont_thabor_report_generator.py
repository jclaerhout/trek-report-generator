#!/usr/bin/env python3
"""
Mont Thabor 2025 - Générateur de rapport complet PDF
Combine analyses statistiques et cartographiques
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from mont_thabor_analyzer import MontThaborAnalyzer
from gpx_map_generator import GPXMapGenerator
import pandas as pd
from datetime import datetime
import numpy as np
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.lib.colors import black, white, blue, green, red, orange, purple
from reportlab.lib import colors
from reportlab.graphics.shapes import Drawing
from reportlab.graphics.charts.linecharts import HorizontalLineChart
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
import tempfile
import os

class MontThaborPDFGenerator:
    def __init__(self):
        self.analyzer = MontThaborAnalyzer()
        self.map_generator = GPXMapGenerator()
        self.crew_names = [
            'Basile Boland', 'Julien Claerhout', 'Martin Dumortier',
            'Louis Joseph', 'Emile Windal'
        ]
        
    def create_comprehensive_poster(self, save_path='output/mont_thabor_poster.png'):
        """Crée un poster complet sans émojis problématiques"""
        print("Création du poster Mont Thabor 2025...")
        
        fig = plt.figure(figsize=(16, 20))
        fig.patch.set_facecolor('#f8f9fa')
        
        # Titre principal
        title_ax = fig.add_subplot(8, 1, 1)
        title_ax.text(0.5, 0.6, 'MONT THABOR 2025', 
                      fontsize=36, fontweight='bold', ha='center', va='center',
                      color='#2c3e50')
        title_ax.text(0.5, 0.3, 'Rapport complet du trek', 
                      fontsize=18, ha='center', va='center', style='italic',
                      color='#34495e')
        title_ax.axis('off')
        
        # Équipage
        crew_ax = fig.add_subplot(8, 1, 2)
        crew_text = "ÉQUIPAGE\n" + " • ".join(self.crew_names)
        crew_ax.text(0.5, 0.5, crew_text, 
                     fontsize=14, ha='center', va='center',
                     bbox=dict(boxstyle="round,pad=0.5", facecolor='#ecf0f1', alpha=0.8),
                     color='#2c3e50')
        crew_ax.axis('off')
        
        # Stats principales
        stats_ax = fig.add_subplot(8, 2, (5, 6))
        stats_ax.axis('off')
        
        bbox = dict(boxstyle="round,pad=0.3", facecolor='#3498db', alpha=0.15)
        
        stats_text = f"""STATISTIQUES PRINCIPALES
────────────────────────────
Distance totale: {self.analyzer.summary_stats['total_distance']:.1f} km
Durée totale: {self.analyzer._format_time(self.analyzer.summary_stats['total_time'])}
Dénivelé positif: {self.analyzer.summary_stats['total_ascent']:,} m
Dénivelé négatif: {self.analyzer.summary_stats['total_descent']:,} m
Calories brûlées: {self.analyzer.summary_stats['total_calories']:,}
FC moyenne: {self.analyzer.summary_stats['avg_hr']:.0f} bpm
Allure moyenne: {self.analyzer._format_pace(self.analyzer.summary_stats['avg_pace'])}/km
Température moy.: {self.analyzer.summary_stats['avg_temp']:.1f}°C"""
        
        stats_ax.text(0.05, 0.95, stats_text, fontsize=12, va='top', ha='left',
                      bbox=bbox, family='monospace')
        
        # Records
        records_ax = fig.add_subplot(8, 2, (7, 8))
        records_ax.axis('off')
        
        best_day_distance = max(self.analyzer.data.items(), key=lambda x: x[1]['distance'])
        best_day_ascent = max(self.analyzer.data.items(), key=lambda x: x[1]['ascension'])
        best_day_pace = min(self.analyzer.data.items(), key=lambda x: x[1]['allure_moy'])
        
        records_bbox = dict(boxstyle="round,pad=0.3", facecolor='#e74c3c', alpha=0.15)
        
        records_text = f"""RECORDS
─────────────────
Plus longue étape:
   {best_day_distance[1]['distance']:.1f} km
   ({best_day_distance[0].replace('Day', 'Jour ')})

Plus gros D+:
   {best_day_ascent[1]['ascension']:,} m
   ({best_day_ascent[0].replace('Day', 'Jour ')})

Meilleure allure:
   {self.analyzer._format_pace(best_day_pace[1]['allure_moy'])}/km
   ({best_day_pace[0].replace('Day', 'Jour ')})"""
        
        records_ax.text(0.05, 0.95, records_text, fontsize=11, va='top', ha='left',
                        bbox=records_bbox, family='monospace')
        
        # Tableau détaillé
        table_ax = fig.add_subplot(8, 1, (5, 6))
        table_ax.axis('off')
        
        table_data = []
        for day, data in sorted(self.analyzer.data.items()):
            table_data.append([
                day.replace('Day', 'Jour '),
                f"{data['distance']:.1f} km",
                self.analyzer._format_time(data['duree']),
                f"{data['ascension']} m",
                f"{data['descente']} m",
                f"{data['fc_moyenne']} bpm",
                self.analyzer._format_pace(data['allure_moy']),
                f"{data['calories']:,}",
                f"{data['temperature']:.1f}°C"
            ])
        
        # Ligne totale
        table_data.append([
            'TOTAL',
            f"{self.analyzer.summary_stats['total_distance']:.1f} km",
            self.analyzer._format_time(self.analyzer.summary_stats['total_time']),
            f"{self.analyzer.summary_stats['total_ascent']:,} m",
            f"{self.analyzer.summary_stats['total_descent']:,} m",
            f"{self.analyzer.summary_stats['avg_hr']:.0f} bpm",
            self.analyzer._format_pace(self.analyzer.summary_stats['avg_pace']),
            f"{self.analyzer.summary_stats['total_calories']:,}",
            f"{self.analyzer.summary_stats['avg_temp']:.1f}°C"
        ])
        
        table = table_ax.table(
            cellText=table_data,
            colLabels=['Jour', 'Distance', 'Durée', 'D+', 'D-', 'FC moy', 'Allure', 'Calories', 'Temp'],
            cellLoc='center',
            loc='center',
            bbox=[0, 0.4, 1, 0.6]
        )
        
        table.auto_set_font_size(False)
        table.set_fontsize(9)
        table.scale(1, 1.5)
        
        # Style du tableau
        for i in range(len(table_data[0])):
            table[(len(table_data), i)].set_facecolor('#f39c12')
            table[(len(table_data), i)].set_text_props(weight='bold')
            table[(0, i)].set_facecolor('#34495e')
            table[(0, i)].set_text_props(weight='bold', color='white')
        
        # Graphiques
        graph_ax1 = fig.add_subplot(8, 2, (13, 14))
        graph_ax2 = fig.add_subplot(8, 2, (15, 16))
        
        # Distance par jour
        days = [d.replace('Day', 'J') for d in sorted(self.analyzer.data.keys())]
        distances = [self.analyzer.data[day.replace('J', 'Day')]['distance'] for day in days]
        
        bars1 = graph_ax1.bar(days, distances, color='#3498db', alpha=0.8, edgecolor='white')
        graph_ax1.set_title('Distance par jour', fontweight='bold')
        graph_ax1.set_ylabel('km')
        
        for bar, dist in zip(bars1, distances):
            height = bar.get_height()
            graph_ax1.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                           f'{dist:.1f}', ha='center', va='bottom', fontweight='bold')
        
        # Dénivelé par jour
        ascents = [self.analyzer.data[day.replace('J', 'Day')]['ascension'] for day in days]
        descents = [self.analyzer.data[day.replace('J', 'Day')]['descente'] for day in days]
        
        width = 0.35
        x = np.arange(len(days))
        bars2 = graph_ax2.bar(x - width/2, ascents, width, label='D+', 
                              color='#27ae60', alpha=0.8, edgecolor='white')
        bars3 = graph_ax2.bar(x + width/2, descents, width, label='D-', 
                              color='#e74c3c', alpha=0.8, edgecolor='white')
        
        graph_ax2.set_title('Dénivelé par jour', fontweight='bold')
        graph_ax2.set_ylabel('mètres')
        graph_ax2.set_xticks(x)
        graph_ax2.set_xticklabels(days)
        graph_ax2.legend()
        
        # Footer
        footer_ax = fig.add_subplot(20, 1, 20)
        footer_ax.text(0.5, 0.5, f'Généré le {datetime.now().strftime("%d/%m/%Y")}', 
                       fontsize=10, ha='center', va='center', style='italic', color='#7f8c8d')
        footer_ax.axis('off')
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='#f8f9fa')
        print(f"Poster sauvegardé: {save_path}")
        
        return fig
    
    def generate_pdf_report(self, filename='output/Mont_Thabor_2025_Rapport.pdf'):
        """Génère le rapport PDF complet"""
        print("Génération du rapport PDF complet...")
        
        # Créer le document PDF
        doc = SimpleDocTemplate(filename, pagesize=A4, topMargin=1*cm, bottomMargin=1*cm)
        story = []
        styles = getSampleStyleSheet()
        
        # Style personnalisé pour le titre
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=28,
            spaceAfter=30,
            alignment=TA_CENTER,
            textColor=colors.HexColor('#2c3e50')
        )
        
        # Style pour l'équipage
        crew_style = ParagraphStyle(
            'CrewStyle',
            parent=styles['Normal'],
            fontSize=12,
            spaceAfter=20,
            alignment=TA_CENTER,
            textColor=colors.HexColor('#34495e')
        )
        
        # Page de titre
        story.append(Spacer(1, 2*cm))
        story.append(Paragraph("MONT THABOR 2025", title_style))
        story.append(Spacer(1, 1*cm))
        
        # Équipage
        crew_text = "<b>ÉQUIPAGE</b><br/>" + "<br/>".join([f"• {name}" for name in self.crew_names])
        story.append(Paragraph(crew_text, crew_style))
        story.append(Spacer(1, 2*cm))
        
        # Résumé statistiques
        stats_style = styles['Normal']
        stats_data = [
            ['Métrique', 'Valeur'],
            ['Distance totale', f"{self.analyzer.summary_stats['total_distance']:.1f} km"],
            ['Durée totale', self.analyzer._format_time(self.analyzer.summary_stats['total_time'])],
            ['Dénivelé positif', f"{self.analyzer.summary_stats['total_ascent']:,} m"],
            ['Dénivelé négatif', f"{self.analyzer.summary_stats['total_descent']:,} m"],
            ['Calories totales', f"{self.analyzer.summary_stats['total_calories']:,}"],
            ['FC moyenne', f"{self.analyzer.summary_stats['avg_hr']:.0f} bpm"],
            ['Allure moyenne', f"{self.analyzer._format_pace(self.analyzer.summary_stats['avg_pace'])}/km"],
            ['Température moyenne', f"{self.analyzer.summary_stats['avg_temp']:.1f}°C"]
        ]
        
        stats_table = Table(stats_data, colWidths=[6*cm, 4*cm])
        stats_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495e')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(Paragraph("<b>RÉSUMÉ GÉNÉRAL</b>", styles['Heading2']))
        story.append(stats_table)
        story.append(PageBreak())
        
        # Tableau détaillé par jour
        story.append(Paragraph("<b>DÉTAIL PAR JOUR</b>", styles['Heading2']))
        
        table_data = [['Jour', 'Distance (km)', 'Durée', 'D+ (m)', 'D- (m)', 'FC moy', 'Allure', 'Calories']]
        
        for day, data in sorted(self.analyzer.data.items()):
            table_data.append([
                day.replace('Day', 'Jour '),
                f"{data['distance']:.1f}",
                self.analyzer._format_time(data['duree']),
                f"{data['ascension']}",
                f"{data['descente']}",
                f"{data['fc_moyenne']}",
                self.analyzer._format_pace(data['allure_moy']),
                f"{data['calories']:,}"
            ])
        
        # Ligne totale
        table_data.append([
            'TOTAL',
            f"{self.analyzer.summary_stats['total_distance']:.1f}",
            self.analyzer._format_time(self.analyzer.summary_stats['total_time']),
            f"{self.analyzer.summary_stats['total_ascent']:,}",
            f"{self.analyzer.summary_stats['total_descent']:,}",
            f"{self.analyzer.summary_stats['avg_hr']:.0f}",
            self.analyzer._format_pace(self.analyzer.summary_stats['avg_pace']),
            f"{self.analyzer.summary_stats['total_calories']:,}"
        ])
        
        detail_table = Table(table_data, colWidths=[1.5*cm, 2*cm, 2*cm, 1.5*cm, 1.5*cm, 1.5*cm, 1.5*cm, 2*cm])
        detail_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495e')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 9),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
            ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#f39c12')),
            ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(detail_table)
        story.append(PageBreak())
        
        # Records
        story.append(Paragraph("<b>RECORDS DU TREK</b>", styles['Heading2']))
        
        best_day_distance = max(self.analyzer.data.items(), key=lambda x: x[1]['distance'])
        best_day_ascent = max(self.analyzer.data.items(), key=lambda x: x[1]['ascension'])
        best_day_pace = min(self.analyzer.data.items(), key=lambda x: x[1]['allure_moy'])
        
        records_text = f"""
        <b>Plus longue distance:</b> {best_day_distance[1]['distance']:.1f} km ({best_day_distance[0].replace('Day', 'Jour ')})<br/>
        <b>Plus gros dénivelé positif:</b> {best_day_ascent[1]['ascension']:,} m ({best_day_ascent[0].replace('Day', 'Jour ')})<br/>
        <b>Meilleure allure:</b> {self.analyzer._format_pace(best_day_pace[1]['allure_moy'])}/km ({best_day_pace[0].replace('Day', 'Jour ')})
        """
        
        story.append(Paragraph(records_text, styles['Normal']))
        story.append(Spacer(1, 1*cm))
        
        # Ajouter les images si elles existent
        if os.path.exists('output/mont_thabor_analysis.png'):
            story.append(Paragraph("<b>GRAPHIQUES D'ANALYSE</b>", styles['Heading2']))
            img = Image('output/mont_thabor_analysis.png', width=18*cm, height=12*cm)
            story.append(img)
            story.append(PageBreak())
        
        if os.path.exists('output/elevation_profile.png'):
            story.append(Paragraph("<b>PROFIL D'ALTITUDE</b>", styles['Heading2']))
            img = Image('output/elevation_profile.png', width=18*cm, height=8*cm)
            story.append(img)
            story.append(PageBreak())
        
        if os.path.exists('output/trek_map_static.png'):
            story.append(Paragraph("<b>TRACÉ COMPLET</b>", styles['Heading2']))
            img = Image('output/trek_map_static.png', width=15*cm, height=12*cm)
            story.append(img)
        
        # Construire le PDF
        doc.build(story)
        print(f"Rapport PDF généré: {filename}")
        
        return filename
    
    def generate_complete_report(self):
        """Lance la génération complète du rapport"""
        print("Mont Thabor 2025 - Génération du rapport complet")
        print("=" * 60)
        
        # Phase 1: Analyse statistique
        print("\nPhase 1: Analyse statistique")
        self.analyzer.run_analysis()
        
        # Phase 2: Génération cartographique
        print("\nPhase 2: Génération cartographique")
        self.map_generator.generate_map_report()
        
        # Phase 3: Création du poster
        print("\nPhase 3: Création du poster")
        self.create_comprehensive_poster()
        
        # Phase 4: Génération PDF
        print("\nPhase 4: Génération du PDF")
        pdf_file = self.generate_pdf_report()
        
        print(f"\n✅ RAPPORT MONT THABOR 2025 GÉNÉRÉ!")
        print("📁 Fichiers générés:")
        print("   - Mont_Thabor_2025_Rapport.pdf (rapport complet)")
        print("   - mont_thabor_analysis.png (graphiques détaillés)")
        print("   - mont_thabor_poster.png (poster récapitulatif)")
        print("   - mont_thabor_map.html (carte interactive)")
        print("   - elevation_profile.png (profil d'altitude)")
        print("   - trek_map_static.png (carte statique)")
        
        return pdf_file

if __name__ == "__main__":
    generator = MontThaborPDFGenerator()
    pdf_file = generator.generate_complete_report()