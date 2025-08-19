#!/usr/bin/env python3
"""
Générateur de carte interactive à partir des fichiers FIT
"""

import folium
import numpy as np
from fitparse import FitFile
from pathlib import Path
import pandas as pd

class TrekMapGenerator:
    def __init__(self, fit_dir="fit-exports"):
        self.fit_dir = Path(fit_dir)
        self.tracks = {}
        self.all_points = []
        
    def parse_fit_files(self):
        """Parse tous les fichiers FIT pour extraire les coordonnées GPS"""
        print("🗺️  Parsing des fichiers FIT...")
        
        for fit_file in sorted(self.fit_dir.glob("Day*.fit")):
            day = fit_file.stem
            print(f"  - {day}")
            
            try:
                fitfile = FitFile(str(fit_file))
                
                coordinates = []
                timestamps = []
                altitudes = []
                heart_rates = []
                
                for record in fitfile.get_messages('record'):
                    lat = None
                    lon = None
                    timestamp = None
                    altitude = None
                    heart_rate = None
                    
                    for record_data in record:
                        if record_data.name == 'position_lat':
                            lat = record_data.value * (180.0 / (2**31))
                        elif record_data.name == 'position_long':
                            lon = record_data.value * (180.0 / (2**31))
                        elif record_data.name == 'timestamp':
                            timestamp = record_data.value
                        elif record_data.name == 'altitude':
                            altitude = record_data.value
                        elif record_data.name == 'heart_rate':
                            heart_rate = record_data.value
                    
                    if lat is not None and lon is not None:
                        coordinates.append([lat, lon])
                        timestamps.append(timestamp)
                        altitudes.append(altitude if altitude else 0)
                        heart_rates.append(heart_rate if heart_rate else 0)
                        
                        self.all_points.append({
                            'lat': lat, 
                            'lon': lon, 
                            'day': day,
                            'altitude': altitude,
                            'heart_rate': heart_rate
                        })
                
                self.tracks[day] = {
                    'coordinates': coordinates,
                    'timestamps': timestamps,
                    'altitudes': altitudes,
                    'heart_rates': heart_rates
                }
                
                print(f"    ✓ {len(coordinates)} points GPS")
                
            except Exception as e:
                print(f"    ✗ Erreur: {e}")
    
    def create_interactive_map(self):
        """Crée une carte interactive avec tous les tracks"""
        if not self.all_points:
            print("❌ Aucune donnée GPS disponible")
            return None
            
        print("🗺️  Création de la carte interactive...")
        
        # Calculer le centre et les limites
        lats = [p['lat'] for p in self.all_points]
        lons = [p['lon'] for p in self.all_points]
        
        center_lat = np.mean(lats)
        center_lon = np.mean(lons)
        
        # Créer la carte
        m = folium.Map(
            location=[center_lat, center_lon],
            zoom_start=12,
            tiles='OpenStreetMap'
        )
        
        # Couleurs pour chaque jour
        colors = ['red', 'blue', 'green', 'purple', 'orange', 'darkred', 'lightred', 'beige']
        
        # Ajouter chaque track
        for i, (day, track_data) in enumerate(self.tracks.items()):
            if track_data['coordinates']:
                color = colors[i % len(colors)]
                
                # Créer la ligne du track
                folium.PolyLine(
                    track_data['coordinates'],
                    color=color,
                    weight=4,
                    opacity=0.8,
                    popup=f"{day.replace('Day', 'Jour ')}"
                ).add_to(m)
                
                # Ajouter des marqueurs de départ et arrivée
                start = track_data['coordinates'][0]
                end = track_data['coordinates'][-1]
                
                folium.Marker(
                    start,
                    popup=f"🚀 Départ {day.replace('Day', 'Jour ')}",
                    icon=folium.Icon(color='green', icon='play')
                ).add_to(m)
                
                folium.Marker(
                    end,
                    popup=f"🏁 Arrivée {day.replace('Day', 'Jour ')}",
                    icon=folium.Icon(color='red', icon='stop')
                ).add_to(m)
        
        # Ajuster la vue pour inclure tous les points
        if lats and lons:
            m.fit_bounds([[min(lats), min(lons)], [max(lats), max(lons)]])
        
        # Sauvegarder la carte
        map_file = 'trek_map.html'
        m.save(map_file)
        print(f"✅ Carte sauvegardée: {map_file}")
        
        return m
    
    def create_elevation_profile(self):
        """Crée un profil d'altitude global"""
        print("📈 Création du profil d'altitude...")
        
        import matplotlib.pyplot as plt
        
        fig, ax = plt.subplots(figsize=(15, 6))
        
        cumul_distance = 0
        all_distances = []
        all_elevations = []
        
        colors = ['red', 'blue', 'green', 'purple', 'orange']
        
        for i, (day, track_data) in enumerate(self.tracks.items()):
            if not track_data['coordinates']:
                continue
                
            coords = track_data['coordinates']
            alts = track_data['altitudes']
            
            # Calculer les distances
            distances = [0]
            for j in range(1, len(coords)):
                lat1, lon1 = coords[j-1]
                lat2, lon2 = coords[j]
                
                # Distance haversine simplifiée
                dlat = np.radians(lat2 - lat1)
                dlon = np.radians(lon2 - lon1)
                a = np.sin(dlat/2)**2 + np.cos(np.radians(lat1)) * np.cos(np.radians(lat2)) * np.sin(dlon/2)**2
                c = 2 * np.arcsin(np.sqrt(a))
                dist = 6371 * c  # Rayon de la Terre en km
                
                distances.append(distances[-1] + dist)
            
            # Ajouter à la distance cumulative
            distances = [d + cumul_distance for d in distances]
            
            # Tracer le profil
            color = colors[i % len(colors)]
            ax.plot(distances, alts, color=color, linewidth=2, alpha=0.8, 
                   label=f"{day.replace('Day', 'Jour ')}")
            
            all_distances.extend(distances)
            all_elevations.extend(alts)
            
            cumul_distance = distances[-1]
        
        ax.set_xlabel('Distance (km)')
        ax.set_ylabel('Altitude (m)')
        ax.set_title('Profil d\'altitude du trek complet')
        ax.legend()
        ax.grid(True, alpha=0.3)
        ax.fill_between(all_distances, all_elevations, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('elevation_profile.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        return fig
    
    def generate_map_report(self):
        """Lance la génération complète de la carte et du profil"""
        self.parse_fit_files()
        
        if self.all_points:
            self.create_interactive_map()
            self.create_elevation_profile()
            
            print(f"\n🗺️  RAPPORT CARTOGRAPHIQUE")
            print(f"Points GPS collectés: {len(self.all_points):,}")
            print(f"Nombre de tracks: {len(self.tracks)}")
            
            # Calcul de l'étendue géographique
            lats = [p['lat'] for p in self.all_points]
            lons = [p['lon'] for p in self.all_points]
            
            print(f"Latitude: {min(lats):.4f} à {max(lats):.4f}")
            print(f"Longitude: {min(lons):.4f} à {max(lons):.4f}")
            
            # Altitude min/max
            alts = [p['altitude'] for p in self.all_points if p['altitude']]
            if alts:
                print(f"Altitude: {min(alts):.0f}m à {max(alts):.0f}m")
        
        else:
            print("❌ Impossible de générer la carte - pas de données GPS")

if __name__ == "__main__":
    map_gen = TrekMapGenerator()
    map_gen.generate_map_report()