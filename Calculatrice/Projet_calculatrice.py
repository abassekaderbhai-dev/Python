
from tkinter import Tk, Button, Frame, Label, StringVar


def action(val):

    nb = display.get()

    if nb == "Erreur":
        nb = "0"

    # Réinitialiser l'écran
    if val == "C":
        nb = "0"

    # Effacer le dernier caractère
    elif val == "⌫":
        nb = nb[:-1]

        if nb == "":
            nb = "0"

    # Ajouter un chiffre
    elif val.isdigit():
        if nb == "0":
            nb = val
        elif nb[-1] == ")":
            nb += "x" + val
        else:
            nb += val

    # Ajouter un opérateur
    elif val in ["+", "-", "x", "÷"]:
        if nb == "0" and val == "-":
            nb = "-"
        elif nb[-1] not in ["+", "-", "x", "÷", "(", "."]:
            nb += val
        elif val == "-" and nb[-1] == "(":
            nb += "-"

    # Ajouter un nombre décimal
    elif val == ".":
        nombre = ""
        i = len(nb) - 1

        while i >= 0 and nb[i] not in ["+", "-", "x", "÷", "(", ")"]:
            nombre = nb[i] + nombre
            i -= 1

        if "." not in nombre:
            if nb[-1] in ["+", "-", "x", "÷", "("]:
                nb += "0."
            elif nb[-1] == ")":
                nb += "x0."
            else:
                nb += "."

    # Ajouter une parenthèse ouvrante
    elif val == "(":
        if nb == "0":
            nb = "("
        elif nb[-1] in ["+", "-", "x", "÷", "("]:
            nb += "("
        else:
            nb += "x("

    # Ajouter une parenthèse fermante
    elif val == ")":
        if nb.count("(") > nb.count(")"):
            if nb[-1] not in ["+", "-", "x", "÷", "(", "."]:
                nb += ")"

    # Changer le signe du dernier nombre
    elif val == "±":
        debut = len(nb)

        while debut > 0 and nb[debut - 1] in "0123456789.":
            debut -= 1

        if debut < len(nb):
            if debut > 0 and nb[debut - 1] == "-":
                if debut == 1 or nb[debut - 2] in ["+", "-", "x", "÷", "("]:
                    nb = nb[:debut - 1] + nb[debut:]
                else:
                    nb = nb[:debut] + "-" + nb[debut:]
            else:
                nb = nb[:debut] + "-" + nb[debut:]

    # Calculer le résultat
    elif val == "=":
        if nb[-1] not in ["+", "-", "x", "÷", "(", "."]:

            if nb.count("(") == nb.count(")"):

                expression = nb.replace("x", "*")
                expression = expression.replace("÷", "/")

                caracteres = "0123456789+-*/.()"

                if all(c in caracteres for c in expression):

                    try:
                        resultat = eval(expression, {"__builtins__": {}})

                        if isinstance(resultat, float):
                            resultat = round(resultat, 4)

                        nb = str(resultat)

                    except (ZeroDivisionError, SyntaxError):
                        nb = "Erreur"

    display.set(nb)


# Création des boutons
def bouton(val):

    couleur = "#252A34"

    if val == "C":
        couleur = "#E94560"

    elif val in ["+", "-", "x", "÷", "=", "⌫"]:
        couleur = "#FF9F43"

    elif val in ["(", ")", "±"]:
        couleur = "#414A5A"

    return Button(
        frame_boutons,
        text=val,
        width=4,
        height=2,
        font=("Arial", 16, "bold"),
        bg=couleur,
        fg="white",
        activebackground="#64748B",
        activeforeground="white",
        relief="flat",
        bd=0,
        command=lambda: action(val)
    )


# Création de la fenêtre
fenetre = Tk()
fenetre.title("Calculatrice")
fenetre.geometry("360x480")
fenetre.resizable(False, False)
fenetre.configure(bg="#171A21")


# Affichage
display = StringVar()
display.set("0")

frame_ecran = Frame(fenetre, bg="#171A21")
frame_ecran.pack(fill="both", expand=True, padx=15, pady=20)

ecran = Label(
    frame_ecran,
    textvariable=display,
    font=("Arial", 30, "bold"),
    bg="#171A21",
    fg="white",
    anchor="e",
    padx=10
)

ecran.pack(fill="both", expand=True)


# Boutons
frame_boutons = Frame(fenetre, bg="#171A21")
frame_boutons.pack(padx=10, pady=10)

boutons = [
    "C", "(", ")", "⌫",
    "7", "8", "9", "÷",
    "4", "5", "6", "x",
    "1", "2", "3", "-",
    "±", "0", ".", "+",
    "="
]

i = 0
ligne = 0
colonne = 0

while i < len(boutons):

    if colonne == 4:
        colonne = 0
        ligne += 1

    if boutons[i] == "=":
        bouton(boutons[i]).grid(
            column=0,
            row=ligne,
            columnspan=4,
            padx=4,
            pady=4,
            sticky="nsew"
        )
    else:
        bouton(boutons[i]).grid(
            column=colonne,
            row=ligne,
            padx=4,
            pady=4,
            sticky="nsew"
        )

    colonne += 1
    i += 1


# Adapter la taille des boutons
for i in range(4):
    frame_boutons.columnconfigure(i, weight=1)


fenetre.mainloop()
