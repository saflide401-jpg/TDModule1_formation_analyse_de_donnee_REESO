import tkinter as tk
from tkinter import messagebox
import csv, os

FICHIER = "contacts.csv"
contacts = []

# Charger les contacts
def charger_contacts():
    if os.path.exists(FICHIER):
        with open(FICHIER, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                contacts.append(row)

# Sauvegarder les contacts
def sauvegarder_contacts():
    try:
        with open(FICHIER, "w", newline="", encoding="utf-8") as f:
            champs = ["nom", "prenom", "num", "email"]
            writer = csv.DictWriter(f, fieldnames=champs)
            writer.writeheader()
            writer.writerows(contacts)
    except Exception as e:
        messagebox.showerror("Erreur", f"Sauvegarde impossible : {e}")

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

# Afficher tous les contacts
def afficher_contacts():
    listbox.delete(0, tk.END)
    for c in contacts:
        listbox.insert(tk.END, f"{c['nom']} {c['prenom']} - {c['num']} - {c['email']}")

# Rechercher un contact
def rechercher_contact():
    recherche = entry_nom.get()
    trouve = [c for c in contacts if c["nom"].lower() == recherche.lower()]
    listbox.delete(0, tk.END)
    if trouve:
        for c in trouve:
            listbox.insert(tk.END, f"{c['nom']} {c['prenom']} - {c['num']} - {c['email']}")
    else:
        messagebox.showinfo("Résultat", "Aucun contact trouvé.")

# Supprimer un contact
def supprimer_contact():
    selection = listbox.curselection()
    if selection:
        index = selection[0]
        contacts.pop(index)
        sauvegarder_contacts()
        afficher_contacts()
        messagebox.showinfo("Succès", "Contact supprimé.")
    else:
        messagebox.showwarning("Erreur", "Veuillez sélectionner un contact.")

# Interface graphique
root = tk.Tk()
root.title("Gestionnaire de Contacts")

tk.Label(root, text="Nom").grid(row=0, column=0)
entry_nom = tk.Entry(root)
entry_nom.grid(row=0, column=1)

tk.Label(root, text="Prénom").grid(row=1, column=0)
entry_prenom = tk.Entry(root)
entry_prenom.grid(row=1, column=1)

tk.Label(root, text="Numéro").grid(row=2, column=0)
entry_num = tk.Entry(root)
entry_num.grid(row=2, column=1)

tk.Label(root, text="Email").grid(row=3, column=0)
entry_email = tk.Entry(root)
entry_email.grid(row=3, column=1)

tk.Button(root, text="Ajouter", command=ajouter_contact).grid(row=4, column=0)
tk.Button(root, text="Rechercher", command=rechercher_contact).grid(row=4, column=1)
tk.Button(root, text="Supprimer", command=supprimer_contact).grid(row=4, column=2)

listbox = tk.Listbox(root, width=60)
listbox.grid(row=5, column=0, columnspan=3)

charger_contacts()
afficher_contacts()

root.mainloop()
