import os
import pytest

def test_environment_variables():
    """Test que les variables d'environnement existent"""
    
    # Récupérer les variables d'environnement
    db_url = os.environ.get('DB_URL')
    api_key = os.environ.get('API_KEY')
    app_env = os.environ.get('APP_ENV', 'development')
    
    # Vérifications
    assert db_url is not None, "DB_URL doit être définie"
    assert api_key is not None, "API_KEY doit être définie"
    assert app_env in ['testing', 'development', 'production']
    
    # Afficher (sécurisé) - Ne montre pas les vraies valeurs
    print(f"✅ Environnement : {app_env}")
    print(f"��� DB_URL définie (longueur: {len(db_url)})")
    print(f"��� API_KEY définie (longueur: {len(api_key)})")
