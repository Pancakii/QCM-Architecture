import os
import random
import tkinter as tk
from tkinter import messagebox

try:
    import fitz  # PyMuPDF
except ImportError:
    fitz = None

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = None
    ImageTk = None

PDF_PATH = "2026-10-23-1 Quiz Objectifs Du Cours.pdf"
CACHE_DIR = "_pdf_images_cache"

# Ajuste les numéros de pages (1-based) si besoin
PDF_IMAGE_PAGES = {
    "voiture": 3,
    "circuit": 16,
}

# Format : (partie, question, reponse, image_key)
QUESTIONS = [
    (
        "1. Objectif du cours",
        "Quel est l'objectif principal du cours ?",
        "Comprendre la structure interne d'un SGBD et son fonctionnement de l'intérieur (du point de vue du concepteur / architecte, et non simplement de l'utilisateur).",
        None
    ),
    (
        "1. Objectif du cours",
        "Est-ce que concevoir des interfaces graphiques (GUI) destinées aux administrateurs de bases de données est l'objectif principal du cours ?",
        "Non : concevoir des interfaces graphiques (GUI) pour administrateurs n'est pas l'objectif principal du cours.",
        None
    ),
    (
        "1. Objectif du cours",
        "Est-ce que comprendre la structure interne d'un SGBD et son fonctionnement du point de vue du concepteur est l'objectif principal du cours ?",
        "Oui : comprendre la mécanique interne du SGBD (requêtes, mémoire, disque, index, optimisation) est le cœur du cours.",
        None
    ),
    (
        "2. Analogie de la voiture",
        "Qu'évoque cette illustration ?",
        "La séparation nette entre l'Interface (ce que voit/utilise le conducteur : volant, pédales) et l'Implémentation / Mise en œuvre (ce qui se passe sous le capot : moteur, transmission).",
        "voiture"
    ),
    (
        "2. Analogie de la voiture",
        "Dans l'analogie de la voiture, à quoi correspond l'interface utilisateur ?",
        "Au volant, aux pédales et au levier de vitesses (le conducteur n'a pas besoin de connaître l'interne pour conduire).",
        None
    ),
    (
        "2. Analogie de la voiture",
        "Dans l'analogie de la voiture, à quoi correspond la mise en œuvre (Implementation) du système ?",
        "À la mécanique interne cachée derrière l'interface (le moteur, la transmission, le fonctionnement interne).",
        None
    ),
    (
        "2. Analogie de la voiture",
        "Dans l'analogie de la voiture, à quoi correspond le bloc moteur et la transmission interne ?",
        "À l'implémentation / au fonctionnement interne du système.",
        None
    ),
    (
        "2. Analogie de la voiture",
        "Dans l'analogie de la voiture, à quoi correspond le fonctionnement interne du système ?",
        "À la partie implémentation (sous le capot), masquée à l'utilisateur.",
        None
    ),
    (
        "3. Modèle relationnel & Paradigme Objet",
        "Comment définit-on la notion de Modèle (ou comment qualifie-t-on une vue simplifiée de la réalité ou du système) ?",
        "Un modèle : une vue simplifiée de la réalité ou du système (abstraction).",
        None
    ),
    (
        "3. Modèle relationnel & Paradigme Objet",
        "Que représente le modèle relationnel par rapport à la mise en œuvre physique d'un SGBD ?",
        "Une vue logique simplifiée (les tables, lignes/colonnes) qui masque la complexité physique (fichiers, disposition binaire sur disque, gestion des blocs).",
        None
    ),
    (
        "3. Modèle relationnel & Paradigme Objet",
        "Dans un SGBD relationnel, comment est masquée la complexité des composants sous-jacents ?",
        "Par l'abstraction / le modèle logique (tables, requêtes) et la séparation en couches.",
        None
    ),
    (
        "3. Modèle relationnel & Paradigme Objet",
        "Est-ce que les index font partie du modèle relationnel ?",
        "Non : les index ne font pas partie du modèle relationnel (ce sont des structures physiques d'optimisation).",
        None
    ),
    (
        "3. Modèle relationnel & Paradigme Objet",
        "Dans l'analogie « voiture », à quoi correspondent les tables ?",
        "À l'interface simplifiée / vue logique.",
        None
    ),
    (
        "3. Modèle relationnel & Paradigme Objet",
        "Par rapport à l'analogie de la voiture, à quoi correspond la disposition binaire des données sur le disque dur (et les fichiers) ?",
        "À la mécanique interne / implémentation physique (le moteur caché sous le capot).",
        None
    ),
    (
        "3. Modèle relationnel & Paradigme Objet",
        "Dans le paradigme objet, que masquent l'interface et ses opérations ?",
        "L'implémentation et l'encapsulation des données / attributs internes.",
        None
    ),
    (
        "3. Modèle relationnel & Paradigme Objet",
        "Dans le paradigme objet (et l'analogie voiture), à quoi correspondent les données et les attributs internes de l'objet ?",
        "À l'état interne encapsulé / au moteur caché.",
        None
    ),
    (
        "3. Modèle relationnel & Paradigme Objet",
        "Dans le paradigme objet, quel est le point de vue du concepteur / architecte du système ?",
        "Il s'intéresse à la structure interne, l'implémentation, l'efficacité et les couches.",
        None
    ),
    (
        "3. Modèle relationnel & Paradigme Objet",
        "Dans le paradigme objet, quel est le point de vue de l'utilisateur du système ?",
        "Il s'intéresse uniquement à l'interface et aux opérations disponibles.",
        None
    ),
    (
        "3. Modèle relationnel & Paradigme Objet",
        "Expliquez la différence entre la vue logique et la vue physique d'un système.",
        "Vue logique : comment les données et opérations sont structurées et perçues (tables, modèle, requêtes). Vue physique : comment elles sont réellement stockées et exécutées sur la machine (blocs disque, fichiers, index, mémoire, I/O).",
        None
    ),
    (
        "3. Modèle relationnel & Paradigme Objet",
        "Pourquoi faut-il distinguer le point de vue de l'utilisateur de celui du concepteur/administrateur du système ?",
        "Pour garantir l'indépendance, la simplicité d'usage (abstraction/encapsulation) et la liberté d'optimiser en interne sans casser l'interface utilisateur.",
        None
    ),
    (
        "4. Recherche & Indexation",
        "Quelle est la différence fondamentale de nature entre la recherche par mots-clés et la recherche par similarité vectorielle ?",
        "Recherche par mots-clés : déterministe (correspondance exacte / critères explicites). Recherche par similarité vectorielle : probabiliste (proximité dans un espace vectoriel / score de similarité).",
        None
    ),
    (
        "4. Recherche & Indexation",
        "La recherche par mots-clés est-elle probabiliste ? La recherche par similarité vectorielle est-elle probabiliste ?",
        "Mots-clés : non (déterministe). Similarité vectorielle : oui (probabiliste).",
        None
    ),
    (
        "4. Recherche & Indexation",
        "Quel type de recherche est déterministe ?",
        "La recherche par mots-clés.",
        None
    ),
    (
        "4. Recherche & Indexation",
        "Comment accélérer les recherches et à quoi sert l'indexation ?",
        "L'indexation permet d'éviter un parcours exhaustif des données et d'accéder plus rapidement aux informations pertinentes.",
        None
    ),
    (
        "4. Recherche & Indexation",
        "Citez une analogie de l'indexation.",
        "L'index (ou la table des matières) d'un livre qui renvoie directement aux bonnes pages sans tout relire.",
        None
    ),
    (
        "4. Recherche & Indexation",
        "Citez 3 mécanismes d'indexation.",
        "B-tree, Hash, Tri (et en vectoriel : HNSW).",
        None
    ),
    (
        "4. Recherche & Indexation",
        "Comment les mécanismes d'indexation peuvent-ils améliorer les recherches ?",
        "En structurant/triant/hachant les clés pour cibler directement les données sans parcours séquentiel complet.",
        None
    ),
    (
        "5. Historique des SGBD",
        "Quels supports/modèles caractérisent la période 1950–1960 ?",
        "Les fichiers (cartes/bandes perforées, bandes magnétiques).",
        None
    ),
    (
        "5. Historique des SGBD",
        "Quels modèles de bases de données caractérisent la période des SGBD navigationnels (1960–1970) ?",
        "Les modèles hiérarchique et réseau.",
        None
    ),
    (
        "5. Historique des SGBD",
        "Que signifie l'acronyme ACID et à quel mode d'interaction s'applique-t-il ?",
        "Atomicité, Cohérence, Isolation, Durabilité — s'applique au mode transactionnel (transactions).",
        None
    ),
    (
        "5. Historique des SGBD",
        "Citez un exemple de SGBD relationnel (1970–1990).",
        "PostgreSQL, MySQL ou Oracle.",
        None
    ),
    (
        "5. Historique des SGBD",
        "Que signifie l'acronyme NoSQL (2000–2010) et à quels modèles de stockage correspond-il ?",
        "Not Only SQL — Clé-Valeur (Key-Value), Colonnes, Graphe (et documents).",
        None
    ),
    (
        "5. Historique des SGBD",
        "À quoi correspond le NewSQL (~2020) ?",
        "Au retour de SQL / modèle relationnel avec montée en charge et propriétés transactionnelles modernes.",
        None
    ),
    (
        "6. Bases de données vectorielles",
        "Quelle approche permet la vectorisation contextuelle du contenu dans les bases de données vectorielles ?",
        "Les embeddings et les Transformers.",
        None
    ),
    (
        "6. Bases de données vectorielles",
        "Quelle est la différence entre recherche par mots-clés et recherche par similarité vectorielle ?",
        "Recherche déterministe par mots-clés vs recherche probabiliste par similarité vectorielle (proximité sémantique/vectorielle).",
        None
    ),
    (
        "6. Bases de données vectorielles",
        "Citez un algorithme d'indexation vectorielle, la signification de son acronyme et son rôle.",
        "HNSW (Hierarchical Navigable Small World) : structure de graphe multi-couches permettant une recherche rapide des plus proches voisins approximatifs (ANN).",
        None
    ),
    (
        "6. Bases de données vectorielles",
        "Citez un exemple de SGBD vectoriel.",
        "Weaviate, Chroma ou pgvector.",
        None
    ),
    (
        "7. Architecture Physique & I/O",
        "Quel composant situé entre le disque et la mémoire principale atténue les écarts de temps de réponse lors des I/O ?",
        "La mémoire tampon (Buffer / Buffer Memory / Buffer Cache).",
        None
    ),
    (
        "7. Architecture Physique & I/O",
        "À quoi sert la mémoire tampon (Buffer) dans l'architecture des flux d'Entrées/Sorties (I/O) ?",
        "À servir d'intermédiaire pour atténuer les écarts de temps de réponse (latence disque plus lente que la RAM), réduire les I/O disques et gérer les différences de taille/structure (blocs disque vs mémoire).",
        None
    ),
    (
        "7. Architecture Physique & I/O",
        "Comment optimiser les I/O disques ?",
        "Utiliser le buffer (mise en cache / réutilisation des blocs en mémoire), limiter les accès disque inutiles et utiliser des index / structures adaptées.",
        None
    ),
    (
        "8. Persistance",
        "À quoi correspond la persistance des données ?",
        "À la capacité de conserver des données au-delà de la durée d'exécution du programme (après fermeture de l'application, redémarrage ou coupure de courant).",
        None
    ),
    (
        "8. Persistance",
        "Pourquoi la persistance est-elle nécessaire et que se passe-t-il si les données restent dans l'espace mémoire d'un processus ?",
        "Parce que les données en mémoire vive / espace mémoire d'un processus sont volatiles (perdues à l'arrêt du processus ou coupure électrique).",
        None
    ),
    (
        "8. Persistance",
        "Quel est l'avantage du disque dur ?",
        "La conservation durable / non volatile des données.",
        None
    ),
    (
        "8. Persistance",
        "Est-ce que la persistance consiste à stocker les données uniquement en mémoire vive ?",
        "Non : la mémoire vive est volatile ; la persistance conserve les données au-delà de l'exécution du programme.",
        None
    ),
    (
        "9. Adaptation d'impédance",
        "Qu'évoque cette illustration ?",
        "Circuit électrique avec source (Vs, Rs) et charge (RL, VL) illustrant le transfert et la nécessité d'adaptation entre deux systèmes aux caractéristiques différentes.",
        "circuit"
    ),
    (
        "9. Adaptation d'impédance",
        "Quelles sont les performances impliquant une adaptation d'impédance (Impedance Mismatch) entre mémoire et disque ?",
        "1. Taille (disque >> mémoire vive) ; 2. Temps de réponse (accès mémoire << accès disque / I/O) ; 3. Organisation / structure (blocs disque vs structures en mémoire).",
        None
    ),
    (
        "9. Adaptation d'impédance",
        "Est-ce que la différence de langage de programmation utilisé crée un problème d'« impedance mismatch » dans ce cours ?",
        "Non : dans ce cours, l'adaptation d'impédance porte sur l'écart disque/mémoire et leurs structures/performances, pas sur le langage de programmation.",
        None
    ),
    (
        "10. Jointures physiques",
        "Citez 3 algorithmes de jointure physique.",
        "1. Nested Loop (boucles imbriquées) ; 2. Hash Join (jointure par hachage) ; 3. Merge Join / Sort Merge Join (jointure par tri-fusion).",
        None
    ),
]

