# Déploiement sur Render.com

## Étapes pour déployer votre application de transcription audio

### 1. Préparation du dépôt Git

```bash
# Initialisez Git (si pas déjà fait)
git init

# Ajoutez tous les fichiers
git add .

# Commitez les changements
git commit -m "Initial commit - Transcription audio app"

# Créez un repo sur GitHub et connectez-le
git remote add origin https://github.com/VOTRE_USERNAME/VOTRE_REPO.git
git push -u origin main
```

### 2. Configuration sur Render.com

1. **Créez un compte** sur [render.com](https://render.com)
2. **Cliquez sur "New +"** → "Web Service"
3. **Connectez votre compte GitHub**
4. **Sélectionnez votre dépôt**
5. **Configurez le service** :
   - **Name**: transcription-audio (ou votre choix)
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Instance Type**: Free (pour commencer)

### 3. Variables d'environnement (optionnel)

Dans les settings de votre service sur Render, vous pouvez ajouter :
- `FLASK_ENV`: `production`
- `PYTHON_VERSION`: `3.9.16`

### 4. Déploiement automatique

Render va automatiquement :
- Détecter votre application Flask
- Installer les dépendances depuis `requirements.txt`
- Utiliser le `Procfile` pour lancer l'application
- Vous donner une URL publique comme `https://votre-app.onrender.com`

### 5. Fonctionnalités après déploiement

- ✅ Interface web accessible publiquement
- ✅ Upload de fichiers audio
- ✅ Transcription avec Gemini 2.5 Flash
- ✅ Génération de PDF
- ✅ Chaque utilisateur utilise sa propre clé API

### Limites de la version gratuite Render

- **750 heures/mois** d'exécution
- **512MB RAM**
- **Dormance après 15 minutes** d'inactivité (réveil en ~30 secondes)
- **Custom domain** non disponible

### Sécurité

- Les clés API des utilisateurs ne sont pas stockées
- Les fichiers temporaires sont supprimés après traitement
- L'application fonctionne en HTTPS automatiquement

### Monitoring

Render fournit :
- Logs en temps réel
- Métriques d'utilisation
- Alertes en cas d'erreur

Votre application sera accessible publiquement et任何人 pourra l'utiliser avec sa propre clé API Gemini !
