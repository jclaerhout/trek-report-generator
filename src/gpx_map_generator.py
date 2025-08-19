#!/usr/bin/env python3
"""
Générateur de carte interactive à partir des fichiers GPX
Mont Thabor 2025
"""

import folium
import gpxpy
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd
from datetime import datetime

class GPXMapGenerator:
    def __init__(self, gpx_dir="data/gpx-exports"):
        self.gpx_dir = Path(gpx_dir)
        self.tracks = {}
        self.all_points = []
        self.colors = ['#e74c3c', '#3498db', '#27ae60', '#f39c12', '#9b59b6']
        
    def parse_gpx_files(self):
        """Parse tous les fichiers GPX pour extraire les coordonnées GPS"""
        print("Parsing des fichiers GPX Mont Thabor...")
        
        for i, gpx_file in enumerate(sorted(self.gpx_dir.glob("Day*.gpx"))):
            day = gpx_file.stem
            print(f"  - {day}")
            
            try:
                with open(gpx_file, 'r') as f:
                    gpx = gpxpy.parse(f)
                
                coordinates = []
                timestamps = []
                altitudes = []
                heart_rates = []
                temperatures = []
                
                for track in gpx.tracks:
                    for segment in track.segments:
                        for point in segment.points:
                            coordinates.append([point.latitude, point.longitude])
                            timestamps.append(point.time)
                            altitudes.append(point.elevation if point.elevation else 0)
                            
                            # Extraire HR et température des extensions
                            hr = 0
                            temp = 0
                            if point.extensions:
                                for ext in point.extensions:
                                    for child in ext:
                                        if 'hr' in child.tag:
                                            try:
                                                hr = int(child.text)
                                            except:
                                                hr = 0
                                        elif 'atemp' in child.tag:
                                            try:
                                                temp = float(child.text)
                                            except:
                                                temp = 0
                            
                            heart_rates.append(hr)
                            temperatures.append(temp)
                            
                            self.all_points.append({
                                'lat': point.latitude,
                                'lon': point.longitude,
                                'day': day,
                                'altitude': point.elevation if point.elevation else 0,
                                'heart_rate': hr,
                                'temperature': temp,
                                'time': point.time
                            })
                
                self.tracks[day] = {
                    'coordinates': coordinates,
                    'timestamps': timestamps,
                    'altitudes': altitudes,
                    'heart_rates': heart_rates,
                    'temperatures': temperatures,
                    'color': self.colors[i % len(self.colors)]
                }
                
                print(f"    {len(coordinates)} points GPS extraits")
                
            except Exception as e:
                print(f"    Erreur lors du parsing: {e}")
    
    def create_interactive_map(self):
        """Crée une carte interactive avec tous les tracks"""
        if not self.all_points:
            print("Aucune donnée GPS disponible")
            return None
            
        print("Création de la carte interactive...")
        
        # Calculer le centre et les limites
        lats = [p['lat'] for p in self.all_points]
        lons = [p['lon'] for p in self.all_points]
        
        center_lat = np.mean(lats)
        center_lon = np.mean(lons)
        
        # Créer la carte avec style terrain
        m = folium.Map(
            location=[center_lat, center_lon],
            zoom_start=13,
            tiles=None
        )
        
        # Ajouter différentes couches de cartes
        folium.TileLayer('OpenStreetMap', name='OpenStreetMap').add_to(m)
        folium.TileLayer(
            tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
            attr='Esri',
            name='Satellite',
            overlay=False,
            control=True
        ).add_to(m)
        folium.TileLayer(
            tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Topo_Map/MapServer/tile/{z}/{y}/{x}',
            attr='Esri',
            name='Terrain',
            overlay=False,
            control=True
        ).add_to(m)
        
        # Ajouter chaque track
        day_names = ['Jour 0', 'Jour 1', 'Jour 2', 'Jour 3', 'Jour 4']
        
        for i, (day, track_data) in enumerate(self.tracks.items()):
            if track_data['coordinates']:
                day_name = day_names[i] if i < len(day_names) else day
                
                # Créer la ligne du track
                folium.PolyLine(
                    track_data['coordinates'],
                    color=track_data['color'],
                    weight=4,
                    opacity=0.8,
                    popup=folium.Popup(f"<b>{day_name}</b><br>Distance: {len(track_data['coordinates'])} points", 
                                     max_width=200)
                ).add_to(m)
                
                # Marqueurs de départ et arrivée
                start = track_data['coordinates'][0]
                end = track_data['coordinates'][-1]
                
                folium.Marker(
                    start,
                    popup=folium.Popup(f"<b>Départ {day_name}</b>", max_width=150),
                    icon=folium.Icon(color='green', icon='play', prefix='fa')
                ).add_to(m)
                
                folium.Marker(
                    end,
                    popup=folium.Popup(f"<b>Arrivée {day_name}</b>", max_width=150),
                    icon=folium.Icon(color='red', icon='stop', prefix='fa')
                ).add_to(m)
        
        # Ajouter contrôle des couches
        folium.LayerControl().add_to(m)
        
        # Ajuster la vue
        if lats and lons:
            bounds = [[min(lats), min(lons)], [max(lats), max(lons)]]
            m.fit_bounds(bounds, padding=(20, 20))
        
        # Sauvegarder
        map_file = 'output/mont_thabor_map.html'
        m.save(map_file)
        print(f"Carte sauvegardée: {map_file}")
        
        return m
    
    def create_elevation_profile(self, save_path='output/elevation_profile.png'):
        """Crée un profil d'altitude global"""
        print("Création du profil d'altitude...")
        
        fig, ax = plt.subplots(figsize=(15, 8))
        fig.patch.set_facecolor('#f8f9fa')
        
        cumul_distance = 0
        all_distances = []
        all_elevations = []
        day_boundaries = [0]
        
        day_names = ['Jour 0', 'Jour 1', 'Jour 2', 'Jour 3', 'Jour 4']
        
        for i, (day, track_data) in enumerate(self.tracks.items()):
            if not track_data['coordinates']:
                continue
                
            coords = track_data['coordinates']
            alts = track_data['altitudes']
            
            # Calculer les distances entre points
            distances = [cumul_distance]
            for j in range(1, len(coords)):
                lat1, lon1 = coords[j-1]
                lat2, lon2 = coords[j]
                
                # Distance haversine
                dlat = np.radians(lat2 - lat1)
                dlon = np.radians(lon2 - lon1)
                a = (np.sin(dlat/2)**2 + 
                     np.cos(np.radians(lat1)) * np.cos(np.radians(lat2)) * 
                     np.sin(dlon/2)**2)
                c = 2 * np.arcsin(np.sqrt(a))
                dist = 6371 * c * 1000  # en mètres
                
                distances.append(distances[-1] + dist)
            
            # Convertir en km
            distances = [d / 1000 for d in distances]
            
            # Tracer le profil avec couleur du jour
            day_name = day_names[i] if i < len(day_names) else day
            ax.plot(distances, alts, color=track_data['color'], 
                   linewidth=3, alpha=0.8, label=day_name)
            
            all_distances.extend(distances)
            all_elevations.extend(alts)
            
            cumul_distance = distances[-1]
            day_boundaries.append(cumul_distance)
        
        # Style du graphique
        ax.fill_between(all_distances, all_elevations, alpha=0.3, color='lightblue')
        ax.set_xlabel('Distance (km)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Altitude (m)', fontsize=12, fontweight='bold')
        ax.set_title('Mont Thabor 2025 - Profil d\'altitude', 
                    fontsize=16, fontweight='bold', pad=20)
        
        # Lignes verticales pour séparer les jours
        for boundary in day_boundaries[1:-1]:
            ax.axvline(x=boundary, color='gray', linestyle='--', alpha=0.5)
        
        ax.legend(loc='upper right', framealpha=0.9)
        ax.grid(True, alpha=0.3)
        
        # Stats sur le graphique
        if all_elevations:
            min_alt = min(all_elevations)
            max_alt = max(all_elevations)
            ax.text(0.02, 0.98, f'Alt min: {min_alt:.0f}m\nAlt max: {max_alt:.0f}m', 
                   transform=ax.transAxes, verticalalignment='top',
                   bbox=dict(boxstyle="round,pad=0.3", facecolor='white', alpha=0.8),
                   fontsize=10)
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='#f8f9fa')
        print(f"Profil d'altitude sauvegardé: {save_path}")
        
        return fig
    
    def create_map_image(self, save_path='output/trek_map_static.png'):
        """Crée une image statique de la carte pour le PDF"""
        print("Création de l'image statique de la carte...")
        
        if not self.all_points:
            return None
            
        fig, ax = plt.subplots(figsize=(12, 10))
        fig.patch.set_facecolor('#f8f9fa')
        
        # Tracer tous les tracks
        day_names = ['Jour 0', 'Jour 1', 'Jour 2', 'Jour 3', 'Jour 4']
        
        for i, (day, track_data) in enumerate(self.tracks.items()):
            if track_data['coordinates']:
                lats = [coord[0] for coord in track_data['coordinates']]
                lons = [coord[1] for coord in track_data['coordinates']]
                
                day_name = day_names[i] if i < len(day_names) else day
                
                ax.plot(lons, lats, color=track_data['color'], 
                       linewidth=3, alpha=0.8, label=day_name)
                
                # Points de départ/arrivée
                ax.scatter(lons[0], lats[0], color='green', s=100, 
                          marker='o', zorder=5, edgecolors='white', linewidths=2)
                ax.scatter(lons[-1], lats[-1], color='red', s=100, 
                          marker='s', zorder=5, edgecolors='white', linewidths=2)
        
        ax.set_xlabel('Longitude', fontsize=12, fontweight='bold')
        ax.set_ylabel('Latitude', fontsize=12, fontweight='bold')
        ax.set_title('Mont Thabor 2025 - Tracé complet', 
                    fontsize=16, fontweight='bold', pad=20)
        
        ax.legend(loc='upper left', framealpha=0.9)
        ax.grid(True, alpha=0.3)
        ax.set_aspect('equal')
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='#f8f9fa')
        print(f"Carte statique sauvegardée: {save_path}")
        
        return fig
    
    def generate_map_report(self):
        """Lance la génération complète"""
        self.parse_gpx_files()
        
        if self.all_points:
            self.create_interactive_map()
            self.create_elevation_profile()
            self.create_map_image()
            
            print(f"\nRapport cartographique Mont Thabor 2025")
            print(f"Points GPS collectés: {len(self.all_points):,}")
            print(f"Nombre de tracks: {len(self.tracks)}")
            
            # Statistiques géographiques
            lats = [p['lat'] for p in self.all_points]
            lons = [p['lon'] for p in self.all_points]
            alts = [p['altitude'] for p in self.all_points if p['altitude']]
            
            if lats and lons and alts:
                print(f"Zone couverte:")
                print(f"  Latitude: {min(lats):.4f}° à {max(lats):.4f}°")
                print(f"  Longitude: {min(lons):.4f}° à {max(lons):.4f}°")
                print(f"  Altitude: {min(alts):.0f}m à {max(alts):.0f}m")
        
        else:
            print("Impossible de générer la carte - pas de données GPS")
        
        return len(self.all_points) > 0

if __name__ == "__main__":
    map_gen = GPXMapGenerator()
    success = map_gen.generate_map_report()