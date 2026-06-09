import tkinter as tk
from tkinter import ttk, messagebox
import threading
from datetime import datetime
from odfpy import ezodf
import os
from PIL import Image, ImageTk
import io
import urllib.request

class FitnessApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Full Body Fitness - Remise en Forme")
        self.root.geometry("1200x800")
        self.root.configure(bg="#f0f0f0")
        
        # Données utilisateur
        self.user_data = {
            "poids": 0,
            "taille": 0,
            "tour_taille": 0,
            "imc": 0,
            "niveau": "débutant",
            "historique": []
        }
        
        # Exercices par groupe musculaire avec images et explications détaillées
        self.exercises = {
            "poitrine": {
                "débutant": {
                    "nom": "Pompes (genoux)",
                    "difficulté": "débutant",
                    "aide_elastique": False,
                    "description": "Pompes allégées sur les genoux pour débuter",
                    "reps_recommandees": "10-15",
                    "etapes": [
                        "1. Placez-vous à genoux sur le sol",
                        "2. Mains écartées à la largeur des épaules",
                        "3. Corps aligné des genoux à la tête",
                        "4. Inspirez et descendez en pliant les coudes",
                        "5. Poitrine frôle presque le sol",
                        "6. Expirez et remontez en poussant avec les bras",
                        "7. Répétez sans bloquer les coudes en haut"
                    ],
                    "conseils": [
                        "• Gardez le corps droit (pas de fesses en l'air)",
                        "• Respirez régulièrement (ne retenez pas votre souffle)",
                        "• Allez à votre rythme",
                        "• Arrêtez si vous sentez de la douleur"
                    ]
                },
                "intermédiaire": {
                    "nom": "Pompes classiques",
                    "difficulté": "intermédiaire",
                    "aide_elastique": False,
                    "description": "Pompes avec appui sur les pieds",
                    "reps_recommandees": "15-20",
                    "etapes": [
                        "1. Position de planche : mains écartées à la largeur des épaules",
                        "2. Pieds jointes, corps aligné de la tête aux talons",
                        "3. Regardez légèrement vers l'avant, pas vers le bas",
                        "4. Inspirez et descendez en pliant les coudes",
                        "5. Poitrine descend presque au sol",
                        "6. Coudes à environ 45° du corps",
                        "7. Expirez et remontez en poussant"
                    ],
                    "conseils": [
                        "• Contractez les abdominaux pour stabiliser",
                        "• Ne laissez pas les hanches s'affaisser",
                        "• Descendez complètement, ne faites pas demi-pompes",
                        "• Augmentez progressivement le nombre de répétitions"
                    ]
                },
                "avancé": {
                    "nom": "Pompes en déclinaison",
                    "difficulté": "avancé",
                    "aide_elastique": False,
                    "description": "Pompes avec les pieds surélevés",
                    "reps_recommandees": "10-15",
                    "etapes": [
                        "1. Placez vos pieds sur une chaise ou un banc",
                        "2. Mains au sol, largeur des épaules",
                        "3. Corps en ligne droite (plus inclinaison rend plus difficile)",
                        "4. Inspirez et descendez lentement",
                        "5. Descendez jusqu'à presque toucher le sol avec la tête",
                        "6. Expirez et remontez avec force",
                        "7. Contrôlez la descente, ne tombez pas"
                    ],
                    "conseils": [
                        "• Plus les pieds sont hauts, plus c'est difficile",
                        "• Bonne alternative aux pompes lestées",
                        "• Idéal pour renforcer le haut de la poitrine",
                        "• Maintenez une tension constante"
                    ]
                }
            },
            "dos": {
                "débutant": {
                    "nom": "Tractions assistées (élastique)",
                    "difficulté": "débutant",
                    "aide_elastique": True,
                    "description": "Tractions avec assistance élastique",
                    "reps_recommandees": "8-12",
                    "etapes": [
                        "1. Attachez l'élastique à la barre de traction",
                        "2. Passez vos genoux ou pieds dans l'élastique",
                        "3. Grip en pronation (paumes face à vous) ou neutre",
                        "4. Mains écartées légèrement plus que la largeur des épaules",
                        "5. Inspirez et tirez-vous vers le haut",
                        "6. Poitrine vers la barre",
                        "7. Expirez en redescendant lentement"
                    ],
                    "conseils": [
                        "• L'élastique réduit votre poids corporel",
                        "• Augmentez la difficulté en utilisant des élastiques plus fins",
                        "• Évitez de vous laisser tomber trop vite",
                        "• Ressentez la contraction du dos"
                    ]
                },
                "intermédiaire": {
                    "nom": "Tractions classiques",
                    "difficulté": "intermédiaire",
                    "aide_elastique": False,
                    "description": "Tractions avec appui chaise romaine",
                    "reps_recommandees": "8-12",
                    "etapes": [
                        "1. Saisissez la barre avec les paumes face à vous",
                        "2. Mains écartées de la largeur des épaules",
                        "3. Corps pend avec les bras tendus",
                        "4. Inspirez et tirez-vous vers le haut",
                        "5. Coudes vers le bas et l'arrière",
                        "6. Montez jusqu'à ce que le menton dépasse la barre",
                        "7. Expirez en redescendant de manière contrôlée"
                    ],
                    "conseils": [
                        "• Engagez le dos, pas seulement les bras",
                        "• Poitrine vers la barre",
                        "• Contrôlez la descente (2-3 secondes)",
                        "• Amplitude complète de mouvement"
                    ]
                },
                "avancé": {
                    "nom": "Tractions lestées",
                    "difficulté": "avancé",
                    "aide_elastique": False,
                    "description": "Tractions avec lest additionnel",
                    "reps_recommandees": "6-10",
                    "etapes": [
                        "1. Attachez un poids à votre corps (gilet lesté ou chaîne)",
                        "2. Saisissez la barre en pronation",
                        "3. Mains écartées légèrement plus que la largeur des épaules",
                        "4. Inspirez et tirez-vous vers le haut",
                        "5. Montez le plus haut possible",
                        "6. Tenez 1-2 secondes au sommet",
                        "7. Redescendez lentement et contrôlé"
                    ],
                    "conseils": [
                        "• Commencez avec peu de poids",
                        "• Augmentez progressivement",
                        "• Maintenez une bonne forme",
                        "• Excellent pour la force"
                    ]
                }
            },
            "jambes": {
                "débutant": {
                    "nom": "Dips assistés (élastique)",
                    "difficulté": "débutant",
                    "aide_elastique": True,
                    "description": "Dips assis avec assistance élastique",
                    "reps_recommandees": "10-12",
                    "etapes": [
                        "1. Asseyez-vous sur le banc de la chaise romaine",
                        "2. Attachez l'élastique à la machine",
                        "3. Mains sur les poignées latérales",
                        "4. Pieds poussent légèrement sur l'élastique",
                        "5. Inspirez et descendez en fléchissant les coudes",
                        "6. Coudes à 90° maximum",
                        "7. Expirez et remontez"
                    ],
                    "conseils": [
                        "• L'élastique aide à la remontée",
                        "• Ne descendez pas trop (articulation saine)",
                        "• Utilisez des élastiques plus forts pour plus d'aide",
                        "• Bonne progression vers les dips classiques"
                    ]
                },
                "intermédiaire": {
                    "nom": "Dips sur chaise romaine",
                    "difficulté": "intermédiaire",
                    "aide_elastique": False,
                    "description": "Dips classiques à la chaise romaine",
                    "reps_recommandees": "12-15",
                    "etapes": [
                        "1. Montez sur la chaise romaine aux barres parallèles",
                        "2. Mains sur les poignées, corps suspendu",
                        "3. Jambes croisées ou fléchies",
                        "4. Regardez vers l'avant",
                        "5. Inspirez et descendez en fléchissant les coudes",
                        "6. Coudes à environ 90°",
                        "7. Expirez et remontez en poussant"
                    ],
                    "conseils": [
                        "• Gardez le corps droit",
                        "• Engagez les triceps et la poitrine",
                        "• Contrôle la descente",
                        "• Amplitude complète"
                    ]
                },
                "avancé": {
                    "nom": "Dips lestés",
                    "difficulté": "avancé",
                    "aide_elastique": False,
                    "description": "Dips avec poids additionnel",
                    "reps_recommandees": "8-10",
                    "etapes": [
                        "1. Attachez un poids (gilet ou chaîne) à votre corps",
                        "2. Positionnez-vous sur les barres parallèles",
                        "3. Mains fermement sur les poignées",
                        "4. Corps suspendu avec jambes croisées",
                        "5. Inspirez et descendez profondément",
                        "6. Coudes légèrement fléchis (pas verrouillés)",
                        "7. Expirez et remontez avec force"
                    ],
                    "conseils": [
                        "• Augmentez le poids progressivement",
                        "• Excellente stimulation musculaire",
                        "• Maintient la bonne forme",
                        "• Construction de force impressionnante"
                    ]
                }
            },
            "abdominaux": {
                "débutant": {
                    "nom": "Relevés de genoux assis",
                    "difficulté": "débutant",
                    "aide_elastique": False,
                    "description": "Relevés de genoux en position assise",
                    "reps_recommandees": "15-20",
                    "etapes": [
                        "1. Asseyez-vous au bout d'une chaise",
                        "2. Mains derrière vous, sur la chaise",
                        "3. Pieds au sol, jambes fléchies",
                        "4. Inspirez et relevez lentement les genoux vers la poitrine",
                        "5. Apportez les genoux aussi haut que possible",
                        "6. Tenez 1 seconde",
                        "7. Expirez et redescendez lentement"
                    ],
                    "conseils": [
                        "• Mouvement lent et contrôlé",
                        "• Ressentez la contraction abdominale",
                        "• Ne laissez pas les jambes tomber",
                        "• Parfait pour débuter"
                    ]
                },
                "intermédiaire": {
                    "nom": "Relev��s de genoux suspendu",
                    "difficulté": "intermédiaire",
                    "aide_elastique": True,
                    "description": "Relevés de genoux suspendu à la chaise",
                    "reps_recommandees": "12-15",
                    "etapes": [
                        "1. Accrochez-vous à la barre avec les mains",
                        "2. Passez vos bras dans les poignées de support",
                        "3. Ou utilisez un élastique pour vous assister",
                        "4. Corps suspendu, jambes pendent",
                        "5. Inspirez et relevez les genoux vers la poitrine",
                        "6. Montez aussi haut que possible",
                        "7. Expirez et redescendez lentement"
                    ],
                    "conseils": [
                        "• L'élastique réduit le poids corporel",
                        "• Augmente la intensité progressivement",
                        "• Excellent exercice pour les abdominaux",
                        "• Bonne étape intermédiaire"
                    ]
                },
                "avancé": {
                    "nom": "Relevés de jambes tendues",
                    "difficulté": "avancé",
                    "aide_elastique": False,
                    "description": "Relevés de jambes avec jambes tendues",
                    "reps_recommandees": "10-12",
                    "etapes": [
                        "1. Accrochez-vous à la barre avec les mains",
                        "2. Corps suspendu, jambes tendues pendent",
                        "3. Genoux verrouillés (jambes rectas)",
                        "4. Inspirez et relevez lentement les jambes jusqu'à l'horizontale",
                        "5. Contrôlez la montée",
                        "6. Tenez 1 seconde au sommet",
                        "7. Expirez et redescendez lentement"
                    ],
                    "conseils": [
                        "• Le plus difficile des relevés",
                        "• Excellente stimulation abdominale",
                        "• Très intense pour les abdominaux",
                        "• Demande beaucoup de force"
                    ]
                }
            },
            "épaules": {
                "débutant": {
                    "nom": "Développé d'épaules léger",
                    "difficulté": "débutant",
                    "aide_elastique": True,
                    "description": "Développé d'épaules avec assistance élastique",
                    "reps_recommandees": "12-15",
                    "etapes": [
                        "1. Attachez l'élastique à un point fixe bas",
                        "2. Tenez l'autre extrémité à hauteur des épaules",
                        "3. Pieds écartés à la largeur des épaules",
                        "4. Inspirez et poussez l'élastique vers le haut",
                        "5. Bras tendus au-dessus de la tête",
                        "6. Tenez 1 seconde",
                        "7. Expirez et redescendez lentement"
                    ],
                    "conseils": [
                        "• L'élastique aide à la montée",
                        "• Mouvement fluide et contrôlé",
                        "• Utilisez un élastique plus fort pour plus de difficulté",
                        "• Gardez le dos droit"
                    ]
                },
                "intermédiaire": {
                    "nom": "Développé d'épaules",
                    "difficulté": "intermédiaire",
                    "aide_elastique": False,
                    "description": "Développé d'épaules classique",
                    "reps_recommandees": "12-15",
                    "etapes": [
                        "1. Asseyez-vous ou restez debout, pieds écartés",
                        "2. Tenez des haltères au niveau des épaules",
                        "3. Paumes face à l'avant ou légèrement vers vous",
                        "4. Inspirez et poussez les haltères vers le haut",
                        "5. Bras presque tendus (pas verrouillés)",
                        "6. Tenez 1 seconde au sommet",
                        "7. Expirez et redescendez lentement"
                    ],
                    "conseils": [
                        "• Gardez le corps immobile",
                        "• Ne posez pas les haltères sur les épaules entre les reps",
                        "• Contrôle la trajectoire",
                        "• Engagement des épaules"
                    ]
                },
                "avancé": {
                    "nom": "Développé d'épaules strict",
                    "difficulté": "avancé",
                    "aide_elastique": False,
                    "description": "Développé d'épaules en strict form",
                    "reps_recommandees": "8-10",
                    "etapes": [
                        "1. Position de planche inclinée ou assise",
                        "2. Dossier soutenant le bas du dos",
                        "3. Haltères lourds au niveau des épaules",
                        "4. Pieds fermement au sol",
                        "5. Inspirez et poussez avec puissance",
                        "6. Bras tendus complètement",
                        "7. Expirez et redescendez sous contrôle"
                    ],
                    "conseils": [
                        "• Forme très stricte sans aide du corps",
                        "• Excellente stimulation pure des épaules",
                        "• Nécessite une bonne technique",
                        "• Augmentation de la force significative"
                    ]
                }
            }
        }
        
        # Programme 3 séances par semaine
        self.programme_semaine = {
            "Jour 1 (Lundi)": ["poitrine", "abdominaux"],
            "Jour 2 (Mercredi)": ["dos", "épaules"],
            "Jour 3 (Vendredi)": ["jambes", "abdominaux"]
        }
        
        self.current_session = None
        self.rest_seconds = 30
        self.timer_running = False
        
        self.create_main_menu()
        
    def create_main_menu(self):
        # Frame principal
        main_frame = ttk.Frame(self.root)
        main_frame.pack(pady=40)
        
        ttk.Label(main_frame, text="Full Body Fitness", font=("Arial", 32, "bold")).pack(pady=20)
        ttk.Label(main_frame, text="Programme de Remise en Forme - Chaise Romaine", font=("Arial", 14)).pack(pady=10)
        
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=30)
        
        ttk.Button(button_frame, text="Créer/Modifier Profil", command=self.show_profile_screen, width=25).pack(side="left", padx=10)
        ttk.Button(button_frame, text="Démarrer une Séance", command=self.show_session_screen, width=25).pack(side="left", padx=10)
        ttk.Button(button_frame, text="Voir l'Historique", command=self.show_history_screen, width=25).pack(side="left", padx=10)
        
    def show_profile_screen(self):
        profile_window = tk.Toplevel(self.root)
        profile_window.title("Profil Utilisateur")
        profile_window.geometry("600x600")
        
        ttk.Label(profile_window, text="Profil Utilisateur", font=("Arial", 18, "bold")).pack(pady=20)
        
        # Poids
        ttk.Label(profile_window, text="Poids (kg):", font=("Arial", 12)).pack(pady=5)
        poids_entry = ttk.Entry(profile_window, font=("Arial", 12), width=20)
        poids_entry.pack(pady=5)
        poids_entry.insert(0, str(self.user_data["poids"]) if self.user_data["poids"] > 0 else "")
        
        # Taille
        ttk.Label(profile_window, text="Taille (cm):", font=("Arial", 12)).pack(pady=5)
        taille_entry = ttk.Entry(profile_window, font=("Arial", 12), width=20)
        taille_entry.pack(pady=5)
        taille_entry.insert(0, str(self.user_data["taille"]) if self.user_data["taille"] > 0 else "")
        
        # Tour de taille
        ttk.Label(profile_window, text="Tour de taille (cm):", font=("Arial", 12)).pack(pady=5)
        tour_entry = ttk.Entry(profile_window, font=("Arial", 12), width=20)
        tour_entry.pack(pady=5)
        tour_entry.insert(0, str(self.user_data["tour_taille"]) if self.user_data["tour_taille"] > 0 else "")
        
        # Niveau
        ttk.Label(profile_window, text="Niveau d'entraînement:", font=("Arial", 12)).pack(pady=5)
        niveau_var = tk.StringVar(value=self.user_data["niveau"])
        ttk.Combobox(profile_window, textvariable=niveau_var, values=["débutant", "intermédiaire", "avancé"], state="readonly", font=("Arial", 12), width=17).pack(pady=5)
        
        # IMC Display
        imc_label = ttk.Label(profile_window, text="", font=("Arial", 12, "bold"))
        imc_label.pack(pady=20)
        
        def update_imc(*args):
            try:
                poids = float(poids_entry.get())
                taille = float(taille_entry.get())
                imc = poids / ((taille/100) ** 2)
                categorie = self.get_imc_categorie(imc)
                imc_label.config(text=f"IMC: {imc:.1f} - {categorie}")
                imc_label.configure(foreground=self.get_imc_color(imc))
            except:
                imc_label.config(text="")
        
        poids_entry.bind("<KeyRelease>", update_imc)
        taille_entry.bind("<KeyRelease>", update_imc)
        update_imc()
        
        def save_profile():
            try:
                poids = float(poids_entry.get())
                taille = float(taille_entry.get())
                tour = float(tour_entry.get())
                
                self.user_data["poids"] = poids
                self.user_data["taille"] = taille
                self.user_data["tour_taille"] = tour
                self.user_data["niveau"] = niveau_var.get()
                self.user_data["imc"] = poids / ((taille/100) ** 2)
                
                messagebox.showinfo("Succès", f"Profil sauvegardé!\nIMC: {self.user_data['imc']:.1f}")
                profile_window.destroy()
            except ValueError:
                messagebox.showerror("Erreur", "Veuillez entrer des valeurs numériques valides")
        
        ttk.Button(profile_window, text="Sauvegarder", command=save_profile).pack(pady=20)
        
    def show_session_screen(self):
        if self.user_data["poids"] == 0:
            messagebox.showwarning("Attention", "Veuillez d'abord créer votre profil")
            self.show_profile_screen()
            return
        
        session_window = tk.Toplevel(self.root)
        session_window.title("Démarrer une Séance")
        session_window.geometry("1000x700")
        
        # Info utilisateur avec IMC coloré
        info_frame = ttk.Frame(session_window)
        info_frame.pack(pady=15)
        
        imc_categorie = self.get_imc_categorie(self.user_data['imc'])
        info_text = f"Poids: {self.user_data['poids']} kg | Taille: {self.user_data['taille']} cm | Tour taille: {self.user_data['tour_taille']} cm | IMC: {self.user_data['imc']:.1f} ({imc_categorie})"
        
        info_label = ttk.Label(info_frame, text=info_text, font=("Arial", 11))
        info_label.pack()
        
        # Afficher la couleur IMC
        imc_color = self.get_imc_color(self.user_data['imc'])
        info_label.configure(foreground=imc_color)
        
        ttk.Label(session_window, text="Programme 3 séances par semaine - Série unique", font=("Arial", 12, "bold")).pack(pady=10)
        
        # Sélection du jour
        ttk.Label(session_window, text="Sélectionnez le jour de la séance:", font=("Arial", 12)).pack(pady=10)
        
        day_var = tk.StringVar()
        day_combo = ttk.Combobox(session_window, textvariable=day_var, values=list(self.programme_semaine.keys()), state="readonly", font=("Arial", 12), width=30)
        day_combo.pack(pady=10)
        
        # Frame pour afficher les exercices
        exercise_frame = ttk.LabelFrame(session_window, text="Exercices du jour", padding=20)
        exercise_frame.pack(pady=20, padx=20, fill="both", expand=True)
        
        # Canvas avec scrollbar
        canvas = tk.Canvas(exercise_frame, bg="white")
        scrollbar = ttk.Scrollbar(exercise_frame, orient="vertical", command=canvas.scroll)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        def load_day(*args):
            for widget in scrollable_frame.winfo_children():
                widget.destroy()
            
            day = day_var.get()
            if not day:
                return
            
            muscles = self.programme_semaine[day]
            ttk.Label(scrollable_frame, text=f"Groupes musculaires: {', '.join(muscles)}", font=("Arial", 11, "bold")).pack(pady=10)
            
            # Afficher les exercices sélectionnables
            level = self.user_data["niveau"]
            for muscle in muscles:
                exercise = self.exercises[muscle][level]
                
                frame = ttk.LabelFrame(scrollable_frame, text=exercise['nom'], padding=10)
                frame.pack(pady=10, fill="x", padx=10)
                
                ttk.Label(frame, text=f"Difficulté: {exercise['difficulté']}", font=("Arial", 10, "bold")).pack()
                ttk.Label(frame, text=exercise['description'], font=("Arial", 9), wraplength=400).pack(pady=5)
                ttk.Label(frame, text=f"Répétitions recommandées: {exercise['reps_recommandees']}", font=("Arial", 9)).pack()
                
                # Bouton pour afficher les détails
                def make_show_details(ex):
                    def show_details():
                        self.show_exercise_details(ex, session_window)
                    return show_details
                
                ttk.Button(frame, text="Voir les étapes et conseils", command=make_show_details(exercise)).pack(pady=5)
                
                # Nombre de répétitions
                reps_frame = ttk.Frame(frame)
                reps_frame.pack(pady=5)
                ttk.Label(reps_frame, text="Répétitions réalisées:").pack(side="left", padx=5)
                reps_entry = ttk.Entry(reps_frame, width=10)
                reps_entry.pack(side="left", padx=5)
                
                # Aide élastique
                if exercise['aide_elastique']:
                    ttk.Label(reps_frame, text="Aide élastique (kg):").pack(side="left", padx=5)
                    elastique_entry = ttk.Entry(reps_frame, width=10)
                    elastique_entry.pack(side="left", padx=5)
                else:
                    elastique_entry = None
                
                def make_start_func(muscle, exercise_name, reps_e, elast_e):
                    def start_exercise():
                        try:
                            reps = int(reps_e.get())
                            elastique = float(elast_e.get()) if elast_e and elast_e.get() else 0
                            
                            self.current_session = {
                                "date": datetime.now(),
                                "poids": self.user_data["poids"],
                                "tour_taille": self.user_data["tour_taille"],
                                "imc": round(self.user_data["imc"], 2),
                                "exercice": exercise_name,
                                "repetitions": reps,
                                "aide_elastique": elastique
                            }
                            
                            self.show_rest_timer(session_window)
                            self.user_data["historique"].append(self.current_session)
                        except ValueError:
                            messagebox.showerror("Erreur", "Veuillez entrer des valeurs valides")
                    return start_exercise
                
                ttk.Button(frame, text="Commencer cet exercice", command=make_start_func(muscle, exercise['nom'], reps_entry, elastique_entry)).pack(pady=10)
        
        day_combo.bind("<<ComboboxSelected>>", load_day)
        
    def show_exercise_details(self, exercise, parent_window):
        """Affiche les détails complets d'un exercice"""
        details_window = tk.Toplevel(parent_window)
        details_window.title(f"Détails - {exercise['nom']}")
        details_window.geometry("900x700")
        
        # Header
        ttk.Label(details_window, text=exercise['nom'], font=("Arial", 20, "bold")).pack(pady=10)
        ttk.Label(details_window, text=exercise['description'], font=("Arial", 12)).pack(pady=5)
        
        # Frame scrollable
        canvas = tk.Canvas(details_window, bg="white")
        scrollbar = ttk.Scrollbar(details_window, orient="vertical", command=canvas.scroll)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y")
        
        # Étapes
        ttk.Label(scrollable_frame, text="ÉTAPES D'EXÉCUTION:", font=("Arial", 14, "bold")).pack(anchor="w", pady=10)
        
        for etape in exercise['etapes']:
            ttk.Label(scrollable_frame, text=etape, font=("Arial", 11), wraplength=700, justify="left").pack(anchor="w", padx=20, pady=3)
        
        # Conseils
        ttk.Label(scrollable_frame, text="CONSEILS IMPORTANTS:", font=("Arial", 14, "bold")).pack(anchor="w", pady=20)
        
        for conseil in exercise['conseils']:
            ttk.Label(scrollable_frame, text=conseil, font=("Arial", 11), wraplength=700, justify="left").pack(anchor="w", padx=20, pady=3)
        
        # Autres infos
        ttk.Label(scrollable_frame, text="INFORMATIONS:", font=("Arial", 14, "bold")).pack(anchor="w", pady=20)
        
        info_text = f"""
Difficulté: {exercise['difficulté']}
Répétitions recommandées: {exercise['reps_recommandees']}
Aide élastique disponible: {'Oui' if exercise['aide_elastique'] else 'Non'}
        """
        ttk.Label(scrollable_frame, text=info_text, font=("Arial", 11)).pack(anchor="w", padx=20, pady=10)
        
    def show_rest_timer(self, parent_window):
        timer_window = tk.Toplevel(parent_window)
        timer_window.title("Minuteur de Repos")
        timer_window.geometry("600x500")
        timer_window.resizable(False, False)
        
        ttk.Label(timer_window, text="Temps de Repos entre les Exercices", font=("Arial", 16, "bold")).pack(pady=20)
        
        # Sélection durée repos
        rest_frame = ttk.LabelFrame(timer_window, text="Sélectionnez la durée de repos", padding=15)
        rest_frame.pack(pady=20)
        
        self.rest_seconds = 30
        
        def set_rest(seconds):
            self.rest_seconds = seconds
            update_display()
        
        ttk.Button(rest_frame, text="30 secondes\n(défaut)", command=lambda: set_rest(30), width=15).pack(side="left", padx=10)
        ttk.Button(rest_frame, text="1 minute", command=lambda: set_rest(60), width=15).pack(side="left", padx=10)
        ttk.Button(rest_frame, text="1 min 30 sec", command=lambda: set_rest(90), width=15).pack(side="left", padx=10)
        
        # Timer display
        self.timer_label = ttk.Label(timer_window, text="30", font=("Arial", 100, "bold"))
        self.timer_label.pack(pady=20)
        
        ttk.Label(timer_window, text="secondes", font=("Arial", 20)).pack()
        
        def update_display():
            self.timer_label.config(text=str(self.rest_seconds))
        
        def start_timer():
            for widget in rest_frame.winfo_children():
                widget.configure(state="disabled")
            
            remaining = self.rest_seconds
            
            def update_timer():
                nonlocal remaining
                if remaining > 0:
                    self.timer_label.config(text=str(remaining))
                    remaining -= 1
                    timer_window.after(1000, update_timer)
                else:
                    messagebox.showinfo("Repos Terminé!", "C'est parti pour le prochain exercice!")
                    self.export_to_ods()
                    timer_window.destroy()
            
            timer_window.after(1000, update_timer)
        
        button_frame = ttk.Frame(timer_window)
        button_frame.pack(pady=40)
        
        ttk.Button(button_frame, text="Démarrer Minuteur", command=start_timer, width=20).pack(side="left", padx=10)
        ttk.Button(button_frame, text="Passer au suivant", command=lambda: timer_window.destroy(), width=20).pack(side="left", padx=10)
        
    def show_history_screen(self):
        history_window = tk.Toplevel(self.root)
        history_window.title("Historique des Séances")
        history_window.geometry("1000x600")
        
        ttk.Label(history_window, text="Historique des Séances d'Entraînement", font=("Arial", 16, "bold")).pack(pady=20)
        
        # Tableau
        columns = ("Date", "Poids", "Tour Taille", "IMC", "Exercice", "Répétitions", "Aide Élastique")
        tree = ttk.Treeview(history_window, columns=columns, height=15, show="headings")
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=140)
        
        tree.pack(pady=10, padx=10, fill="both", expand=True)
        
        # Charger les données
        for session in self.user_data["historique"]:
            tree.insert("", "end", values=(
                session["date"].strftime("%d/%m/%Y %H:%M"),
                f"{session['poids']} kg",
                f"{session['tour_taille']} cm",
                f"{session['imc']}",
                session["exercice"],
                session["repetitions"],
                f"{session['aide_elastique']} kg" if session['aide_elastique'] > 0 else "-"
            ))
        
        # Bouton export
        ttk.Button(history_window, text="Exporter en ODS", command=self.export_to_ods).pack(pady=10)
        
    def export_to_ods(self):
        if not self.user_data["historique"]:
            messagebox.showwarning("Attention", "Aucune donnée à exporter")
            return
        
        try:
            doc = ezodf.newdoc(doctype="spreadsheet", filename="fitness_log.ods")
            sheet = doc.sheet
            sheet.reset()
            
            # Headers
            headers = ["Date", "Poids (kg)", "Tour Taille (cm)", "IMC", "Exercice", "Répétitions", "Aide Élastique (kg)"]
            for col, header in enumerate(headers):
                cell = sheet[0, col]
                cell.set_value(header)
            
            # Data
            for row, session in enumerate(self.user_data["historique"], 1):
                sheet[row, 0].set_value(session["date"].strftime("%d/%m/%Y %H:%M"))
                sheet[row, 1].set_value(session["poids"])
                sheet[row, 2].set_value(session["tour_taille"])
                sheet[row, 3].set_value(session["imc"])
                sheet[row, 4].set_value(session["exercice"])
                sheet[row, 5].set_value(session["repetitions"])
                sheet[row, 6].set_value(session["aide_elastique"])
            
            doc.save()
            messagebox.showinfo("Succès", "Données exportées dans fitness_log.ods")
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de l'export: {str(e)}")
    
    def get_imc_color(self, imc):
        """Retourne la couleur selon l'IMC"""
        if imc < 18.5:
            return "#0066ff"  # Bleu
        elif imc < 25:
            return "#00cc00"  # Vert
        elif imc < 30:
            return "#ff9900"  # Orange
        else:
            return "#cc0000"  # Rouge
    
    def get_imc_categorie(self, imc):
        """Retourne la catégorie IMC"""
        if imc < 18.5:
            return "Insuffisant"
        elif imc < 25:
            return "Normal"
        elif imc < 30:
            return "Surpoids"
        else:
            return "Obésité"

if __name__ == "__main__":
    root = tk.Tk()
    app = FitnessApp(root)
    root.mainloop()
