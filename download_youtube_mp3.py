#!/usr/bin/env python3
import os
import argparse
import subprocess

def main():
    # Parser des arguments CLI
    parser = argparse.ArgumentParser(description="Télécharge l'audio YouTube depuis un fichier txt.")
    parser.add_argument("--input", "-i", default="youtube.txt", 
                    help="Fichier contenant les liens (défaut: youtube.txt)")
    parser.add_argument("--titre", "-t", required=True,
                       help="Titre pour nommer le dossier")
    args = parser.parse_args()

    # Nettoie le titre pour nom de dossier
    safe_title = "".join(c for c in args.titre if c.isalnum() or c in (' ', '-', '_')).rstrip()
    output_dir = os.path.join(os.getcwd(), safe_title)
    if os.path.exists(output_dir) and os.path.isfile(output_dir):
        print(f"❌ '{output_dir}' est un fichier, pas un dossier. Renomme-le d'abord.")
        return
    os.makedirs(output_dir, exist_ok=True)

    if not os.path.isfile(args.input):
        print(f"Fichier {args.txt_file} introuvable.")
        return

    with open(args.input, "r", encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip()]

    if not urls:
        print("Aucun lien valide.")
        return

    print(f"Téléchargement vers : {output_dir}")

    # Commande yt-dlp pour chaque URL (stable et anti-erreurs)
    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] {url}")
        cmd = [
            "yt-dlp",
            "-f", "bestaudio/best[acodec=opus]/bestaudio/best",
            "--extract-audio", "--audio-format", "mp3",
            "--audio-quality", "192K",
            "--output", os.path.join(output_dir, "%(title)s.%(ext)s"),
            "--restrict-filenames",
            "--no-playlist",
            "--ignore-errors",
            url
        ]
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Erreur (continu): {result.stderr[:200]}...")

    print("Terminé !")

if __name__ == "__main__":
    main()
