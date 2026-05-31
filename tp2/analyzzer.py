import os
import sys
import stat

# Constantes de mise en forme pour le tableau
DIVIDER = "=" * 60
HEADER = f"{'File Name':<30} | {'Size (Bytes)':<12} | {'Permissions':<12}"

def get_file_metadata(file_path):
    """Récupère les métadonnées d'un fichier."""
    file_stats = os.stat(file_path)
    size = file_stats.st_size
    permissions = stat.filemode(file_stats.st_mode)
    return size, permissions

def analyze_directory(dir_path):
    # Validation du chemin
    if not os.path.isdir(dir_path):
        print(f"Error: '{dir_path}' n'est pas un répertoire valide.")
        return

    print(DIVIDER)
    print(f"  ANALYZING DIRECTORY: {os.path.abspath(dir_path)}")
    print(DIVIDER)
    print(HEADER)
    print("-" * 60)

    try:
        # OS System Call: List all items in the directory
        items = os.listdir(dir_path)
        
        if not items:
            print("Le répertoire est vide.")
            return

        for item in items:
            full_path = os.path.join(dir_path, item)
            
            # On ne traite que les fichiers
            if os.path.isfile(full_path):
                size, perms = get_file_metadata(full_path)
                print(f"{item:<30} | {size:<12} | {perms:<12}")
                
    except PermissionError:
        print("Error: Permission refusée pour lire ce répertoire.")
    except Exception as e:
        print(f"Une erreur inattendue est survenue : {e}")

    print(DIVIDER)

if __name__ == "__main__":
    # Gestion des arguments en ligne de commande
    target_directory = sys.argv[1] if len(sys.argv) > 1 else "."
    
    # Si l'utilisateur n'a pas passé d'argument, demander via input
    if len(sys.argv) == 1:
        user_input = input("Entrez le chemin du répertoire à analyser (ou '.' pour le courant) : ").strip()
        if user_input:
            target_directory = user_input

    analyze_directory(target_directory)
