# CLAUDE MEMORY - Projet trek-report-generator Mont Thabor 2025

## 📋 CONTEXTE DU PROJET

### Objectif principal
Créer un système d'analyse automatique de données de trek pour générer des rapports complets et professionnels à partir d'exports Garmin/Strava.

### Historique
- **Trek réalisé :** Mont Thabor dans les Alpes (août 2025)
- **Données source :** 5 jours d'activité (Day0 à Day4)
- **Équipage :** 5 personnes
- **Problème initial :** Les logiciels web existants ne donnaient pas les rapports désirés

## 👥 ÉQUIPAGE MONT THABOR 2025
- Basile Boland
- Julien Claerhout  
- Martin Dumortier
- Louis Joseph
- Emile Windal

## 🏔️ STATISTIQUES FINALES DU TREK
- **Distance totale :** 73,10 km sur 5 jours
- **Durée totale :** 24h01:34 de marche
- **Dénivelé positif :** 3,965 m
- **Dénivelé négatif :** 4,033 m
- **Calories :** 8,494 brûlées
- **Altitude :** 1646m à 3181m
- **Points GPS :** 21,615 analysés
- **FC moyenne :** 134 bpm (max 184)
- **Température moyenne :** 29°C

## 📁 STRUCTURE DES DONNÉES

### Dossiers d'entrée
```
csv-exports/     # Données statistiques Garmin (Day0.csv à Day4.csv)
gpx-exports/     # Tracés GPS détaillés (Day0.gpx à Day4.gpx) 
fit-exports/     # Fichiers bruts (non utilisés finalement)
```

### Format CSV attendu
Colonnes requises dans les CSV :
- Circuits, Durée, Distance, Allure moyenne
- Fréquence cardiaque moyenne/maximale
- Ascension, Descente totale
- Cadence moyenne, Calories, Température moyenne
- Temps de déplacement, Allure moyenne en déplacement

## 🛠️ ARCHITECTURE TECHNIQUE

### Scripts principaux (ordre d'importance)
1. **`generate_mont_thabor_report.py`** - SCRIPT PRINCIPAL à utiliser
2. **`mont_thabor_report_generator.py`** - Générateur PDF complet
3. **`mont_thabor_analyzer.py`** - Analyse statistique des CSV
4. **`gpx_map_generator.py`** - Traitement GPX et cartographie

### Scripts legacy (gardés pour référence)
- `trek_analyzer.py` - Version originale (legacy)
- `run_analysis.py` - Version simplifiée
- `map_generator.py` - Tentative FIT (échec)

### Dépendances Python
```
pandas>=1.5.0      # Traitement CSV
numpy>=1.21.0      # Calculs numériques
matplotlib>=3.5.0  # Graphiques
seaborn>=0.11.0    # Style graphiques
folium>=0.14.0     # Cartes interactives
gpxpy>=1.5.0       # Parsing GPX
reportlab>=4.0.0   # Génération PDF
```

## 🎯 FONCTIONNALITÉS IMPLÉMENTÉES

### Analyses statistiques
- ✅ Calculs par jour et totaux (distance, D+/D-, durée, FC, calories)
- ✅ Records personnels (plus longue distance, plus gros D+, meilleure allure)
- ✅ Moyennes et métriques agrégées
- ✅ Tableau récapitulatif complet

### Visualisations
- ✅ 6 graphiques détaillés (distance, dénivelé, FC, allure, calories, température)
- ✅ Profil d'altitude global avec couleurs par jour
- ✅ Poster récapitulatif stylé
- ✅ Graphiques sans émojis (problème de police résolu)

### Cartographie
- ✅ Parsing GPX avec extraction coordonnées + métadonnées (FC, température)
- ✅ Carte interactive HTML avec 3 couches (OpenStreetMap, Satellite, Terrain)
- ✅ Tracés colorés par jour avec marqueurs départ/arrivée
- ✅ Carte statique PNG pour inclusion PDF
- ✅ Calculs de zone géographique couverte

### Rapport PDF
- ✅ Document multi-pages professionnel
- ✅ Page de titre avec équipage
- ✅ Tableaux statistiques stylés
- ✅ Intégration de toutes les images générées
- ✅ Mise en forme cohérente

