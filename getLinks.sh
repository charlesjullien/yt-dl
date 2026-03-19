#!/usr/bin/env bash

PLAYLIST_URL="$1"

if [ -z "$PLAYLIST_URL" ]; then
    echo "Usage: $0 <playlist_url>"
    exit 1
fi

# Vérifier présence de yt-dlp
if ! command -v yt-dlp >/dev/null 2>&1; then
    echo "yt-dlp non trouvé. Installation..."
    sudo curl -L https://github.com/yt-dlp/yt-dlp/releases/latest/download/yt-dlp \
        -o /usr/local/bin/yt-dlp
    sudo chmod a+rx /usr/local/bin/yt-dlp
fi

# Déterminer le chemin de yt-dlp
YTDLP_PATH=$(which yt-dlp)

echo "yt-dlp trouvé ici : $YTDLP_PATH"

# Mise à jour selon la méthode d'installation
if [[ "$YTDLP_PATH" == "/usr/local/bin/yt-dlp" ]]; then
    echo "Mise à jour via auto-updater..."
    yt-dlp -U
elif [[ "$YTDLP_PATH" == "/usr/bin/yt-dlp" ]]; then
    echo "Mise à jour via apt..."
    sudo apt update
    sudo apt install --only-upgrade -y yt-dlp
else
    echo "Méthode inconnue, tentative auto-update..."
    yt-dlp -U
fi

# Récupérer le titre de la playlist
PLAYLIST_NAME=$(yt-dlp --flat-playlist --print "%(playlist_title)s" "$PLAYLIST_URL" | head -n 1)

# Nettoyer le nom du fichier
SAFE_NAME=$(echo "$PLAYLIST_NAME" | tr '/\\:*?"<>|' '_' )

OUTPUT_FILE="${SAFE_NAME}.txt"

# Extraire les URLs
yt-dlp --flat-playlist --print "%(webpage_url)s" "$PLAYLIST_URL" > "$OUTPUT_FILE"

echo "✅ Playlist exportée vers : $OUTPUT_FILE"

python3 download_youtube_mp3.py --titre "${SAFE_NAME}" --input "${OUTPUT_FILE}"

