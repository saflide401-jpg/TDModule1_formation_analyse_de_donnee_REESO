import tkinter as tk
from tkinter import messagebox
import csv, os, re

FICHIER = "contacts.csv"

class ContactManager:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestionnaire de Contacts")
        self.root.geometry("600x500")
        self.root.configure(bg="#f0e5d8")  # couleur de fond

        # Charger les contacts existants
        self.contacts = self.charger_contacts()

        # Créer l'interface
        self.creer_interface()

    # --- Gestion des contacts ---
    def charger_contacts(self):
        contacts = []
        if os.path.exists(FICHIER):
            with open(FICHIER, mode="r", newline="", encoding="utf-8") as f:
                lecteur = csv.DictReader(f)
                for ligne in lecteur:
                    contacts.append(ligne)
        return contacts

    def sauvegarder_contacts(self):
        with open(FICHIER, mode="w", newline="", encoding="utf-8") as f:
            champs = ["nom", "prenom", "num", "email"]
            writer = csv.DictWriter(f, fieldnames=champs)
            writer.writeheader()
            writer.writerows(self.contacts)

    def ajouter_contact(self):
        nom = self.entry_nom.get().strip()
        prenom = self.entry_prenom.get().strip()
        num = self.entry_num.get().strip()
        email = self.entry_email.get().strip()

        try:
            if not num.isdigit() or len(num) != 8:
                raise ValueError("Le numéro doit contenir exactement 8 chiffres.")
            pattern_email = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
            if not re.match(pattern_email, email):
                raise ValueError("Adresse email invalide.")

            contact = {"nom": nom, "prenom": prenom, "num": num, "email": email}
            self.contacts.append(contact)
            self.sauvegarder_contacts()
            self.rafraichir_listbox()
            messagebox.showinfo("Succès", f"Contact ajouté : {contact}")

            # Nettoyer les champs
            self.entry_nom.delete(0, tk.END)
            self.entry_prenom.delete(0, tk.END)
            self.entry_num.delete(0, tk.END)
            self.entry_email.delete(0, tk.END)
        except ValueError as ve:
            messagebox.showerror("Erreur", str(ve))
        except Exception as e:
            messagebox.showerror("Erreur inattendue", str(e))

    def rechercher_contact(self):
        cle = self.entry_recherche.get().strip().lower()
        resultats = []
        for c in self.contacts:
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

    def rafraichir_listbox(self):
        self.listbox_contacts.delete(0, tk.END)
        for c in self.contacts:
            self.listbox_contacts.insert(tk.END, f"{c['nom']} {c['prenom']} - {c['num']} - {c['email']}")

    # --- Interface graphique ---
    def creer_interface(self):
        frame = tk.Frame(self.root, bg="#f0e5d8")
        frame.pack(expand=True)

        tk.Label(frame, text="Nom", bg="#f0e5d8").pack(pady=5)
        self.entry_nom = tk.Entry(frame, width=40)
        self.entry_nom.pack()

        tk.Label(frame, text="Prénom", bg="#f0e5d8").pack(pady=5)
        self.entry_prenom = tk.Entry(frame, width=40)
        self.entry_prenom.pack()

        tk.Label(frame, text="Numéro (8 chiffres)", bg="#f0e5d8").pack(pady=5)
        self.entry_num = tk.Entry(frame, width=40)
        self.entry_num.pack()

        tk.Label(frame, text="Email", bg="#f0e5d8").pack(pady=5)
        self.entry_email = tk.Entry(frame, width=40)
        self.entry_email.pack()

        btn_ajouter = tk.Button(frame, text="Ajouter Contact", command=self.ajouter_contact,
                                bg="blue", fg="white", activebackground="navy", activeforeground="white")
        btn_ajouter.pack(pady=10)

        tk.Label(frame, text="Rechercher (nom, prénom, numéro ou email)", bg="#f0e5d8").pack(pady=5)
        self.entry_recherche = tk.Entry(frame, width=40)
        self.entry_recherche.pack()

        btn_rechercher = tk.Button(frame, text="Rechercher", command=self.rechercher_contact,
                                   bg="blue", fg="white", activebackground="navy", activeforeground="white")
        btn_rechercher.pack(pady=10)

        tk.Label(frame, text="📋 Liste des contacts enregistrés", bg="#f0e5d8").pack(pady=5)
        self.listbox_contacts = tk.Listbox(frame, width=60, height=10)
        self.listbox_contacts.pack(pady=10)

        self.rafraichir_listbox()


# --- Point d'entrée ---
if __name__ == "__main__":
    root = tk.Tk()
    app = ContactManager(root)
    root.mainloop()
