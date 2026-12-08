import random
import tkinter as tk
from tkinter import messagebox

# Format : (theme, question, reponse, image_type)
# image_type peut être None, "voiture" ou "circuit"
QUESTIONS = [
    (
        "Illustration — Voiture",
        "Qu'évoque cette illustration ?",
        "La séparation entre l'interface visible (volant, pédales, commandes) et l'implémentation interne cachée (moteur, transmission), comme l'abstraction d'un SGBD.",
        "voiture"
    ),
    (
        "Illustration — Adaptation d'impédance",
        "Qu'évoque cette illustration ?",
        "L'adaptation d'impédance : la nécessité d'adapter deux systèmes aux caractéristiques différentes (ici taille, temps de réponse et organisation entre disque et mémoire) pour optimiser le fonctionnement.",
        "circuit"
    ),
    (
        "Objectif",
        "Quel est l'objectif principal du cours ?",
        "Comprendre la structure interne d'un SGBD et son fonctionnement de l'intérieur (du point de vue du concepteur / architecte).",
        None
    ),
    (
        "Objectif",
        "Est-ce que concevoir des interfaces graphiques destinées aux administrateurs de bases de données est l'objectif principal du cours ?",
        "Non : ce n'est pas l'objectif principal du cours.",
        None
    ),
    (
        "Objectif",
        "Est-ce que comprendre la structure interne d'un SGBD et son fonctionnement du point de vue du concepteur est l'objectif principal du cours ?",
        "Oui : c'est l'objectif principal du cours.",
        None
    ),
    (
        "Voiture",
        "Dans l'analogie de la voiture, à quoi correspond l'interface utilisateur ?",
        "Au volant, aux pédales et aux commandes (ce que l'utilisateur utilise sans connaître l'interne).",
        None
    ),
    (
        "Voiture",
        "Dans l'analogie de la voiture, à quoi correspond la mise en œuvre (Implementation) du système ?",
        "À la mécanique interne cachée derrière l'interface (moteur, transmission, fonctionnement interne).",
        None
    ),
    (
        "Voiture",
        "Dans l'analogie de la voiture, à quoi correspond le bloc moteur et à la transmission interne ?",
        "À l'implémentation / au fonctionnement interne du système.",
        None
    ),
    (
        "Voiture",
        "Dans l'analogie de la voiture, à quoi correspond le fonctionnement interne du système ?",
        "À la partie implémentation (sous le capot), masquée à l'utilisateur.",
        None
    ),
    (
        "Modèle relationnel",
        "Que représente le modèle relationnel par rapport à la mise en œuvre physique d'un SGBD ?",
        "Une vue logique simplifiée (abstraction sous forme de tables) qui masque l'implémentation physique (fichiers, blocs disque).",
        None
    ),
    (
        "Modèle relationnel",
        "Dans un SGBD relationnel comment est masquée la complexité des composants sous-jacents ?",
        "Par l'abstraction / le modèle logique (tables, requêtes SQL) et la séparation en couches.",
        None
    ),
    (
        "Modèle relationnel",
        "Est-ce que les index font partie du modèle relationnel ?",
        "Non : les index sont des structures physiques d'optimisation, pas du modèle logique relationnel.",
        None
    ),
    (
        "Modèle relationnel",
        "Par rapport à l'analogie de la voiture, à quoi correspond la disposition binaire des données sur le disque dur ?",
        "À l'implémentation / au fonctionnement interne (le moteur / la mécanique cachée).",
        None
    ),
    (
        "Modèle relationnel",
        "Dans l'analogie « voiture » à quoi correspondent les tables ?",
        "À l'interface / vue logique simplifiée proposée à l'utilisateur.",
        None
    ),
    (
        "Paradigme Objet",
        "Dans le paradigme objet, que masquent l'interface et ses opérations ?",
        "L'implémentation interne et les données/attributs internes (principe d'encapsulation).",
        None
    ),
    (
        "Paradigme Objet",
        "Dans le paradigme objet, à quoi correspondent les données et les attributs internes de l'objet ?",
        "À l'état interne encapsulé / à l'implémentation cachée de l'objet.",
        None
    ),
    (
        "Paradigme Objet",
        "Dans l'analogie « voiture » à quoi correspondent les données et les attributs internes de l'objet ?",
        "Au moteur / aux composants internes cachés sous le capot.",
        None
    ),
    (
        "Paradigme Objet",
        "Dans le paradigme objet, quel est le point de vue du concepteur/architecte du système ?",
        "La structure interne, l'implémentation, les performances, les couches et la modularité.",
        None
    ),
    (
        "Paradigme Objet",
        "Dans le paradigme objet, quel est le point de vue de l'utilisateur du système ?",
        "L'interface et les opérations exposées, sans dépendre de l'implémentation interne.",
        None
    ),
    (
        "Paradigme Objet",
        "Comment définit-on la notion de Modèle dans le cas du paradigme objet et des SGBD relationnel ?",
        "Une vue simplifiée (abstraction) de la réalité ou du système.",
        None
    ),
    (
        "Paradigme Objet",
        "Comment qualifie-t-on une vue simplifiée de la réalité ou du système ?",
        "Un modèle (ou une abstraction).",
        None
    ),
    (
        "Paradigme Objet",
        "Expliquez la différence entre la vue logique et la vue physique d'un système.",
        "Vue logique : structure abstraite perçue (tables, modèle). Vue physique : stockage réel et exécution sur machine (blocs disque, fichiers, index, mémoire).",
        None
    ),
    (
        "Paradigme Objet",
        "Pourquoi faut-il distinguer le point de vue de l'utilisateur de celui du concepteur/administrateur du système ?",
        "Pour simplifier l'usage (abstraction/encapsulation) et pouvoir faire évoluer/optimiser l'interne sans casser l'interface.",
        None
    ),
    (
        "Recherche & Index",
        "Quelle est la différence fondamentale de nature entre la recherche par mots-clés et la recherche par similarité vectorielle ?",
        "La recherche par mots-clés est déterministe ; la recherche par similarité vectorielle est probabiliste (proximité/similarité).",
        None
    ),
    (
        "Recherche & Index",
        "La recherche par mots-clés est-elle probabiliste ? La recherche par similarité vectorielle est-elle probabiliste ?",
        "Mots-clés : non (déterministe). Similarité vectorielle : oui (probabiliste).",
        None
    ),
    (
        "Recherche & Index",
        "Quel type de recherche est déterministe ?",
        "La recherche par mots-clés.",
        None
    ),
    (
        "Recherche & Index",
        "Comment accélérer les recherches ?",
        "En utilisant l'indexation (et des structures adaptées comme B-tree, Hash, tri ou HNSW).",
        None
    ),
    (
        "Recherche & Index",
        "À quoi sert l'indexation ?",
        "À accélérer l'accès aux données sans parcourir séquentiellement tout l'ensemble.",
        None
    ),
    (
        "Recherche & Index",
        "Citez une analogie de l'indexation.",
        "L'index (ou la table des matières) d'un livre.",
        None
    ),
    (
        "Index",
        "Citez 3 mécanismes d'indexation.",
        "B-tree, Hash, Tri (et en vectoriel : HNSW).",
        None
    ),
    (
        "Index",
        "Comment les mécanismes d'indexation peuvent-ils améliorer les recherches ?",
        "En structurant/triant/hachant les clés pour cibler directement les données et réduire les accès/comparaisons.",
        None
    ),
    (
        "Historique SGBD",
        "Quels modèles de bases de données caractérisent la période des SGBD navigationnels (1960-1970) ?",
        "Les modèles hiérarchique et réseau.",
        None
    ),
    (
        "Historique SGBD",
        "Que signifie l'acronyme ACID ?",
        "Atomicité, Cohérence, Isolation, Durabilité.",
        None
    ),
    (
        "Historique SGBD",
        "À quel mode d'interaction s'appliquent les propriétés ACID ?",
        "Aux transactions (mode transactionnel).",
        None
    ),
    (
        "Historique SGBD",
        "Citez un exemple de SGBD relationnel.",
        "PostgreSQL, MySQL ou Oracle.",
        None
    ),
    (
        "Historique SGBD",
        "Que signifie l'acronyme NoSQL ?",
        "Not Only SQL.",
        None
    ),
    (
        "Historique SGBD",
        "À quels modèles de stockage correspond NoSQL ?",
        "Clé-Valeur (Key-Value), Colonnes, Graphe (et documents).",
        None
    ),
    (
        "Historique SGBD",
        "À quels modèles de stockage correspond le NewSQL ?",
        "Au modèle relationnel / SQL (avec montée en charge et propriétés transactionnelles).",
        None
    ),
    (
        "Historique SGBD",
        "Citez un exemple de SGBD NoSQL.",
        "Un SGBD Clé-Valeur, Colonnes ou Graphe (ex. : base Key-Value / Document / Graphe).",
        None
    ),
    (
        "Vectoriel",
        "Quelle approche permet la vectorisation contextuelle du contenu dans les bases de données vectorielles ?",
        "Les embeddings et les Transformers.",
        None
    ),
    (
        "Vectoriel",
        "Quelle est la différence entre recherche par mots-clés et recherche par similarité vectorielle ?",
        "Mots-clés : déterministe / correspondance exacte. Similarité vectorielle : probabiliste / proximité dans l'espace vectoriel.",
        None
    ),
    (
        "Vectoriel",
        "Citez un algorithme d'indexation vectorielle.",
        "HNSW (Hierarchical Navigable Small World).",
        None
    ),
    (
        "Vectoriel",
        "Que signifie l'acronyme HNSW ?",
        "Hierarchical Navigable Small World.",
        None
    ),
    (
        "Vectoriel",
        "Quel est le rôle de HNSW ?",
        "Indexer et accélérer la recherche de voisins proches (similarité vectorielle) via un graphe hiérarchique.",
        None
    ),
    (
        "Vectoriel",
        "Citez un exemple de SGBD vectoriel.",
        "Weaviate, Chroma ou pgvector.",
        None
    ),
    (
        "Architecture Physique",
        "Dans l'architecture des flux d'Entrées/Sorties (I/O), quel rôle joue le composant situé entre le disque et la mémoire principale ?",
        "Il sert d'intermédiaire (Buffer) pour atténuer les écarts de temps de réponse et réduire les I/O disques.",
        None
    ),
    (
        "Architecture Physique",
        "À quoi sert la mémoire tampon (Buffer) ?",
        "À mettre en cache des blocs/données entre disque et mémoire vive pour compenser la lenteur des I/O disques.",
        None
    ),
    (
        "Architecture Physique",
        "Comment optimiser les I/O disques ?",
        "En utilisant un Buffer/cache, en limitant les accès disque et en utilisant des index.",
        None
    ),
    (
        "Architecture Physique",
        "Quel composant sert d'intermédiaire entre le disque et la mémoire principale pour atténuer les écarts de temps de réponse lors des I/O ?",
        "La mémoire tampon (Buffer / Buffer Memory / Buffer Cache).",
        None
    ),
    (
        "Persistance",
        "Quel est l'avantage du disque dur ?",
        "Il conserve les données de façon persistante (non volatile) après arrêt du programme, redémarrage ou coupure de courant.",
        None
    ),
    (
        "Persistance",
        "À quoi correspond la persistance des données ?",
        "À la capacité de conserver des données au-delà de la durée d'exécution du programme qui les a créées.",
        None
    ),
    (
        "Persistance",
        "Pourquoi la persistance est-elle nécessaire ?",
        "Parce que les données en mémoire vive / espace mémoire d'un processus sont perdues à la fin du processus ou coupure électrique.",
        None
    ),
    (
        "Persistance",
        "Que se passe-t-il lorsque les données restent dans l'espace mémoire d'un processus ?",
        "Elles sont non persistantes et perdues à la fin de l'exécution du processus actif.",
        None
    ),
    (
        "Persistance",
        "Est-ce que la persistance est la capacité à stocker des données en mémoire vive uniquement ?",
        "Non : la mémoire vive est volatile ; la persistance conserve les données au-delà de l'exécution du processus.",
        None
    ),
    (
        "Adaptation d'impédance",
        "Quelles sont les performances impliquant une adaptation d'impédance ?",
        "Les écarts de taille, de temps de réponse (latence/I/O) et d'organisation/structure entre disque et mémoire.",
        None
    ),
    (
        "Adaptation d'impédance",
        "Est-ce que la différence de langage de programmation utilisé crée un problème d'« impedance mismatch » ?",
        "Non dans le cadre de ce cours : ici le problème porte sur l'écart disque / mémoire (taille, temps de réponse, organisation).",
        None
    ),
    (
        "Jointure",
        "Citez 3 algorithmes de jointure physique.",
        "Nested Loop, Hash Join et Merge Join (Sort Merge Join).",
        None
    ),
]


class QuizApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Quiz Objectifs du Cours — Révision")
        self.root.geometry("820x640")
        self.root.configure(bg="#141821")

        self.deck = []
        self.current_question = None
        self.answer_visible = False
        self.total_count = len(QUESTIONS)

        self._build_ui()
        self._reset_deck()
        self._next_question()

    def _build_ui(self):
        self.lbl_progress = tk.Label(
            self.root, text="", font=("Segoe UI", 11, "bold"),
            fg="#8fa3bf", bg="#141821"
        )
        self.lbl_progress.pack(anchor="w", padx=24, pady=(16, 2))

        self.lbl_theme = tk.Label(
            self.root, text="", font=("Segoe UI", 10, "bold"),
            fg="#4ea8de", bg="#141821"
        )
        self.lbl_theme.pack(anchor="w", padx=24)

        self.lbl_question = tk.Label(
            self.root, text="", font=("Segoe UI", 14, "bold"),
            fg="#f1f5f9", bg="#141821", wraplength=770, justify="left"
        )
        self.lbl_question.pack(anchor="w", padx=24, pady=(10, 8))

        self.canvas = tk.Canvas(
            self.root, width=760, height=220,
            bg="#ffffff", highlightthickness=2, highlightbackground="#38bdf8"
        )

        self.answer_frame = tk.Frame(
            self.root, bg="#1e2534", highlightbackground="#334155", highlightthickness=1
        )
        self.answer_frame.pack(fill="both", expand=True, padx=24, pady=(8, 14))

        self.lbl_answer = tk.Label(
            self.answer_frame,
            text="Clique sur « Afficher la réponse » pour révéler la correction.",
            font=("Segoe UI", 12), fg="#94a3b8", bg="#1e2534",
            wraplength=730, justify="left"
        )
        self.lbl_answer.pack(anchor="nw", padx=18, pady=14)

        btn_bar = tk.Frame(self.root, bg="#141821")
        btn_bar.pack(fill="x", padx=24, pady=(0, 18))

        self.btn_action = tk.Button(
            btn_bar, text="Afficher la réponse", command=self._on_action_click,
            font=("Segoe UI", 12, "bold"), bg="#2563eb", fg="white",
            activebackground="#1d4ed8", activeforeground="white",
            relief="flat", padx=20, pady=10, cursor="hand2"
        )
        self.btn_action.pack(side="left")

        self.btn_reset = tk.Button(
            btn_bar, text="Mélanger à nouveau", command=self._restart_quiz,
            font=("Segoe UI", 11), bg="#334155", fg="#e2e8f0",
            activebackground="#475569", activeforeground="white",
            relief="flat", padx=14, pady=10, cursor="hand2"
        )
        self.btn_reset.pack(side="right")

        self.root.bind("<Return>", lambda _e: self._on_action_click())
        self.root.bind("<space>", lambda _e: self._on_action_click())

    def _draw_image(self, image_type):
        self.canvas.delete("all")
        if not image_type:
            self.canvas.pack_forget()
            return

        # Crucial : pack AVANT answer_frame pour qu'il ne soit pas masqué
        self.canvas.pack(before=self.answer_frame, padx=24, pady=(4, 8))

        if image_type == "voiture":
            self.canvas.create_polygon(
                75, 95, 125, 35, 245, 35, 290, 75, 340, 80, 340, 105, 75, 105,
                fill="#f8fafc", outline="#0f172a", width=2
            )
            self.canvas.create_oval(110, 88, 150, 128, fill="#1e293b", outline="#0f172a", width=2)
            self.canvas.create_oval(270, 88, 310, 128, fill="#1e293b", outline="#0f172a", width=2)
            self.canvas.create_text(210, 150, text="Voiture", font=("Segoe UI", 10, "bold"), fill="#0f172a")

            self.canvas.create_rectangle(420, 45, 510, 105, fill="#1e293b", outline="#0f172a", width=2)
            self.canvas.create_text(465, 75, text="Moteur", font=("Segoe UI", 10, "bold"), fill="white")
            self.canvas.create_rectangle(510, 60, 565, 90, fill="#475569", outline="#0f172a", width=2)
            self.canvas.create_line(565, 75, 610, 75, fill="#0f172a", width=3)

            self.canvas.create_oval(605, 35, 635, 115, outline="#0f172a", width=3)
            self.canvas.create_line(620, 75, 665, 75, fill="#0f172a", width=3)
            self.canvas.create_line(645, 125, 685, 110, fill="#0f172a", width=4)
            self.canvas.create_line(655, 140, 695, 125, fill="#0f172a", width=4)

            self.canvas.create_line(420, 172, 595, 172, arrow=tk.BOTH, fill="#dc2626", width=2)
            self.canvas.create_text(507, 190, text="Implementation", font=("Segoe UI", 10, "bold italic"), fill="#dc2626")

            self.canvas.create_line(605, 172, 715, 172, arrow=tk.BOTH, fill="#2563eb", width=2)
            self.canvas.create_text(660, 190, text="Interface", font=("Segoe UI", 10, "bold italic"), fill="#2563eb")

        elif image_type == "circuit":
            self.canvas.create_oval(135, 80, 185, 130, fill="#f1f5f9", outline="#0f172a", width=2)
            self.canvas.create_text(160, 96, text="+", font=("Segoe UI", 11, "bold"), fill="#0f172a")
            self.canvas.create_text(160, 115, text="-", font=("Segoe UI", 12, "bold"), fill="#0f172a")
            self.canvas.create_text(110, 105, text="Vs", font=("Segoe UI", 12, "bold"), fill="#0f172a")

            self.canvas.create_line(160, 80, 160, 50, 260, 50, fill="#0f172a", width=2)
            self.canvas.create_rectangle(260, 40, 340, 60, fill="#e2e8f0", outline="#0f172a", width=2)
            self.canvas.create_text(300, 50, text="Rs", font=("Segoe UI", 10, "bold"), fill="#0f172a")
            self.canvas.create_line(275, 28, 325, 28, arrow=tk.LAST, fill="#2563eb", width=2)
            self.canvas.create_text(300, 16, text="I", font=("Segoe UI", 11, "bold italic"), fill="#2563eb")

            self.canvas.create_line(340, 50, 520, 50, fill="#0f172a", width=2)

            self.canvas.create_line(450, 50, 450, 75, fill="#0f172a", width=2)
            self.canvas.create_rectangle(440, 75, 460, 145, fill="#e2e8f0", outline="#0f172a", width=2)
            self.canvas.create_text(420, 110, text="RL", font=("Segoe UI", 11, "bold"), fill="#0f172a")
            self.canvas.create_line(450, 145, 450, 170, fill="#0f172a", width=2)

            self.canvas.create_line(160, 130, 160, 170, 520, 170, fill="#0f172a", width=2)
            self.canvas.create_line(520, 50, 550, 50, fill="#0f172a", width=2)
            self.canvas.create_line(520, 170, 550, 170, fill="#0f172a", width=2)
            self.canvas.create_text(578, 110, text="+ VL -", font=("Segoe UI", 12, "bold"), fill="#dc2626")

    def _reset_deck(self):
        self.deck = QUESTIONS.copy()
        random.shuffle(self.deck)

    def _next_question(self):
        if not self.deck:
            ans = messagebox.askyesno(
                "Terminé !",
                "Tu as passé toutes les questions aléatoires.\nVeux-tu relancer un nouveau tour ?"
            )
            if ans:
                self._restart_quiz()
            else:
                self.root.destroy()
            return

        self.current_question = self.deck.pop()
        self.answer_visible = False

        theme, question, _, image_type = self.current_question
        done = self.total_count - len(self.deck)

        self.lbl_progress.config(text=f"Question {done} / {self.total_count}")
        self.lbl_theme.config(text=f"THÈME : {theme.upper()}")
        self.lbl_question.config(text=question)
        self._draw_image(image_type)
        self.lbl_answer.config(
            text="Clique sur le bouton (ou appuie sur Entrée / Espace) pour afficher la réponse.",
            fg="#94a3b8", font=("Segoe UI", 12, "italic")
        )
        self.btn_action.config(text="Afficher la réponse", bg="#2563eb", activebackground="#1d4ed8")

    def _reveal_answer(self):
        _, _, answer, _ = self.current_question
        self.answer_visible = True
        self.lbl_answer.config(text=answer, fg="#86efac", font=("Segoe UI", 12, "bold"))
        self.btn_action.config(text="Question suivante", bg="#16a34a", activebackground="#15803d")

    def _on_action_click(self):
        if not self.answer_visible:
            self._reveal_answer()
        else:
            self._next_question()

    def _restart_quiz(self):
        self._reset_deck()
        self._next_question()


if __name__ == "__main__":
    app_root = tk.Tk()
    QuizApp(app_root)
    app_root.mainloop()