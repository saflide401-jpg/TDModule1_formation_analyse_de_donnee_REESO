import tkinter as tk
fenetre = tk.Tk() 



#import tkinter as tk
from tkinter import messagebox

import csv, os
#import  os
FICHIER = "contacts.csv"


#charger dans un fichier csv
contacts=[]
def charger_contacts():
    contacts = []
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


# Ajouter un contact
def ajouter_contact():
    try:
        nom = entry_nom.get()
        prenom = entry_prenom.get()
        num = entry_num.get()
        email = entry_email.get()
        if nom and prenom and num and email:
            contacts.append({"nom": nom, "prenom": prenom, "num": num, "email": email})
            sauvegarder_contacts()
            messagebox.showinfo("Succès", "Contact ajouté avec succès !")
            afficher_contacts()
        else:
            messagebox.showwarning("Erreur", "Veuillez remplir tous les champs.")
    except Exception as e:
        messagebox.showerror("Erreur", f"Ajout impossible : {e}")


   #Fonction pour rechercher un contact
def recherchercontact(nom_recherche, contacts_list):
  for contact in contacts_list:
    try:
      if contact["nom"].lower() == nom_recherche.lower():
        return contact
    except (KeyError, AttributeError, TypeError) as e:
      print(f" Avertissement: Contact malformé ignoré (Erreur: {e}, Contact: {contact})")
      continue # Ignorer ce contact malformé et passer au suivant
  return None

nom_a_rechercher = input("Entrer le nom du contact à rechercher : ")
contact_recherche = recherchercontact(nom_a_rechercher, contacts)

if contact_recherche:
  print("Contact trouvé :", contact_recherche)
else:
  print("Contact non trouvé.")


#FONCTION supprimer contact
def supprimer_contact(nom_a_supprimer, contacts_list):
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

#INTERFACE GRAPHIQUE
fenetre.title("Gestionnaire de Contacts")
fenetre.geometry("400x400")
tk.Label(fenetre, text="Nom").grid(row=0, column=0)  

#zone de saisie du nom
entry_nom = tk.Entry(fenetre)  
entry_nom.grid(row=0, column=1) 

#zone de saisie d0u prenom
tk.Label(fenetre, text="Prénom").grid(row=6, column=0)
entry_prenom = tk.Entry(fenetre)
entry_prenom.grid(row=6, column=1)


# numero
tk.Label(fenetre, text="Numéro").grid(row=12, column=0)
entry_num = tk.Entry(fenetre)
entry_num.grid(row=12, column=1)

tk.Label(fenetre, text="Email").grid(row=24, column=0)
entry_email = tk.Entry(fenetre)
entry_email.grid(row=24, column=1)

tk.Button(fenetre, text="Ajouter", command="ajouter_contact").grid(row=30, column=4)
tk.Button(fenetre, text="Rechercher", command="rechercher_contact").grid(row=30, column=5)
tk.Button(fenetre, text="Supprimer", command="supprimer_contact").grid(row=30, column=6)

#liste deroulante affichant les contacts enregistre
listbox = tk.Listbox(fenetre, width=60)
listbox.grid(row=35, column=0, columnspan=3)



fenetre.mainloop()