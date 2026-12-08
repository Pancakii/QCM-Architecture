import random
import tkinter as tk
from tkinter import messagebox

# Toutes les questions et réponses clés extraites des PDF du cours
QUESTIONS = [
    # Objectif du cours
    (
        "Objectif",
        "Quel est l'objectif principal du cours ?",
        "Comprendre la structure interne d'un SGBD et son fonctionnement de l'intérieur (du point de vue du concepteur / architecte)."
    ),
    (
        "Objectif",
        "Est-ce que concevoir des interfaces graphiques destinées aux administrateurs de bases de données est l'objectif principal du cours ?",
        "Non : ce n'est pas l'objectif principal du cours."
    ),
    (
        "Objectif",
        "Est-ce que comprendre la structure interne d'un SGBD et son fonctionnement du point de vue du concepteur est l'objectif principal du cours ?",
        "Oui : c'est l'objectif principal du cours."
    ),

    # Analogie Voiture
    (
        "Voiture",
        "Qu'évoque l'illustration de la voiture (Interface vs Implémentation) ?",
        "La séparation entre l'interface visible (contrôles) et la mise en œuvre interne cachée (moteur/transmission)."
    ),
    (
        "Voiture",
        "Dans l'analogie de la voiture, à quoi correspond l'interface utilisateur ?",
        "Au volant, aux pédales et aux commandes (ce que l'utilisateur utilise sans connaître l'interne)."
    ),
    (
        "Voiture",
        "Dans l'analogie de la voiture, à quoi correspond la mise en œuvre (Implementation) du système ?",
        "À la mécanique interne cachée derrière l'interface (moteur, transmission, fonctionnement interne)."
    ),
    (
        "Voiture",
        "Dans l'analogie de la voiture, à quoi correspond le bloc moteur et à la transmission interne ?",
        "À l'implémentation / au fonctionnement interne du système."
    ),
    (
        "Voiture",
        "Dans l'analogie de la voiture, à quoi correspond le fonctionnement interne du système ?",
        "À la partie implémentation (sous le capot), masquée à l'utilisateur."
    ),

    # Modèle relationnel
    (
        "Modèle relationnel",
        "Que représente le modèle relationnel par rapport à la mise en œuvre physique d'un SGBD ?",
        "Une vue logique simplifiée (abstraction sous forme de tables) qui masque l'implémentation physique (fichiers, blocs disque)."
    ),
    (
        "Modèle relationnel",
        "Dans un SGBD relationnel comment est masquée la complexité des composants sous-jacents ?",
        "Par l'abstraction / le modèle logique (tables, requêtes SQL) et la séparation en couches."
    ),
    (
        "Modèle relationnel",
        "Est-ce que les index font partie du modèle relationnel ?",
        "Non : les index sont des structures physiques d'optimisation, pas du modèle logique relationnel."
    ),
    (
        "Modèle relationnel",
        "Par rapport à l'analogie de la voiture, à quoi correspond la disposition binaire des données sur le disque dur ?",
        "À l'implémentation / au fonctionnement interne (le moteur / la mécanique cachée)."
    ),
    (
        "Modèle relationnel",
        "Dans l'analogie « voiture » à quoi correspondent les tables ?",
        "À l'interface / vue logique simplifiée proposée à l'utilisateur."
    ),

    # Paradigme Objet & Modèles
    (
        "Paradigme Objet",
        "Dans le paradigme objet, que masquent l'interface et ses opérations ?",
        "L'implémentation interne et les données/attributs internes (principe d'encapsulation)."
    ),
    (
        "Paradigme Objet",
        "Dans le paradigme objet, à quoi correspondent les données et les attributs internes de l'objet ?",
        "À l'état interne encapsulé / à l'implémentation cachée de l'objet."
    ),
    (
        "Paradigme Objet",
        "Dans l'analogie « voiture » à quoi correspondent les données et les attributs internes de l'objet ?",
        "Au moteur / aux composants internes cachés sous le capot."
    ),
    (
        "Paradigme Objet",
        "Dans le paradigme objet, quel est le point de vue du concepteur/architecte du système ?",
        "La structure interne, l'implémentation, les performances, les couches et la modularité."
    ),
    (
        "Paradigme Objet",
        "Dans le paradigme objet, quel est le point de vue de l'utilisateur du système ?",
        "L'interface et les opérations exposées, sans dépendre de l'implémentation interne."
    ),
    (
        "Paradigme Objet",
        "Comment définit-on la notion de Modèle dans le cas du paradigme objet et des SGBD relationnel ?",
        "Une vue simplifiée (abstraction) de la réalité ou du système."
    ),
    (
        "Paradigme Objet",
        "Comment qualifie-t-on une vue simplifiée de la réalité ou du système ?",
        "Un modèle (ou une abstraction)."
    ),
    (
        "Paradigme Objet",
        "Expliquez la différence entre la vue logique et la vue physique d'un système.",
        "Vue logique : structure abstraite perçue (tables, modèle). Vue physique : stockage réel et exécution sur machine (blocs disque, fichiers, index, mémoire)."
    ),
    (
        "Paradigme Objet",
        "Pourquoi faut-il distinguer le point de vue de l'utilisateur de celui du concepteur/administrateur du système ?",
        "Pour simplifier l'usage (abstraction/encapsulation) et pouvoir faire évoluer/optimiser l'interne sans casser l'interface."
    ),

    # Recherche & Index
    (
        "Recherche & Index",
        "Quelle est la différence fondamentale de nature entre la recherche par mots-clés et la recherche par similarité vectorielle ?",
        "La recherche par mots-clés est déterministe ; la recherche par similarité vectorielle est probabiliste (proximité/similarité)."
    ),
    (
        "Recherche & Index",
        "La recherche par mots-clés est-elle probabiliste ? La recherche par similarité vectorielle est-elle probabiliste ?",
        "Mots-clés : non (déterministe). Similarité vectorielle : oui (probabiliste)."
    ),
    (
        "Recherche & Index",
        "Quel type de recherche est déterministe ?",
        "La recherche par mots-clés."
    ),
    (
        "Recherche & Index",
        "Comment accélérer les recherches ?",
        "En utilisant l'indexation (et des structures adaptées comme B-tree, Hash, tri ou HNSW)."
    ),
    (
        "Recherche & Index",
        "À quoi sert l'indexation ?",
        "À accélérer l'accès aux données sans parcourir séquentiellement tout l'ensemble."
    ),
    (
        "Recherche & Index",
        "Citez une analogie de l'indexation.",
        "L'index (ou la table des matières) d'un livre."
    ),
    (
        "Index",
        "Citez 3 mécanismes d'indexation.",
        "B-tree, Hash, Tri (et en vectoriel : HNSW)."
    ),
    (
        "Index",
        "Comment les mécanismes d'indexation peuvent-ils améliorer les recherches ?",
        "En structurant/triant/hachant les clés pour cibler directement les données et réduire les accès/comparaisons."
    ),

    # Historique SGBD
    (
        "Historique SGBD",
        "Quels modèles de bases de données caractérisent la période des SGBD navigationnels (1960-1970) ?",
        "Les modèles hiérarchique et réseau."
    ),
    (
        "Historique SGBD",
        "Que signifie l'acronyme ACID ?",
        "Atomicité, Cohérence, Isolation, Durabilité."
    ),
    (
        "Historique SGBD",
        "À quel mode d'interaction s'appliquent les propriétés ACID ?",
        "Aux transactions (mode transactionnel)."
    ),
    (
        "Historique SGBD",
        "Citez un exemple de SGBD relationnel.",
        "PostgreSQL, MySQL ou Oracle."
    ),
    (
        "Historique SGBD",
        "Que signifie l'acronyme NoSQL ?",
        "Not Only SQL."
    ),
    (
        "Historique SGBD",
        "À quels modèles de stockage correspond NoSQL ?",
        "Clé-Valeur (Key-Value), Colonnes, Graphe (et documents)."
    ),
    (
        "Historique SGBD",
        "À quels modèles de stockage correspond le NewSQL ?",
        "Au modèle relationnel / SQL (avec montée en charge et propriétés transactionnelles)."
    ),
    (
        "Historique SGBD",
        "Citez un exemple de SGBD NoSQL.",
        "Un SGBD Clé-Valeur, Colonnes ou Graphe (ex. : base Key-Value / Document / Graphe)."
    ),

    # Vectoriel
    (
        "Vectoriel",
        "Quelle approche permet la vectorisation contextuelle du contenu dans les bases de données vectorielles ?",
        "Les embeddings et les Transformers."
    ),
    (
        "Vectoriel",
        "Quelle est la différence entre recherche par mots-clés et recherche par similarité vectorielle ?",
        "Mots-clés : déterministe / correspondance exacte. Similarité vectorielle : probabiliste / proximité dans l'espace vectoriel."
    ),
    (
        "Vectoriel",
        "Citez un algorithme d'indexation vectorielle.",
        "HNSW (Hierarchical Navigable Small World)."
    ),
    (
        "Vectoriel",
        "Que signifie l'acronyme HNSW ?",
        "Hierarchical Navigable Small World."
    ),
    (
        "Vectoriel",
        "Quel est le rôle de HNSW ?",
        "Indexer et accélérer la recherche de voisins proches (similarité vectorielle) via un graphe hiérarchique."
    ),
    (
        "Vectoriel",
        "Citez un exemple de SGBD vectoriel.",
        "Weaviate, Chroma ou pgvector."
    ),

    # Architecture Physique
    (
        "Architecture Physique",
        "Dans l'architecture des flux d'Entrées/Sorties (I/O), quel rôle joue le composant situé entre le disque et la mémoire principale ?",
        "Il sert d'intermédiaire (Buffer) pour atténuer les écarts de temps de réponse et réduire les I/O disques."
    ),
    (
        "Architecture Physique",
        "À quoi sert la mémoire tampon (Buffer) ?",
        "À mettre en cache des blocs/données entre disque et mémoire vive pour compenser la lenteur des I/O disques."
    ),
    (
        "Architecture Physique",
        "Comment optimiser les I/O disques ?",
        "En utilisant un Buffer/cache, en limitant les accès disque et en utilisant des index."
    ),
    (
        "Architecture Physique",
        "Quel composant sert d'intermédiaire entre le disque et la mémoire principale pour atténuer les écarts de temps de réponse lors des I/O ?",
        "La mémoire tampon (Buffer / Buffer Memory / Buffer Cache)."
    ),

    # Persistance
    (
        "Persistance",
        "Quel est l'avantage du disque dur ?",
        "Il conserve les données de façon persistante (non volatile) après arrêt du programme, redémarrage ou coupure de courant."
    ),
    (
        "Persistance",
        "À quoi correspond la persistance des données ?",
        "À la capacité de conserver des données au-delà de la durée d'exécution du programme qui les a créées."
    ),
    (
        "Persistance",
        "Pourquoi la persistance est-elle nécessaire ?",
        "Parce que les données en mémoire vive / espace mémoire d'un processus sont perdues à la fin du processus ou coupure électrique."
    ),
    (
        "Persistance",
        "Que se passe-t-il lorsque les données restent dans l'espace mémoire d'un processus ?",
        "Elles sont non persistantes et perdues à la fin de l'exécution du processus actif."
    ),
    (
        "Persistance",
        "Est-ce que la persistance est la capacité à stocker des données en mémoire vive uniquement ?",
        "Non : la mémoire vive est volatile ; la persistance conserve les données au-delà de l'exécution du processus."
    ),

    # Adaptation d'impédance
    (
        "Adaptation d'impédance",
        "Quelles sont les performances impliquant une adaptation d'impédance ?",
        "Les écarts de taille, de temps de réponse (latence/I/O) et d'organisation/structure entre disque et mémoire."
    ),
    (
        "Adaptation d'impédance",
        "Est-ce que la différence de langage de programmation utilisé crée un problème d'« impedance mismatch » ?",
        "Non dans le cadre de ce cours : ici le problème porte sur l'écart disque / mémoire (taille, temps de réponse, organisation)."
    ),
    (
        "Adaptation d'impédance",
        "Qu'évoque l'illustration électrique (Vs, Rs, RL, VL) pour l'adaptation d'impédance ?",
        "La nécessité d'adapter deux systèmes aux caractéristiques différentes pour optimiser le transfert/fonctionnement."
    ),

    # Jointure
    (
        "Jointure",
        "Citez 3 algorithmes de jointure physique.",
        "Nested Loop, Hash Join et Merge Join (Sort Merge Join)."
    ),
]


class QuizApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Quiz Objectifs du Cours — Révision")
        self.root.geometry("760x440")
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
        self.lbl_progress.pack(anchor="w", padx=24, pady=(18, 4))

        self.lbl_theme = tk.Label(
            self.root, text="", font=("Segoe UI", 10, "bold"),
            fg="#4ea8de", bg="#141821"
        )
        self.lbl_theme.pack(anchor="w", padx=24)

        self.lbl_question = tk.Label(
            self.root, text="", font=("Segoe UI", 14, "bold"),
            fg="#f1f5f9", bg="#141821", wraplength=710, justify="left"
        )
        self.lbl_question.pack(anchor="w", padx=24, pady=(14, 18))

        self.answer_frame = tk.Frame(
            self.root, bg="#1e2534", highlightbackground="#334155", highlightthickness=1
        )
        self.answer_frame.pack(fill="both", expand=True, padx=24, pady=(0, 18))

        self.lbl_answer = tk.Label(
            self.answer_frame,
            text="Clique sur « Afficher la réponse » pour révéler la correction.",
            font=("Segoe UI", 12), fg="#94a3b8", bg="#1e2534",
            wraplength=680, justify="left"
        )
        self.lbl_answer.pack(anchor="nw", padx=18, pady=16)

        btn_bar = tk.Frame(self.root, bg="#141821")
        btn_bar.pack(fill="x", padx=24, pady=(0, 22))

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

        theme, question, _ = self.current_question
        done = self.total_count - len(self.deck)

        self.lbl_progress.config(text=f"Question {done} / {self.total_count}")
        self.lbl_theme.config(text=f"THÈME : {theme.upper()}")
        self.lbl_question.config(text=question)
        self.lbl_answer.config(
            text="Clique sur le bouton (ou appuie sur Entrée / Espace) pour afficher la réponse.",
            fg="#94a3b8", font=("Segoe UI", 12, "italic")
        )
        self.btn_action.config(text="Afficher la réponse", bg="#2563eb", activebackground="#1d4ed8")

    def _reveal_answer(self):
        _, _, answer = self.current_question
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