## ⚠️ PROBLÈMES RÉSOLUS

### Parsing de données
- **Problème :** Types mixtes dans CSV (str/float)
- **Solution :** Conversion explicite `str()` avant `.replace()`

### Fichiers FIT
- **Problème :** FitFile() n'acceptait pas les objets Path
- **Solution :** Conversion `str(fit_file)` mais coordonnées GPS manquantes
- **Décision :** Abandon FIT, utilisation GPX exclusivement

### Caractères spéciaux
- **Problème :** Emojis affichés comme rectangles
- **Solution :** Suppression complète des emojis, utilisation de texte pur

### Génération PDF
- **Problème :** Erreur double append dans ReportLab
- **Solution :** `story.append(story.append(table))` → `story.append(table)`

## 🔧 UTILISATION

### Commandes essentielles
```bash
# Setup initial (une seule fois)
python3 -m venv trek_env
source trek_env/bin/activate
pip install -r requirements.txt

# Génération rapport (usage normal)
source trek_env/bin/activate
python generate_mont_thabor_report.py
```

### Fichiers générés
```
Mont_Thabor_2025_Rapport.pdf    # PRINCIPAL - Rapport PDF complet
mont_thabor_analysis.png        # 6 graphiques statistiques  
mont_thabor_poster.png          # Poster récapitulatif
mont_thabor_map.html           # Carte interactive
elevation_profile.png           # Profil altitude
trek_map_static.png            # Carte pour PDF
```

## 🎨 CHOIX DE DESIGN

### Palette couleurs
- Titre : `#2c3e50` (bleu foncé)
- Fond : `#f8f9fa` (gris très clair)
- Tracés cartes : `['#e74c3c', '#3498db', '#27ae60', '#f39c12', '#9b59b6']`

### Style graphiques
- Police : Helvetica/DejaVu Sans
- DPI : 300 (haute qualité)
- Pas d'emojis (problèmes de rendu)
- Grilles légères (alpha=0.3)

## 🔄 ÉVOLUTIONS FUTURES POSSIBLES

### Améliorations techniques
- Support multi-treks dans un seul PDF
- Comparaison avec treks précédents  
- Export Excel des tableaux
- Calcul de zones de fréquence cardiaque
- Analyse météo détaillée

### Nouvelles visualisations
- Heatmap de vitesse sur la carte
- Graphique 3D du parcours
- Animation temporelle du trek
- Comparaison avec d'autres équipages

### Automatisations
- Script de téléchargement automatique depuis Garmin Connect
- Intégration API Strava
- Génération automatique à date fixe
- Envoi email du rapport

## 📝 NOTES IMPORTANTES

### Bonnes pratiques identifiées
- Toujours tester le parsing des CSV en premier
- Vérifier la présence des données GPS dans les GPX
- Générer les images avant le PDF
- Utiliser des chemins absolus pour les images

### Pièges à éviter
- Ne pas utiliser d'emojis dans matplotlib
- Attention aux types de données pandas (str/float/int)
- Vérifier que les fichiers image existent avant inclusion PDF
- Ne jamais faire `story.append(story.append())`

### Performances
- 21,615 points GPS traités en ~30 secondes
- Génération PDF complète : ~45 secondes
- Pas de problèmes mémoire identifiés

## 🚀 RÉUTILISATION POUR FUTURS TREKS

### Adaptation rapide
1. Remplacer les CSV/GPX dans les dossiers appropriés
2. Modifier `self.crew_names` dans `mont_thabor_analyzer.py`
3. Changer les titres de "Mont Thabor 2025" vers nouveau trek
4. Relancer `python generate_mont_thabor_report.py`

### Variables à adapter
```python
# Dans mont_thabor_analyzer.py
self.crew_names = ['Nom1', 'Nom2', ...]  # Nouveaux participants

# Dans tous les fichiers
"Mont Thabor 2025" → "Nouveau Trek 2026"  # Nouveau titre
```

---

**🎯 CE FICHIER SERT DE MÉMOIRE COMPLÈTE POUR CLAUDE**  
*Inclure ce contexte au début de toute nouvelle session sur ce projet*