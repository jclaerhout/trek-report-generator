#!/usr/bin/env python3
"""
Mont Thabor 2025 - Script principal
Lance la génération complète du rapport depuis la racine du projet
"""

import sys
import os
from pathlib import Path

# Ajouter le dossier src au path Python
project_root = Path(__file__).parent
src_path = project_root / "src"
sys.path.insert(0, str(src_path))

# Changer le répertoire de travail vers la racine du projet
os.chdir(project_root)

# Importer et lancer le générateur
try:
    from mont_thabor_report_generator import MontThaborPDFGenerator
    
    def main():
        """Lance la génération du rapport Mont Thabor 2025"""
        print("🏔️  Mont Thabor 2025 - Générateur de rapport")
        print("=" * 60)
        print(f"📁 Répertoire de travail: {project_root}")
        print(f"📁 Scripts source: {src_path}")
        print("")
        
        # Vérifier que les dossiers nécessaires existent
        required_dirs = ["data/csv-exports", "data/gpx-exports", "output"]
        for dir_path in required_dirs:
            dir_full_path = project_root / dir_path
            if not dir_full_path.exists():
                print(f"❌ Dossier manquant: {dir_path}")
                return False
            print(f"✅ Dossier trouvé: {dir_path}")
        
        print("")
        
        # Lancer la génération
        generator = MontThaborPDFGenerator()
        pdf_file = generator.generate_complete_report()
        
        print(f"\n🎉 Rapport Mont Thabor 2025 généré avec succès !")
        print(f"📄 Fichier principal: {pdf_file}")
        print(f"📁 Tous les fichiers sont dans: output/")
        
        return True
    
    if __name__ == "__main__":
        success = main()
        if not success:
            sys.exit(1)
            
except ImportError as e:
    print(f"❌ Erreur d'import: {e}")
    print("Vérifiez que tous les fichiers sont présents dans src/")
    sys.exit(1)
except Exception as e:
    print(f"❌ Erreur lors de l'exécution: {e}")
    sys.exit(1)