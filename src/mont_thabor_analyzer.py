#!/usr/bin/env python3
"""
Mont Thabor 2025 - Analyseur de données de trek
Génère un rapport statistique complet
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import json
from datetime import datetime, timedelta
import re

class MontThaborAnalyzer:
    def __init__(self, csv_dir="data/csv-exports", gpx_dir="data/gpx-exports"):
        self.csv_dir = Path(csv_dir)
        self.gpx_dir = Path(gpx_dir)
        self.data = {}
        self.summary_stats = {}
        self.crew_names = [
            'Basile Boland',
            'Julien Claerhout', 
            'Martin Dumortier',
            'Louis Joseph',
            'Emile Windal'
        ]
        
    def load_csv_data(self):
        """Charge tous les fichiers CSV des activités"""
        print("Chargement des données CSV...")
        
        for csv_file in sorted(self.csv_dir.glob("Day*.csv")):
            day = csv_file.stem
            print(f"  - {day}")
            
            df = pd.read_csv(csv_file, skiprows=0)
            summary_row = df.iloc[-1]
            
            # Parser les données avec gestion des types
            self.data[day] = {
                'duree': self._parse_time(str(summary_row['Durée'])),
                'distance': float(str(summary_row['Distance']).replace(',', '.')),
                'allure_moy': self._parse_pace(str(summary_row['Allure moyenne'])),
                'fc_moyenne': int(summary_row['Fréquence cardiaque moyenne']),
                'fc_max': int(summary_row['Fréquence cardiaque maximale']),
                'ascension': int(str(summary_row['Ascension']).replace(',', '').replace(' ', '')),
                'descente': int(str(summary_row['Descente totale']).replace(',', '').replace(' ', '')),
                'calories': int(str(summary_row['Calories']).replace(',', '').replace(' ', '')),
                'temperature': float(summary_row['Température moyenne']),
                'cadence_moy': int(summary_row['Cadence moyenne']),
                'temps_deplacement': self._parse_time(str(summary_row['Temps de déplacement'])),
                'allure_deplacement': self._parse_pace(str(summary_row['Allure moyenne en déplacement']))
            }
    
    def _parse_time(self, time_str):
        """Parse une durée au format HH:MM:SS en secondes"""
        parts = time_str.split(':')
        if len(parts) == 3:
            h, m, s = map(int, parts)
            return h * 3600 + m * 60 + s
        elif len(parts) == 2:
            m, s = map(int, parts)
            return m * 60 + s
        return 0
    
    def _parse_pace(self, pace_str):
        """Parse une allure MM:SS en secondes par km"""
        if ':' in pace_str:
            m, s = map(int, pace_str.split(':'))
            return m * 60 + s
        return 0
    
    def _format_time(self, seconds):
        """Formate des secondes en HH:MM:SS"""
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    
    def _format_pace(self, seconds_per_km):
        """Formate une allure en MM:SS/km"""
        minutes = int(seconds_per_km // 60)
        seconds = int(seconds_per_km % 60)
        return f"{minutes:02d}:{seconds:02d}"
    
    def calculate_summary_stats(self):
        """Calcule les statistiques globales"""
        print("Calcul des statistiques globales...")
        
        total_distance = sum(day['distance'] for day in self.data.values())
        total_time = sum(day['duree'] for day in self.data.values())
        total_moving_time = sum(day['temps_deplacement'] for day in self.data.values())
        total_ascent = sum(day['ascension'] for day in self.data.values())
        total_descent = sum(day['descente'] for day in self.data.values())
        total_calories = sum(day['calories'] for day in self.data.values())
        
        avg_hr = np.mean([day['fc_moyenne'] for day in self.data.values()])
        max_hr = max(day['fc_max'] for day in self.data.values())
        avg_temp = np.mean([day['temperature'] for day in self.data.values()])
        
        self.summary_stats = {
            'total_distance': total_distance,
            'total_time': total_time,
            'total_moving_time': total_moving_time,
            'total_ascent': total_ascent,
            'total_descent': total_descent,
            'total_calories': total_calories,
            'avg_pace': total_time / total_distance if total_distance > 0 else 0,
            'avg_moving_pace': total_moving_time / total_distance if total_distance > 0 else 0,
            'avg_hr': avg_hr,
            'max_hr': max_hr,
            'avg_temp': avg_temp,
            'nb_days': len(self.data)
        }
    
    def create_summary_table(self):
        """Crée le tableau récapitulatif"""
        print("Création du tableau récapitulatif...")
        
        df_data = []
        
        for day, data in sorted(self.data.items()):
            df_data.append({
                'Jour': day.replace('Day', 'Jour '),
                'Distance (km)': f"{data['distance']:.2f}",
                'Durée': self._format_time(data['duree']),
                'D+ (m)': data['ascension'],
                'D- (m)': data['descente'],
                'FC moy': data['fc_moyenne'],
                'FC max': data['fc_max'],
                'Allure moy': self._format_pace(data['allure_moy']),
                'Calories': data['calories'],
                'Temp °C': data['temperature']
            })
        
        # Ligne totale
        df_data.append({
            'Jour': 'TOTAL',
            'Distance (km)': f"{self.summary_stats['total_distance']:.2f}",
            'Durée': self._format_time(self.summary_stats['total_time']),
            'D+ (m)': self.summary_stats['total_ascent'],
            'D- (m)': self.summary_stats['total_descent'],
            'FC moy': f"{self.summary_stats['avg_hr']:.0f}",
            'FC max': self.summary_stats['max_hr'],
            'Allure moy': self._format_pace(self.summary_stats['avg_pace']),
            'Calories': self.summary_stats['total_calories'],
            'Temp °C': f"{self.summary_stats['avg_temp']:.1f}"
        })
        
        self.summary_df = pd.DataFrame(df_data)
        return self.summary_df
    
    def create_visualizations(self, save_path='output/mont_thabor_analysis.png'):
        """Crée toutes les visualisations sans émojis"""
        print("Création des visualisations...")
        
        plt.style.use('default')
        sns.set_palette("husl")
        
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle('Mont Thabor 2025 - Analyses Détaillées', 
                     fontsize=20, fontweight='bold', y=0.95)
        
        days = list(self.data.keys())
        day_names = [d.replace('Day', 'J') for d in days]
        
        # 1. Distance par jour
        distances = [self.data[day]['distance'] for day in days]
        bars1 = axes[0, 0].bar(day_names, distances, color='#3498db', alpha=0.8, edgecolor='white')
        axes[0, 0].set_title('Distance par jour', fontsize=14, fontweight='bold')
        axes[0, 0].set_ylabel('Distance (km)', fontsize=12)
        for i, v in enumerate(distances):
            axes[0, 0].text(i, v + 0.2, f'{v:.1f}', ha='center', fontweight='bold')
        
        # 2. Dénivelé cumulé
        cumul_d_plus = np.cumsum([self.data[day]['ascension'] for day in days])
        cumul_d_moins = np.cumsum([self.data[day]['descente'] for day in days])
        
        x_days = range(len(days))
        axes[0, 1].plot(x_days, cumul_d_plus, 'o-', color='#27ae60', linewidth=3, markersize=8, label='D+ cumulé')
        axes[0, 1].plot(x_days, cumul_d_moins, 'o-', color='#e74c3c', linewidth=3, markersize=8, label='D- cumulé')
        axes[0, 1].set_title('Dénivelé cumulé', fontsize=14, fontweight='bold')
        axes[0, 1].set_ylabel('Dénivelé (m)', fontsize=12)
        axes[0, 1].set_xticks(x_days)
        axes[0, 1].set_xticklabels(day_names)
        axes[0, 1].legend(fontsize=10)
        axes[0, 1].grid(True, alpha=0.3)
        
        # 3. Fréquence cardiaque
        fc_moy = [self.data[day]['fc_moyenne'] for day in days]
        fc_max = [self.data[day]['fc_max'] for day in days]
        
        width = 0.35
        x = np.arange(len(days))
        bars2 = axes[0, 2].bar(x - width/2, fc_moy, width, label='FC moyenne', 
                               color='#f39c12', alpha=0.8, edgecolor='white')
        bars3 = axes[0, 2].bar(x + width/2, fc_max, width, label='FC max', 
                               color='#e74c3c', alpha=0.8, edgecolor='white')
        axes[0, 2].set_title('Fréquence cardiaque', fontsize=14, fontweight='bold')
        axes[0, 2].set_ylabel('BPM', fontsize=12)
        axes[0, 2].set_xticks(x)
        axes[0, 2].set_xticklabels(day_names)
        axes[0, 2].legend(fontsize=10)
        
        # 4. Allure par jour
        allures = [self.data[day]['allure_moy'] / 60 for day in days]
        
        axes[1, 0].plot(range(len(days)), allures, 'o-', color='#9b59b6', 
                       linewidth=3, markersize=8)
        axes[1, 0].set_title('Allure moyenne par jour', fontsize=14, fontweight='bold')
        axes[1, 0].set_ylabel('Allure (min/km)', fontsize=12)
        axes[1, 0].set_xticks(range(len(days)))
        axes[1, 0].set_xticklabels(day_names)
        axes[1, 0].grid(True, alpha=0.3)
        for i, v in enumerate(allures):
            axes[1, 0].text(i, v + 0.2, f'{v:.1f}', ha='center', fontweight='bold')
        
        # 5. Calories par jour
        calories = [self.data[day]['calories'] for day in days]
        bars4 = axes[1, 1].bar(day_names, calories, color='#e67e22', alpha=0.8, edgecolor='white')
        axes[1, 1].set_title('Calories brûlées par jour', fontsize=14, fontweight='bold')
        axes[1, 1].set_ylabel('Calories', fontsize=12)
        for i, v in enumerate(calories):
            axes[1, 1].text(i, v + 50, f'{v:,}', ha='center', fontweight='bold')
        
        # 6. Température
        temperatures = [self.data[day]['temperature'] for day in days]
        axes[1, 2].plot(range(len(days)), temperatures, 'o-', color='#c0392b', 
                       linewidth=3, markersize=8)
        axes[1, 2].set_title('Température moyenne par jour', fontsize=14, fontweight='bold')
        axes[1, 2].set_ylabel('Température (°C)', fontsize=12)
        axes[1, 2].set_xticks(range(len(days)))
        axes[1, 2].set_xticklabels(day_names)
        axes[1, 2].grid(True, alpha=0.3)
        for i, v in enumerate(temperatures):
            axes[1, 2].text(i, v + 0.5, f'{v:.1f}°', ha='center', fontweight='bold')
        
        # Style général
        fig.patch.set_facecolor('#f8f9fa')
        plt.tight_layout()
        plt.subplots_adjust(top=0.92)
        plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='#f8f9fa')
        print(f"Graphiques sauvegardés: {save_path}")
        
        return fig
    
    def generate_report(self):
        """Génère le rapport complet"""
        print("\nMont Thabor 2025 - Rapport")
        print("=" * 50)
        
        # Équipage
        print(f"\nÉquipage:")
        for name in self.crew_names:
            print(f"  • {name}")
        
        # Statistiques générales
        print(f"\nRésumé général:")
        print(f"Nombre de jours: {self.summary_stats['nb_days']}")
        print(f"Distance totale: {self.summary_stats['total_distance']:.2f} km")
        print(f"Durée totale: {self._format_time(self.summary_stats['total_time'])}")
        print(f"Dénivelé positif: {self.summary_stats['total_ascent']:,} m")
        print(f"Dénivelé négatif: {self.summary_stats['total_descent']:,} m")
        print(f"Calories totales: {self.summary_stats['total_calories']:,}")
        print(f"Allure moyenne: {self._format_pace(self.summary_stats['avg_pace'])}/km")
        print(f"FC moyenne: {self.summary_stats['avg_hr']:.0f} bpm")
        print(f"FC max: {self.summary_stats['max_hr']} bpm")
        print(f"Température moyenne: {self.summary_stats['avg_temp']:.1f}°C")
        
        # Tableau détaillé
        print(f"\nDétail par jour:")
        print(self.summary_df.to_string(index=False))
        
        # Records
        print(f"\nRecords:")
        best_day_distance = max(self.data.items(), key=lambda x: x[1]['distance'])
        best_day_ascent = max(self.data.items(), key=lambda x: x[1]['ascension'])
        best_day_pace = min(self.data.items(), key=lambda x: x[1]['allure_moy'])
        
        print(f"Plus longue distance: {best_day_distance[1]['distance']:.2f} km ({best_day_distance[0]})")
        print(f"Plus gros D+: {best_day_ascent[1]['ascension']:,} m ({best_day_ascent[0]})")
        print(f"Meilleure allure: {self._format_pace(best_day_pace[1]['allure_moy'])}/km ({best_day_pace[0]})")
        
        return self.summary_df
    
    def run_analysis(self):
        """Lance l'analyse complète"""
        self.load_csv_data()
        self.calculate_summary_stats()
        summary_table = self.create_summary_table()
        self.create_visualizations()
        self.generate_report()
        return summary_table

if __name__ == "__main__":
    analyzer = MontThaborAnalyzer()
    summary_table = analyzer.run_analysis()