PARTIES = list(dict.fromkeys(q[0] for q in QUESTIONS))


def extract_pdf_images(pdf_path: str, cache_dir: str, max_height: int = 340):
    """Extrait les pages du PDF en haute netteté et retourne un dict d'images Tkinter."""
    loaded_images = {}
    if fitz is None or not os.path.exists(pdf_path):
        return loaded_images

    os.makedirs(cache_dir, exist_ok=True)
    doc = fitz.open(pdf_path)
    try:
        for key, page_num in PDF_IMAGE_PAGES.items():
            page_index = page_num - 1
            if 0 <= page_index < len(doc):
                page = doc[page_index]
                pix = page.get_pixmap(dpi=180)
                png_path = os.path.join(cache_dir, f"page_{page_num}_{key}.png")
                pix.save(png_path)

                if Image is not None and ImageTk is not None:
                    pil_img = Image.open(png_path)
                    if pil_img.height > max_height:
                        ratio = max_height / pil_img.height
                        new_size = (int(pil_img.width * ratio), max_height)
                        pil_img = pil_img.resize(new_size, Image.Resampling.LANCZOS)
                    loaded_images[key] = ImageTk.PhotoImage(pil_img)
                else:
                    img = tk.PhotoImage(file=png_path)
                    factor = max(1, img.height() // max_height)
                    if factor > 1:
                        img = img.subsample(factor, factor)
                    loaded_images[key] = img
    finally:
        doc.close()

    return loaded_images


class QuizApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Quiz Objectifs du Cours — Révision par parties")
        self.root.geometry("960x780")
        self.root.configure(bg="#141821")

        self.images = extract_pdf_images(PDF_PATH, CACHE_DIR)
        self.party_vars = {}
        self.deck = []
        self.current_question = None
        self.answer_visible = False
        self.total_count = 0

        self._build_ui()
        self._start_selected_parties()

    def _build_ui(self):
        selector_frame = tk.LabelFrame(
            self.root, text=" Choisis les parties du cours à réviser (choix multiple) ",
            font=("Segoe UI", 10, "bold"), fg="#93c5fd", bg="#1b2232",
            bd=1, relief="groove", padx=12, pady=8
        )
        selector_frame.pack(fill="x", padx=20, pady=(12, 8))

        checks_grid = tk.Frame(selector_frame, bg="#1b2232")
        checks_grid.pack(fill="x")

        for idx, party in enumerate(PARTIES):
            var = tk.BooleanVar(value=True)
            self.party_vars[party] = var
            cb = tk.Checkbutton(
                checks_grid, text=party, variable=var,
                font=("Segoe UI", 10), fg="#f1f5f9", bg="#1b2232",
                selectcolor="#0f172a", activebackground="#1b2232",
                activeforeground="#ffffff", highlightthickness=0
            )
            cb.grid(row=idx // 2, column=idx % 2, sticky="w", padx=12, pady=2)

        sel_btns = tk.Frame(selector_frame, bg="#1b2232")
        sel_btns.pack(fill="x", pady=(8, 2))

        tk.Button(
            sel_btns, text="Tout cocher", command=self._select_all,
            font=("Segoe UI", 9, "bold"), bg="#334155", fg="#e2e8f0",
            relief="flat", padx=10, pady=4, cursor="hand2"
        ).pack(side="left", padx=(12, 6))

        tk.Button(
            sel_btns, text="Tout décocher", command=self._deselect_all,
            font=("Segoe UI", 9), bg="#334155", fg="#e2e8f0",
            relief="flat", padx=10, pady=4, cursor="hand2"
        ).pack(side="left", padx=(0, 12))

        tk.Button(
            sel_btns, text="Appliquer / Lancer le tirage", command=self._start_selected_parties,
            font=("Segoe UI", 9, "bold"), bg="#0284c7", fg="white",
            relief="flat", padx=14, pady=4, cursor="hand2"
        ).pack(side="right", padx=12)

        self.lbl_progress = tk.Label(
            self.root, text="", font=("Segoe UI", 11, "bold"),
            fg="#8fa3bf", bg="#141821"
        )
        self.lbl_progress.pack(anchor="w", padx=24, pady=(8, 2))

        self.lbl_theme = tk.Label(
            self.root, text="", font=("Segoe UI", 10, "bold"),
            fg="#4ea8de", bg="#141821"
        )
        self.lbl_theme.pack(anchor="w", padx=24)

        self.lbl_question = tk.Label(
            self.root, text="", font=("Segoe UI", 13, "bold"),
            fg="#f1f5f9", bg="#141821", wraplength=900, justify="left"
        )
        self.lbl_question.pack(anchor="w", padx=24, pady=(8, 8))

        self.lbl_image = tk.Label(self.root, bg="#ffffff", bd=2, relief="solid")
        self.fallback_canvas = tk.Canvas(
            self.root, width=780, height=210,
            bg="#ffffff", bd=2, relief="solid", highlightthickness=0
        )

        self.answer_frame = tk.Frame(
            self.root, bg="#1e2534", highlightbackground="#334155", highlightthickness=1
        )
        self.answer_frame.pack(fill="both", expand=True, padx=24, pady=(8, 12))

        self.lbl_answer = tk.Label(
            self.answer_frame,
            text="Clique sur « Afficher la réponse » pour révéler la correction.",
            font=("Segoe UI", 12), fg="#94a3b8", bg="#1e2534",
            wraplength=870, justify="left"
        )
        self.lbl_answer.pack(anchor="nw", padx=18, pady=14)

        btn_bar = tk.Frame(self.root, bg="#141821")
        btn_bar.pack(fill="x", padx=24, pady=(0, 16))

        self.btn_action = tk.Button(
            btn_bar, text="Afficher la réponse", command=self._on_action_click,
            font=("Segoe UI", 12, "bold"), bg="#2563eb", fg="white",
            activebackground="#1d4ed8", activeforeground="white",
            relief="flat", padx=20, pady=10, cursor="hand2"
        )
        self.btn_action.pack(side="left")

        self.btn_reset = tk.Button(
            btn_bar, text="Mélanger la sélection", command=self._start_selected_parties,
            font=("Segoe UI", 11), bg="#334155", fg="#e2e8f0",
            activebackground="#475569", activeforeground="white",
            relief="flat", padx=14, pady=10, cursor="hand2"
        )
        self.btn_reset.pack(side="right")

        self.root.bind("<Return>", lambda _e: self._on_action_click())
        self.root.bind("<space>", lambda _e: self._on_action_click())

    def _draw_fallback(self, image_key):
        self.fallback_canvas.delete("all")
        if image_key == "voiture":
            self.fallback_canvas.create_rectangle(40, 45, 250, 145, fill="#f1f5f9", outline="#0f172a", width=2)
            self.fallback_canvas.create_text(145, 95, text="Véhicule\n(Interface : commandes)", font=("Segoe UI", 10, "bold"), fill="#0f172a")
            self.fallback_canvas.create_rectangle(300, 45, 740, 145, fill="#fee2e2", outline="#dc2626", width=2)
            self.fallback_canvas.create_text(520, 95, text="Moteur & Transmission\n(Implementation : mécanique interne cachée)", font=("Segoe UI", 10, "bold"), fill="#991b1b")
            self.fallback_canvas.create_text(390, 180, text="Schéma de secours (PDF non extrait — vérifie le chemin du PDF ou PyMuPDF)", font=("Segoe UI", 9, "italic"), fill="#475569")
        elif image_key == "circuit":
            self.fallback_canvas.create_rectangle(60, 45, 320, 145, fill="#eff6ff", outline="#2563eb", width=2)
            self.fallback_canvas.create_text(190, 95, text="Source : Vs , Rs\nCourant : I", font=("Segoe UI", 11, "bold"), fill="#1e3a8a")
            self.fallback_canvas.create_line(320, 95, 460, 95, arrow=tk.BOTH, fill="#0f172a", width=2)
            self.fallback_canvas.create_rectangle(460, 45, 720, 145, fill="#f0fdf4", outline="#16a34a", width=2)
            self.fallback_canvas.create_text(590, 95, text="Charge : RL , VL\nAdaptation d'impédance", font=("Segoe UI", 11, "bold"), fill="#14532d")
            self.fallback_canvas.create_text(390, 180, text="Schéma de secours (PDF non extrait — vérifie le chemin du PDF ou PyMuPDF)", font=("Segoe UI", 9, "italic"), fill="#475569")

    def _update_image(self, image_key):
        self.lbl_image.pack_forget()
        self.fallback_canvas.pack_forget()

        if not image_key:
            return

        if image_key in self.images:
            self.lbl_image.config(image=self.images[image_key])
            self.lbl_image.pack(before=self.answer_frame, padx=24, pady=(4, 8))
        else:
            self._draw_fallback(image_key)
            self.fallback_canvas.pack(before=self.answer_frame, padx=24, pady=(4, 8))

    def _select_all(self):
        for var in self.party_vars.values():
            var.set(True)

    def _deselect_all(self):
        for var in self.party_vars.values():
            var.set(False)

    def _get_selected_questions(self):
        selected = {party for party, var in self.party_vars.items() if var.get()}
        return [q for q in QUESTIONS if q[0] in selected]

    def _start_selected_parties(self):
        pool = self._get_selected_questions()
        if not pool:
            messagebox.showwarning(
                "Aucune partie sélectionnée",
                "Coche au moins une partie du cours avant de lancer le quiz."
            )
            return

        self.deck = pool.copy()
        random.shuffle(self.deck)
        self.total_count = len(self.deck)
        self._next_question()

    def _next_question(self):
        if not self.deck:
            ans = messagebox.askyesno(
                "Terminé !",
                "Tu as passé toutes les questions des parties sélectionnées.\nVeux-tu relancer un tirage ?"
            )
            if ans:
                self._start_selected_parties()
            return

        self.current_question = self.deck.pop()
        self.answer_visible = False

        party, question, _, image_key = self.current_question
        done = self.total_count - len(self.deck)

        self.lbl_progress.config(text=f"Question {done} / {self.total_count}")
        self.lbl_theme.config(text=party.upper())
        self.lbl_question.config(text=question)
        self._update_image(image_key)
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


if __name__ == "__main__":
    app_root = tk.Tk()
    QuizApp(app_root)
    app_root.mainloop()