from tkinter import *
import keyboard
import requests
import json
from time import sleep

root = Tk()
root.attributes("-fullscreen", True)     # plein écran
root.configure(bg="black")               # fond noir
root.attributes("-topmost", True)

pi_file = 'pi.txt'
config_file = 'config.json'
user_input = ''
win = False

class Config:
    def __init__(self):
        try :
            with open(config_file, "r", encoding="utf-8") as f:
                self.config = json.load(f)

                cles = self.config.keys()

                for cle in cles :
                    setattr(self, cle, self.config.get(cle))
        except FileNotFoundError :
            with open(config_file, 'w', encoding='utf-8') as f:
                json.dump({'score':0}, f, ensure_ascii=False, indent=4)
                setattr(self, "score", 0)

    def updtadeConfig(self, key, value) :
        self.key = value
        self.config[key] = value
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, ensure_ascii=False, indent=4)


config = Config()

def get_pi(n_terms: int) -> tuple:
    # Lire les X premières décimals de pi
    with open(pi_file, "r", encoding="utf-8") as f:
        return f.read(n_terms)

def get_next_term(pos: int) -> tuple:
    # Lire la Xe décimal de pi
    with open(pi_file, "r", encoding="utf-8") as f:
        f.seek(pos-1)
        return f.read(1)

def show(text="", color="red", color_pi=False) :
    Result.config(text=text, fg=color)
    if color_pi :
        pi_input.config(fg=color)
    else :
        pi_input.config(fg='white')


def valider(*event) :

    if not user_input == get_pi(len(user_input)) :
        show("Tu t'es trompé", color_pi=True)
    else :
        nb_trouve = config.score - len(user_input)
        message = f'Il reste {nb_trouve} décimale{'s' if nb_trouve > 1 else ''} à trouver' if nb_trouve >= 0 else f'Tu à trouvé {abs(nb_trouve)} décimales en plus. Appuie sur Entrer pour fermer'
        show(message, 'white')

def close(*event) :
    global win, user_input

    if win :
        root.destroy()
        quit()

    if user_input == get_pi(len(user_input))  :
        if not len(user_input) < config.score :
            config.updtadeConfig('score', len(user_input))
            show(f"Tu a gagné, décimales suivante : {get_next_term(len(user_input) + 1)}{get_next_term(len(user_input) + 2)}. Appuie sur Entrer pour fermer", "green")
            win = True
    else :
        valider()


def clavier(event):
    global user_input, pi_input
    touche = event.keysym
    match touche :
        case 'ampersand' | '1' :
            user_input += '1'
        case 'eacute' | '2' :
            user_input += '2'
        case 'quotedbl' | '3' :
            user_input += '3'
        case 'apostrophe' | '4' :
            user_input += '4'
        case 'parenleft' | '5' :
            user_input += '5'
        case 'minus' | '6' :
            user_input += '6'
        case 'egrave' | '7' :
            user_input += '7'
        case 'underscore' | '8' :
            user_input += '8'
        case 'ccedilla' | '9' :
            user_input += '9'
        case 'agrave' | '10' :
            user_input += '0'
        case 'BackSpace' :
            user_input = user_input[:-1]

    pi_input.config(text='3.' + user_input)
    valider()

root.protocol("WM_DELETE_WINDOW", lambda: None)
root.bind("<Key>", clavier)
root.bind("<Return>", close)

pi_input = Label(root, text='3.', fg="white", bg="black", font=("Consolas", 40))
pi_input.place(relx=0.5, rely=0.5, anchor="center")
Result = Label(root, text='', fg="red", bg="black", font=("Consolas", 20))
Result.place(relx=0.5, rely=0.55, anchor="center")

nb_trouve = config.score
message = f'Il reste {nb_trouve} décimale{'s' if nb_trouve > 1 else ''} à trouver' if nb_trouve >= 0 else f'Tu à trouvé {abs(nb_trouve)} décimales en plus'
show(message, 'white')

root.mainloop()
