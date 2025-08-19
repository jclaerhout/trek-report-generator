# 📁 Structure du Projet Mont Thabor 2025

## 🏗️ Organisation des dossiers

```
trek-report-generator/
├── 📄 generate_report.py          # SCRIPT PRINCIPAL - À utiliser !
├── 📄 requirements.txt            # Dépendances Python
├── 📁 data/                       # DONNÉES D'ENTRÉE
│   ├── csv-exports/               # Fichiers CSV Garmin (Day0.csv à Day4.csv)  
│   ├── gpx-exports/               # Tracés GPX (Day0.gpx à Day4.gpx)
│   └── fit-exports/               # Fichiers FIT (non utilisés)
├── 📁 src/                        # SCRIPTS PYTHON
│   ├── mont_thabor_report_generator.py  # Générateur PDF principal
│   ├── mont_thabor_analyzer.py          # Analyse statistique
│   ├── gpx_map_generator.py             # Traitement GPX et cartes
│   └── [autres scripts legacy]
├── 📁 output/                     # RÉSULTATS GÉNÉRÉS
│   ├── Mont_Thabor_2025_Rapport.pdf     # RAPPORT PRINCIPAL
│   ├── mont_thabor_analysis.png         # Graphiques détaillés
│   ├── mont_thabor_poster.png           # Poster récapitulatif
│   ├── mont_thabor_map.html             # Carte interactive
│   ├── elevation_profile.png            # Profil d'altitude
│   └── trek_map_static.png              # Carte statique
├── 📁 docs/                       # DOCUMENTATION
│   ├── QUICK_START.md             # Démarrage rapide
│   ├── CLAUDE_MEMORY.md           # Mémoire technique complète
│   ├── README.md                  # Documentation générale
│   └── PROJECT_STRUCTURE.md       # Ce fichier
└── 📁 trek_env/                   # Environnement Python virtuel
```

## 🎯 Scripts par ordre d'importance

### ⭐ Scripts principaux (à utiliser)
1. **`generate_report.py`** - Script principal à la racine
   - Lance tout le processus depuis la racine du projet
   - Gère les chemins relatifs automatiquement
   - **C'est celui à utiliser !**

2. **`src/mont_thabor_report_generator.py`** - Générateur PDF complet
   - Combine analyses + cartographie + PDF
   - Utilisé par le script principal

3. **`src/mont_thabor_analyzer.py`** - Analyse statistique
   - Parse les CSV
   - Calcule les stats et génère les graphiques

4. **`src/gpx_map_generator.py`** - Traitement GPX
   - Parse les fichiers GPX
   - Génère cartes et profil d'altitude

### 📦 Scripts legacy (gardés pour référence)
- `src/trek_analyzer.py` - Version originale (legacy)
- `src/generate_trek_report.py` - Ancienne version du générateur
- `src/run_analysis.py` - Version simplifiée
- `src/map_generator.py` - Tentative FIT (abandonné)

## 🚀 Utilisation

### Commande principale
```bash
# Depuis la racine du projet
source trek_env/bin/activate
python generate_report.py
```

### Vérifications automatiques
Le script principal vérifie :
- ✅ Présence des dossiers data/csv-exports et data/gpx-exports
- ✅ Existence du dossier output/
- ✅ Import correct des modules depuis src/

## 📊 Flux des données

```
data/csv-exports/*.csv  ────┐
                            ├─► src/mont_thabor_analyzer.py
data/gpx-exports/*.gpx  ────┤
                            ├─► src/gpx_map_generator.py  
                            │
                            ├─► src/mont_thabor_report_generator.py
                            │
                            └─► output/ (tous les résultats)
```

## 🔧 Avantages de cette organisation

### ✅ Séparation claire
- **Code source** isolé dans `src/`
- **Données** séparées dans `data/`
- **Résultats** centralisés dans `output/`
- **Documentation** organisée dans `docs/`

### ✅ Chemins relatifs propres
- Plus besoin de se préoccuper du répertoire de travail
- Script principal gère tout automatiquement
- Chemins cohérents et portables

### ✅ Évolutivité
- Facile d'ajouter de nouveaux scripts dans `src/`
- Structure extensible pour futurs treks
- Documentation centralisée et versionnée

## 🔄 Adaptation pour nouveaux treks

1. **Remplacer les données** dans `data/`
   - Nouveaux CSV dans `data/csv-exports/`
   - Nouveaux GPX dans `data/gpx-exports/`

2. **Adapter les scripts** dans `src/`
   - Modifier les noms d'équipage
   - Changer le titre du trek
   - Ajuster les couleurs si nécessaire

3. **Lancer** depuis la racine
   ```bash
   python generate_report.py
   ```

4. **Récupérer les résultats** dans `output/`

---

*Structure créée et testée le 19/08/2025 - Fonctionne parfaitement ! ✅*