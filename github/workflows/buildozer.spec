[app]

# (str) Titre de ton application
title = Global Leader Simulator 2026

# (str) Nom du package (identifiant unique pour Android)
package.name = globalleadersim

# (str) Domaine du package (ex: org.tonpseudo)
package.domain = org.jonathan

# (str) Répertoire où se trouve ton main.py
source.dir = . globalleader 

# (str) Liste des extensions de fichiers à inclure
# Inclus .py, .kv, .svg, .sqlite3, .db, .json, .cs (pour nuclearmanager), .mp3, .txt
source.include_exts = py,kv,svg,sqlite3,db,json,cs,mp3,wav,txt,jpg,atlas

# (list) Motifs de fichiers à inclure (pour être sûr de ne rien oublier)
# On force l'inclusion de tous tes fichiers de logique et de données
source.include_patterns = assets/*, data/*, models/*, *.cs, *.db, *.sqlite3, *.kv

# (str) Version de l'application
version = 0.1.0

# (list) Dépendances de l'application
# 'pillow' est essentiel pour la gestion des images et SVG dans Kivy
# 'requests' est là au cas où tu voudrais lier des données réelles du web
requirements = python3,kivy==2.3.0,pillow,requests,urllib3

# (str) Orientation de l'écran
# 'landscape' (paysage) est vivement conseillé pour les tableaux de gestion et les cartes
orientation = landscape

# (bool) Indique si l'application doit être en plein écran
fullscreen = 1

# (list) Permissions Android (NÉCESSAIRE pour ton jeu)
# - STORAGE : Pour sauvegarder la progression de ton pays et les stats des joueurs
# - VIBRATE : Pour les alertes nucléaires, diplomatiques ou les buts (mode foot)
# - INTERNET : Pour d'éventuelles mises à jour de stats en temps réel
android.permissions = INTERNET, WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE, VIBRATE

# (int) API Android cible (33 est le standard requis par Google Play en 2024-2025)
android.api = 33

# (int) API Android minimum (Supporte les appareils depuis 2014-2015)
android.minapi = 21

# (str) Architectures Android supportées
# 'arm64-v8a' pour les téléphones modernes, 'armeabi-v7a' pour les plus anciens
android.archs = arm64-v8a, armeabi-v7a

# (bool) Autoriser la sauvegarde sur le cloud Google
android.allow_backup = True

# (str) Icône de l'application (doit être un PNG pour le système Android)
# icon.filename = %(source.dir)s/assets/icon.png

# (str) Image de chargement (Splash screen)
# presplash.filename = %(source.dir)s/assets/splash.png

[buildozer]

# (int) Niveau de log (2 est crucial pour voir les erreurs lors du build sur GitHub)
log_level = 2

# (str) Répertoire de travail de Buildozer
build_dir = ./.buildozer

# (bool) Affiche les avertissements si lancé en root
warn_on_root = 1

# (str) Chemin vers le SDK Android (laissé vide pour que Buildozer le télécharge seul)
android.sdk_path = 
