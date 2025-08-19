# 🚀 QUICK START - Mont Thabor 2025 Report Generator

## Pour une session Claude future - Lisez ceci en premier !

### 📋 Contexte rapide
- **Projet :** Générateur automatique de rapports de trek
- **Trek :** Mont Thabor 2025 (73,10 km, 5 jours, 5 participants)
- **Données :** CSV Garmin + GPX avec 21,615 points GPS
- **Objectif :** PDF professionnel complet automatique

### ⚡ Commande principale (NOUVELLE STRUCTURE)
```bash
source trek_env/bin/activate
python generate_report.py    # ← SCRIPT PRINCIPAL À LA RACINE
```

### 📁 Structure réorganisée
```
trek-report-generator/
├── generate_report.py       # ← SCRIPT PRINCIPAL
├── data/csv-exports/        # ← Données CSV
├── data/gpx-exports/        # ← Données GPX  
├── src/                     # ← Scripts Python
├── output/                  # ← Tous les résultats
└── docs/                    # ← Documentation
```

### 🎯 Résultats dans output/
- **output/Mont_Thabor_2025_Rapport.pdf** - Rapport complet
- **output/mont_thabor_analysis.png** - Graphiques détaillés
- **output/mont_thabor_map.html** - Carte interactive

### 👥 Équipage
Basile Boland, Julien Claerhout, Martin Dumortier, Louis Joseph, Emile Windal

### ⚠️ Points critiques
- **Structure réorganisée** en août 2025 ✅
- **Script principal** à la racine gère tout ✅
- **Chemins relatifs** automatiques ✅
- **Système testé** et fonctionnel ✅

---
**💡 Pour aide détaillée → docs/CLAUDE_MEMORY.md**  
**📁 Pour comprendre la structure → docs/PROJECT_STRUCTURE.md**