# Transcription Audio

Une application web simple pour transcrire des fichiers audio en texte PDF en utilisant l'API OpenAI Whisper.

## Fonctionnalités

- Interface web intuitive et moderne
- Support de multiples formats audio (MP3, WAV, M4A, OGG, FLAC, AAC)
- Transcription en français avec le modèle Whisper d'OpenAI
- Génération automatique de PDF
- Glisser-déposer pour les fichiers
- Design responsive

## Installation

1. Clonez ou téléchargez ce projet
2. Installez les dépendances :
   ```bash
   pip install -r requirements.txt
   ```

## Utilisation

1. Lancez l'application :
   ```bash
   python app.py
   ```
2. Ouvrez votre navigateur et allez sur `http://localhost:5000`
3. Entrez votre clé API OpenAI (disponible sur [platform.openai.com](https://platform.openai.com))
4. Uploadez votre fichier audio
5. Cliquez sur "Lancer la transcription"
6. Téléchargez votre transcription en PDF

## Configuration

- L'application écoute sur le port 5000
- Taille maximale des fichiers : 100MB
- Langue de transcription : Français

## Sécurité

- Les clés API ne sont pas sauvegardées
- Les fichiers temporaires sont supprimés après traitement
- L'application fonctionne localement uniquement

## Dépendances

- Flask 2.3.3 : Framework web
- Google Generative AI : API pour la transcription Gemini
- ReportLab : Génération de PDF
- Werkzeug 2.3.7 : Utilitaires Flask

## Notes

- Une clé API Google Gemini valide est requise
- La transcription peut prendre du temps selon la taille du fichier
- Gemini 2.5 Flash est le modèle le plus récent (juin 2025) avec excellent quota gratuit
