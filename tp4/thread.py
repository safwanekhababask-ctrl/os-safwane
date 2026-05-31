import threading
import time

# --- Configuration ---
NUM_THREADS = 4
ITERATIONS = 1000000
counter = 0
counter_lock = threading.Lock()

def unsynchronized_worker():
    """Tâche sans protection : provoque une Race Condition."""
    global counter
    for _ in range(ITERATIONS):
        # Opération non-atomique (Lecture -> Modification -> Écriture)
        temp = counter
        counter = temp + 1

def synchronized_worker():
    """Tâche protégée par Mutex : garantit l'atomicité."""
    global counter
    for _ in range(ITERATIONS):
        with counter_lock:
            temp = counter
            counter = temp + 1

def run_experiment(worker_func, title):
    """Fonction utilitaire pour exécuter et afficher les résultats."""
    global counter
    counter = 0
    threads = []
    
    print(f"\n[>>>] {title}")
    start_time = time.time()
    
    # Création et démarrage
    for i in range(NUM_THREADS):
        t = threading.Thread(target=worker_func, name=f"Thread-{i+1}")
        threads.append(t)
        t.start()
        
    for t in threads:
        t.join()
        
    end_time = time.time()
    
    # Calcul des résultats
    expected = NUM_THREADS * ITERATIONS
    duration = end_time - start_time
    
    # Affichage formaté
    print(f"{'Résultat Attendu':<20} : {expected:,}")
    print(f"{'Résultat Réel':<20} : {counter:,}")
    print(f"{'Différence':<20} : {expected - counter:,}")
    print(f"{'Temps écoulé':<20} : {duration:.4f} secondes")
    
    status = "SUCCESS" if counter == expected else "FAILED (Race Condition Detected)"
    print(f"{'Statut':<20} : {status}")

if __name__ == "__main__":
    print("=" * 60)
    print("      ASSIGNMENT 4 : THREADS & SYNCHRONIZATION")
    print("=" * 60)
    
    # Exécution des deux scénarios
    run_experiment(unsynchronized_worker, "Partie 1 : Exécution sans synchronisation")
    print("-" * 60)
    run_experiment(synchronized_worker, "Partie 2 : Exécution avec Mutex/Lock")
    print("=" * 60)
