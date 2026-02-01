import csv, os
import re
#import  os

contacts = []
FICHIER = "contacts.csv"


#charger dans un fichier csv
def charger_contacts():
    
    try:
        if os.path.exists(FICHIER):
            with open(FICHIER, mode="r", newline="", encoding="utf-8") as f:
                lecteur = csv.DictReader(f)
                for ligne in lecteur:
                    contacts.append(ligne)
    except Exception as e:
        print(" Erreur lors du chargement des contacts :", e)
    return contacts


  #sauvegarder automatiquement dans un fichier csv
def sauvegarder_contacts(contacts_list):
    try:
        with open(FICHIER, mode="w", newline="", encoding="utf-8") as f:
            champs = ["nom", "prenom", "num", "email"]
            writer = csv.DictWriter(f, fieldnames=champs)
            writer.writeheader()
            writer.writerows(contacts_list)
    except Exception as e:
        print(" Erreur lors de la sauvegarde des contacts :", e)


# Point d'entrée
#if __name__ == "__main__":
   # liste_contacts = ajouter_contacts()
   # print("\n Liste  des contacts :", liste_contacts)
    #sauvegarder_contacts(liste_contacts)

def ajouter_contacts():
    contacts = charger_contacts() #chargement de contact existant dans le fichier
    ajouter = True

    while ajouter:
        try:
            choix = input("Voulez-vous ajouter un contact ? (o/n) : ").strip().lower()
            if choix != "o":
                print("Fin de l'ajout des contacts.")
                break

            # Saisie du nom et prénom
            nom = input("Entrer le nom: ").strip()
            prenom = input("Entrer le prénom: ").strip()

            # Vérification du numéro (8 chiffres)
            num = input("Entrer le numéro (8 chiffres): ").strip()
            if not num.isdigit() or len(num) != 8:
                raise ValueError("Le numéro doit contenir exactement 8 chiffres.")

            # Vérification de l'email avec regex
            email = input("Entrer votre email: ").strip()
            pattern_email = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
            if not re.match(pattern_email, email):
                raise ValueError("Adresse email invalide.")

            # Création du contact
            contact = {
                "nom": nom,
                "prenom": prenom,
                "num": num,
                "email": email
            }
            contacts.append(contact)
            print("✅ Contact ajouté avec succès :", contact)

        except ValueError as ve:
            print(" Erreur :", ve)
        except Exception as e:
            print("Erreur inattendue :", e)

    return contacts


# Point d'entrée
if __name__ == "__main__":
    liste_contacts = ajouter_contacts()
    #print("\n Liste  des contacts :", liste_contacts)



def rechercher_contact(cle_recherche, contacts_list):
    """
    Recherche un contact par nom, prénom, numéro ou email.
    Retourne une liste de résultats correspondants (recherche partielle pour les chaînes).
    """
    resultats = []
    cle_recherche_lower = str(cle_recherche).lower()

    for contact in contacts_list:
        try:
            # Recherche partielle pour nom, prénom, email
            if (cle_recherche_lower in contact.get("nom", "").lower() or
                cle_recherche_lower in contact.get("prenom", "").lower() or
                cle_recherche_lower in contact.get("email", "").lower()):
                resultats.append(contact)
            # Recherche exacte pour le numéro
            elif str(cle_recherche) == str(contact.get("num", "")):
                resultats.append(contact)
        except (KeyError, AttributeError, TypeError) as e:
            print(f"⚠️ Contact malformé ignoré (Erreur: {e}, Contact: {contact})")
            continue
    return resultats

nom_a_rechercher = input("Entrer le nom, prénom, numéro ou email du contact à rechercher : ")
contacts_trouves = rechercher_contact(nom_a_rechercher, liste_contacts)

if contacts_trouves:
    print(f"🔎 {len(contacts_trouves)} contact(s) trouvé(s) :")
    for c in contacts_trouves:
        print(f"- Nom: {c['nom']}, Prénom: {c['prenom']}, Numéro: {c['num']}, Email: {c['email']}")
else:
    print(" Aucun contact correspondant trouvé.")


# Fonction pour supprimer un contact




contacts_list = charger_contacts()
def supprimer_contact(nom_a_supprimer,contacts_list):
    try:
        for contact in contacts_list:
            if contact["nom"].lower() == nom_a_supprimer.lower():
                contacts_list.remove(contact)
                print(f" Contact '{nom_a_supprimer}' supprimé avec succès.")
                return
        print(" Contact introuvable.")
    except Exception as e:
        print(" Erreur lors de la suppression :", e)

nom_a_supprimer = input("Entrer le nom du contact à supprimer : ")
supprimer_contact(nom_a_supprimer, contacts)


# Fonction pour afficher tous les contacts
def afficher_contacts(contacts_list):
   if not contacts_list:
     print(" Aucun contact enregistré.")
   else:
     print("Liste des contacts :")
     for i, contact in enumerate(contacts_list, start=1):
         print(f"{i}. Nom: {contact['nom']}, Prénom: {contact['prenom']}, Numéro: {contact['num']}, Email: {contact['email']}")

# Appel de la fonction pour afficher les contacts existants
afficher_tous = input("Voulez-vous afficher tous les contacts ? (OUI/NON): ").upper()
if afficher_tous == "OUI":
   afficher_contacts(contacts)
