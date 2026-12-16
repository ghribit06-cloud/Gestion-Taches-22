
taches = []

def afficher_taches():
    print("\n--- LISTE DES TÂCHES ---")
    if len(taches) == 0:
        print("Aucune tâche pour le moment.")
    else:
        for i, tache in enumerate(taches, start=1):
            print(f"{i}. {tache['titre']} [{tache['etat']}]")

def ajouter_tache():
    titre = input("Entrez le titre de la nouvelle tâche : ")
    if titre.strip() != "":
        taches.append({"titre": titre, "etat": "À faire"})
        print("Tâche ajoutée avec succès !")
    else:
        print("Le titre ne peut pas être vide.")

def rechercher_tache():
    mot_cle = input("Entrez un mot-clé à rechercher : ").lower()
    trouve = False
    print("\n--- RÉSULTATS DE RECHERCHE ---")
    for i, tache in enumerate(taches, start=1):
        if mot_cle in tache["titre"].lower():
            print(f"{i}. {tache['titre']} [{tache['etat']}]")
            trouve = True
    if not trouve:
        print("Aucune tâche trouvée avec ce mot-clé.")



def modifier_tache():
    afficher_taches()
    if len(taches) == 0:
        return
    try:
        num = int(input("Entrez le numéro de la tâche à modifier : "))
        if 1 <= num <= len(taches):
            nouveau_titre = input("Entrez le nouveau titre : ")
            if nouveau_titre.strip() != "":
                taches[num - 1]["titre"] = nouveau_titre
                print("Tâche modifiée avec succès !")
            else:
                print("Le titre ne peut pas être vide.")
        else:
            print("Erreur : Ce numéro de tâche n'existe pas.")
    except ValueError:
        print("Erreur : Veuillez entrer un numéro valide.")

def supprimer_tache():
    afficher_taches()
    if len(taches) == 0:
        return
    try:
        num = int(input("Entrez le numéro de la tâche à supprimer : "))
        if 1 <= num <= len(taches):
            confirmation = input(f"Voulez-vous vraiment supprimer '{taches[num - 1]['titre']}' ? (o/n) : ").lower()
            if confirmation == "o" or confirmation == "oui":
                taches.pop(num - 1)
                print("Tâche supprimée avec succès !")
            else:
                print("Suppression annulée.")
        else:
            print("Erreur : Ce numéro de tâche n'existe pas.")
    except ValueError:
        print("Erreur : Veuillez entrer un numéro valide.")

def marquer_terminee():
    afficher_taches()
    if len(taches) == 0:
        return
    try:
        num = int(input("Entrez le numéro de la tâche terminée : "))
        if 1 <= num <= len(taches):
            taches[num - 1]["etat"] = "Terminée"
            print("Tâche marquée comme Terminée !")
        else:
            print("Erreur : Ce numéro de tâche n'existe pas.")
    except ValueError:
        print("Erreur : Veuillez entrer un numéro valide.")


while True:
    print("\n========= MENU V2 =========")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer une tâche comme terminée")
    print("7. Quitter")
    
    choix = input("Votre choix (1-7) : ")
    
    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        rechercher_tache()
    elif choix == "4":
        modifier_tache()
    elif choix == "5":
        supprimer_tache()
    elif choix == "6":
        marquer_terminee()
    elif choix == "7":
        print("Au revoir !")
        break
    else:
        print("Choix invalide, veuillez saisir un nombre entre 1 et 7.")
