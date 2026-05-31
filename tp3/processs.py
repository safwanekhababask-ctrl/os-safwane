import multiprocessing
import os

def child_worker(conn):
    """Fonction exécutée par le processus enfant."""
    child_pid = os.getpid()
    
    # Bonne pratique : fermer l'extrémité non utilisée si besoin, 
    # ici on utilise 'conn' pour recevoir et envoyer.
    try:
        # Réception des données
        message = conn.recv()
        print(f"[Child - PID {child_pid}] Reçu : '{message}'")
        
        # Transformation
        transformed = message.upper()[::-1]
        print(f"[Child - PID {child_pid}] Transformation effectuée.")
        
        # Envoi de la réponse
        conn.send(transformed)
    except EOFError:
        print(f"[Child - PID {child_pid}] Erreur : Pipe fermée prématurément.")
    finally:
        conn.close()

if __name__ == "__main__":
    parent_pid = os.getpid()
    
    # 1. Établissement du canal IPC (Pipe anonyme)
    parent_conn, child_conn = multiprocessing.Pipe()
    
    secret_message = "Operating Systems 2026"
    
    # 2. Création du processus enfant
    process = multiprocessing.Process(target=child_worker, args=(child_conn,))
    
    print(f"[Parent - PID {parent_pid}] Démarrage du processus enfant...")
    process.start()
    
    # Important : Le parent ferme l'extrémité qui appartient à l'enfant
    child_conn.close()
    
    print(f"[Parent - PID {parent_pid}] Envoi du message : '{secret_message}'")
    parent_conn.send(secret_message)
    
    # 3. Réception bloquante (le parent attend la réponse)
    response = parent_conn.recv()
    
    print(f"[Parent - PID {parent_pid}] Réponse reçue : '{response}'")
    
    # 4. Synchronisation et nettoyage
    parent_conn.close()
    process.join()
    print(f"[Parent - PID {parent_pid}] Processus enfant terminé. Fin du programme.")
