# trek-report-generator

## 🏔️ Générateur de Rapports de Trek Automatique

### Mont Thabor 2025 - Cas d'étude

## 🏔️ Description

Système complet d'analyse et de génération automatique de rapports de trek à partir de données Garmin/Strava.

**Exemple concret :** Mont Thabor 2025 (73,10 km, 5 jours, 5 participants).

Génère automatiquement un rapport PDF professionnel avec :

- **Analyse statistique complète** (distance, dénivelé, fréquence cardiaque, calories...)
- **Cartographie interactive** avec tracés GPX
- **Visualisations graphiques** détaillées
- **Rapport PDF** regroupant tout le contenu

## 👥 Équipage Mont Thabor 2025

- Basile Boland
- Julien Claerhout
- Martin Dumortier
- Louis Joseph
- Emile Windal

## 🚀 Utilisation

### Installation des dépendances

```bash
# Créer l'environnement virtuel
python3 -m venv trek_env

# Activer l'environnement
source trek_env/bin/activate

# Installer les dépendances
pip install -r requirements.txt
```

### Génération du rapport complet

```bash
# Activer l'environnement virtuel
source trek_env/bin/activate

# Générer le rapport complet
python generate_report.py
```

## 📁 Structure des données

### Dossiers requis
- `data/csv-exports/` - Fichiers CSV des activités Garmin (Day0.csv, Day1.csv, ...)
- `data/gpx-exports/` - Fichiers GPX avec les tracés GPS (Day0.gpx, Day1.gpx, ...)

### Format attendu des CSV
Les fichiers CSV doivent contenir les colonnes :
- Distance, Durée, Dénivelé (D+/D-), Fréquence cardiaque, Calories, Température, etc.

## 📊 Fichiers générés

Tous les fichiers sont générés dans le dossier `output/` :

### Rapport principal
- **`output/Mont_Thabor_2025_Rapport.pdf`** - Rapport PDF complet

### Visualisations
- **`output/mont_thabor_analysis.png`** - Graphiques détaillés (6 analyses)
- **`output/mont_thabor_poster.png`** - Poster récapitulatif
- **`output/elevation_profile.png`** - Profil d'altitude du trek complet
- **`output/trek_map_static.png`** - Carte statique du tracé

### Cartes interactives
- **`output/mont_thabor_map.html`** - Carte interactive avec les tracés

## 🔧 Scripts disponibles

### Script principal
- **`generate_report.py`** - Script principal à la racine (utilise celui-ci !)

### Scripts internes (dans src/)
- `mont_thabor_report_generator.py` - Générateur de rapport complet
- `mont_thabor_analyzer.py` - Analyseur statistique
- `gpx_map_generator.py` - Générateur de cartes GPX

### Scripts legacy
- `trek_analyzer.py` - Version précédente (legacy)
- `run_analysis.py` - Version simplifiée

## 🎯 Statistiques générées

### Résumé global
- Distance totale et par jour
- Dénivelé positif/négatif total et par jour
- Durée totale et temps de déplacement
- Calories brûlées
- Fréquence cardiaque (moyenne/maximale)
- Allure moyenne
- Température moyenne

### Analyses détaillées
- Comparaison jour par jour
- Records personnels
- Profils d'altitude
- Cartographie complète
- Distribution des métriques

## 🗺️ Cartographie

Le système traite les fichiers GPX pour générer :
- **Carte interactive** avec contrôles de couches (OpenStreetMap, Satellite, Terrain)
- **Tracés colorés** par jour avec points de départ/arrivée
- **Profil d'altitude** détaillé
- **Statistiques géographiques** (zone couverte, altitude min/max)

## 📝 Notes techniques

- **Parsing GPX** : Extraction automatique des coordonnées, altitude, FC, température
- **Gestion des erreurs** : Le système continue même si certaines données sont manquantes
- **Format PDF** : Rapport professionnel multi-pages avec tableaux et graphiques
- **Compatibilité** : Fonctionne avec les exports Garmin Connect et Strava

## 🔄 Pour de futurs treks

1. Remplacer les fichiers dans `csv-exports/` et `gpx-exports/`
2. Modifier les noms dans `mont_thabor_analyzer.py` si nécessaire
3. Changer le titre du trek dans les scripts
4. Relancer `python generate_mont_thabor_report.py`

---

## 🚀 Utilisation pour d'autres treks

Ce système est conçu pour être réutilisable :

1. **Remplacer les données** dans `data/`
2. **Adapter les noms d'équipage** dans `src/mont_thabor_analyzer.py` 
3. **Modifier le titre** ("Mont Thabor 2025" → nouveau trek)
4. **Relancer** avec `python generate_report.py`

## 📈 Fonctionnalités

- ✅ **Analyse automatique** des CSV et GPX Garmin
- ✅ **Rapport PDF professionnel** multi-pages
- ✅ **Cartes interactives** avec plusieurs couches
- ✅ **Graphiques détaillés** (6 types d'analyses)
- ✅ **Poster récapitulatif** pour impression
- ✅ **Structure modulaire** et extensible

---

*trek-report-generator • Généré avec Python et Claude Code*