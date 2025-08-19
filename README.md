# trek-report-generator

🏔️ **Générateur automatique de rapports de trek** à partir de données Garmin/Strava

## ⚡ Quick Start

```bash
# 1. Activer l'environnement virtuel
source trek_env/bin/activate

# 2. Générer le rapport complet
python generate_report.py
```

## 📊 Résultats générés

- **Rapport PDF professionnel** avec toutes les statistiques
- **Cartes interactives** avec tracés GPX 
- **Graphiques détaillés** (distance, dénivelé, FC, etc.)
- **Poster récapitulatif** pour impression

## 🎯 Exemple : Mont Thabor 2025

**73,10 km • 5 jours • 5 participants • 21,615 points GPS analysés**

[Voir la documentation complète →](docs/README.md)

## 📁 Structure

```
trek-report-generator/
├── generate_report.py          # Script principal
├── data/                       # Données d'entrée (CSV/GPX)
├── src/                        # Code source 
├── output/                     # Rapports générés
└── docs/                       # Documentation
```

## 🚀 Réutilisation

1. Remplacer les données dans `data/`
2. Adapter les paramètres du trek
3. Relancer `python generate_report.py`

---

**Compatible avec :** Garmin Connect • Strava • Exports CSV/GPX/FIT

*Développé avec Python et Claude Code*