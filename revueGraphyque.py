import tkinter as tk
from tkinter import messagebox
import csv, os, re

FICHIER = "contacts.csv"

def charger_contacts():
    contacts = []
    if os.path.exists(FICHIER):
        with open(FICHIER, mode="r", newline="", encoding="utf-8") as f:
            lecteur = csv.DictReader(f)
            for ligne in lecteur:
                contacts.append(ligne)
    return contacts

def sauvegarder_contacts(contacts_list):
    with open(FICHIER, mode="w", newline="", encoding="utf-8") as f:
        champs = ["nom", "prenom", "num", "email"]
        writer = csv.DictWriter(f, fieldnames=champs)
        writer.writeheader()
        writer.writerows(contacts_list)

def rafraichir_listbox():
    listbox_contacts.delete(0, tk.END)
    for c in contacts:
        listbox_contacts.insert(tk.END, f"{c['nom']} {c['prenom']} - {c['num']} - {c['email']}")

def ajouter_contact():
    nom = entry_nom.get().strip()
    prenom = entry_prenom.get().strip()
    num = entry_num.get().strip()
    email = entry_email.get().strip()

    try:
        if not num.isdigit() or len(num) != 8:
            raise ValueError("Le numéro doit contenir exactement 8 chiffres.")
        pattern_email = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
        if not re.match(pattern_email, email):
            raise ValueError("Adresse email invalide.")

        contact = {"nom": nom, "prenom": prenom, "num": num, "email": email}
        contacts.append(contact)
        sauvegarder_contacts(contacts)
        rafraichir_listbox()
        messagebox.showinfo("Succès", f"Contact ajouté : {contact}")

        entry_nom.delete(0, tk.END)
        entry_prenom.delete(0, tk.END)
        entry_num.delete(0, tk.END)
        entry_email.delete(0, tk.END)
    except ValueError as ve:
        messagebox.showerror("Erreur", str(ve))
    except Exception as e:
        messagebox.showerror("Erreur inattendue", str(e))

def rechercher_contact():
    cle = entry_recherche.get().strip().lower()
    resultats = []
    for c in contacts:
        if (c["nom"].lower() == cle or
            c["prenom"].lower() == cle or
            c["num"] == cle or
            c["email"].lower() == cle):
            resultats.append(c)

    if resultats:
        texte = "\n".join([f"{c['nom']} {c['prenom']} - {c['num']} - {c['email']}" for c in resultats])
        messagebox.showinfo("Résultats", texte)
    else:
        messagebox.showwarning("Résultats", "Aucun contact trouvé.")

# Interface Tkinter
root = tk.Tk()
root.title("Gestionnaire de Contacts")
root.geometry("600x500")

# Couleur de fond personnalisée
root.configure(bg="#f0e5d8")  # beige clair

frame = tk.Frame(root, bg="#f0e5d8")
frame.pack(expand=True)

contacts = charger_contacts()

# Champs de saisie
tk.Label(frame, text="Nom", bg="#f0e5d8").pack(pady=5)
entry_nom = tk.Entry(frame, width=40)
entry_nom.pack()

tk.Label(frame, text="Prénom", bg="#f0e5d8").pack(pady=5)
entry_prenom = tk.Entry(frame, width=40)
entry_prenom.pack()

tk.Label(frame, text="Numéro (8 chiffres)", bg="#f0e5d8").pack(pady=5)
entry_num = tk.Entry(frame, width=40)
entry_num.pack()

tk.Label(frame, text="Email", bg="#f0e5d8").pack(pady=5)
entry_email = tk.Entry(frame, width=40)
entry_email.pack()

# Bouton ajouter (bleu)
btn_ajouter = tk.Button(frame, text="Ajouter Contact", command=ajouter_contact,
                        bg="blue", fg="white", activebackground="navy", activeforeground="white")
btn_ajouter.pack(pady=10)

# Recherche
tk.Label(frame, text="Rechercher (nom, prénom, numéro ou email)", bg="#f0e5d8").pack(pady=5)
entry_recherche = tk.Entry(frame, width=40)
entry_recherche.pack()

btn_rechercher = tk.Button(frame, text="Rechercher", command=rechercher_contact,
                           bg="blue", fg="white", activebackground="navy", activeforeground="white")
btn_rechercher.pack(pady=10)

# Liste des contacts
tk.Label(frame, text=" Liste des contacts enregistrés", bg="#f0e5d8").pack(pady=5)
listbox_contacts = tk.Listbox(frame, width=60, height=10)
listbox_contacts.pack(pady=10)

rafraichir_listbox()

root.mainloop()
