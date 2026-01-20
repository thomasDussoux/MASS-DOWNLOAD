import os
import sys
import subprocess

# -----------------------------
# Utils
# -----------------------------

def run_yt_dlp(args):
    cmd = [sys.executable, "-m", "yt_dlp"] + args
    subprocess.run(cmd, check=True)

def resolve_output_base(base_path, folder_name):
    """Retourne le dossier final où mettre les fichiers"""
    if folder_name:
        output_base = os.path.join(base_path, folder_name)
        os.makedirs(output_base, exist_ok=True)
    else:
        output_base = base_path
    return output_base

# -----------------------------
# Download logic
# -----------------------------

def download_video(url, output_base, mode):
    output = os.path.join(output_base, "%(title)s.%(ext)s")

    if mode == "MP4":
        run_yt_dlp([
            "-f", "bv*+ba/b",
            "--merge-output-format", "mp4",
            "-o", output,
            "--no-playlist",
            url
        ])

    elif mode == "MP3":
        run_yt_dlp([
            "-x",
            "--audio-format", "mp3",
            "-o", output,
            "--no-playlist",
            url
        ])

    print(f"✅ Téléchargement {mode} terminé")

def download_playlist(url, output_base, mode):
    output = os.path.join(output_base, "%(playlist_index)s - %(title)s.%(ext)s")

    if mode == "MP4":
        run_yt_dlp([
            "-f", "bv*+ba/b",
            "--merge-output-format", "mp4",
            "-o", output,
            url
        ])
    elif mode == "MP3":
        run_yt_dlp([
            "-x",
            "--audio-format", "mp3",
            "-o", output,
            url
        ])

    print(f"✅ Playlist {mode} terminée")

# -----------------------------
# Main
# -----------------------------

def main():
    base_path = input("Chemin de travail : ").strip()
    base_path = os.path.join(base_path, "MASS_DOWNLOAD")
    os.makedirs(base_path, exist_ok=True)

    folder_name = input("Nom du dossier de sortie (laisser vide pour aucun) : ").strip()
    output_base = resolve_output_base(base_path, folder_name)

    choice_type = input("1 = Vidéo | 2 = Playlist : ").strip()
    choice_format = input("1 = MP4 | 2 = MP3 : ").strip()

    # Mapping sécurisé
    type_map = {"1": "video", "2": "playlist"}
    format_map = {"1": "MP4", "2": "MP3"}

    if choice_type not in type_map or choice_format not in format_map:
        print("❌ Choix invalide")
        return

    mode = format_map[choice_format]

    if type_map[choice_type] == "video":
        url = input("URL vidéo : ").strip()
        download_video(url, output_base, mode)

    else:
        url = input("URL playlist : ").strip()
        download_playlist(url, output_base, mode)

if __name__ == "__main__":
    main()


# -----------------------------
#  *********************
#  * MASS DOWNLOAD     *
#  *                BY *
#  *    TMS            *
#  *********************
# -----------------------------