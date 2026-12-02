import os
import random
import tkinter as tk
from tkinter import ttk, messagebox

# Tentative d'import pour l'affichage des slides PDF
try:
    import fitz  # PyMuPDF
    from PIL import Image, ImageTk
    PDF_SUPPORT = True
except ImportError:
    PDF_SUPPORT = False

PDF_OBJ = "2026-10-23-1 Quiz Objectifs Du Cours.pdf"
PDF_B1 = "2026-10-25-3 quiz Biblio part 1.pdf"
PDF_B2 = "2026-10-25-2 quiz Biblio part 2.pdf"
PDF_B3 = "2026-10-25-2 quiz Biblio part 3.pdf"

QUESTIONS_OBJECTIFS = [
    # ==========================================
    # 1. OBJECTIF DU COURS
    # ==========================================
    {
        "theme": "Objectifs du cours",
        "titre": "Objectif du cours",
        "question": "Quel est l'objectif principal du cours ?",
        "reponses": [
            "Comprendre la structure interne d'un SGBD du point de vue du concepteur",
            "Concevoir des interfaces graphiques pour les administrateurs de BD",
            "Apprendre la syntaxe avancée de SQL pour les utilisateurs finaux",
            "Installer et configurer des serveurs cloud"
        ],
        "bonne": "Comprendre la structure interne d'un SGBD du point de vue du concepteur",
        "explication": "Le cours porte sur le fonctionnement interne d'un SGBD du point de vue du concepteur (et non de l'utilisateur)."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Objectif du cours",
        "question": "Est-ce que concevoir des interfaces graphiques destinées aux administrateurs de bases de données est l'objectif principal du cours ?",
        "reponses": ["Non", "Oui"],
        "bonne": "Non",
        "explication": "L'objectif principal est de comprendre la structure interne d'un SGBD."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Objectif du cours",
        "question": "Est-ce que comprendre la structure interne d'un SGBD et son fonctionnement du point de vue du concepteur est l'objectif principal du cours ?",
        "reponses": ["Oui, c'est exactement l'objectif", "Non"],
        "bonne": "Oui, c'est exactement l'objectif",
        "explication": "C'est exactement l'objectif du cours."
    },

    # ==========================================
    # 2. ANALOGIE DE LA VOITURE
    # ==========================================
    {
        "theme": "Objectifs du cours",
        "titre": "Analogie de la voiture",
        "question": "Qu'évoque cette illustration ?",
        "reponses": [
            "La séparation interface / implémentation",
            "L'adaptation d'impédance",
            "La persistance des données",
            "Le modèle navigationnel"
        ],
        "bonne": "La séparation interface / implémentation",
        "explication": "« A driver doesn't care of engine's internal working. He only knows the interface. »",
        "pdf": PDF_OBJ, "page": 2
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Analogie de la voiture",
        "question": "Dans l'analogie de la voiture, à quoi correspond l'interface utilisateur ?",
        "reponses": [
            "Au poste de conduite : volant, pédales, levier de vitesse (la spécification)",
            "Au moteur et à la mécanique (le body)",
            "À la transmission interne",
            "Au réservoir de carburant"
        ],
        "bonne": "Au poste de conduite : volant, pédales, levier de vitesse (la spécification)",
        "explication": "Le conducteur interagit uniquement avec le poste de conduite (l'interface)."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Analogie de la voiture",
        "question": "Dans l'analogie de la voiture, à quoi correspond la mise en œuvre (Implementation) du système ?",
        "reponses": [
            "Au moteur et à la mécanique (le « body »)",
            "Au volant et aux pédales",
            "Au tableau de bord",
            "Au permis de conduire"
        ],
        "bonne": "Au moteur et à la mécanique (le « body »)",
        "explication": "L'implémentation correspond à la mécanique interne (le body)."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Analogie de la voiture",
        "question": "Dans l'analogie de la voiture, à quoi correspondent le bloc moteur et la transmission interne ?",
        "reponses": [
            "À l'implémentation, cachée au conducteur",
            "À l'interface utilisateur",
            "Au modèle relationnel",
            "À la vue logique"
        ],
        "bonne": "À l'implémentation, cachée au conducteur",
        "explication": "Le conducteur n'a pas besoin de connaître le bloc moteur ni la transmission pour conduire."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Analogie de la voiture",
        "question": "Dans l'analogie de la voiture, à quoi correspond le fonctionnement interne du système ?",
        "reponses": [
            "Au moteur sous le capot, que le conducteur n'a pas besoin de connaître",
            "Au volant et au levier de vitesse",
            "Aux panneaux de signalisation",
            "À la carrosserie"
        ],
        "bonne": "Au moteur sous le capot, que le conducteur n'a pas besoin de connaître",
        "explication": "Tout ce qui est sous le capot représente le fonctionnement interne (implémentation)."
    },

    # ==========================================
    # 3. MODÈLE RELATIONNEL
    # ==========================================
    {
        "theme": "Objectifs du cours",
        "titre": "Modèle relationnel",
        "question": "Que représente le modèle relationnel par rapport à la mise en œuvre physique d'un SGBD ?",
        "reponses": [
            "Une vue simplifiée : l'interface (derrière se trouvent les fichiers sur disque)",
            "La disposition binaire exacte des données sur le disque",
            "Le pilote du disque dur",
            "Le gestionnaire de mémoire vive"
        ],
        "bonne": "Une vue simplifiée : l'interface (derrière se trouvent les fichiers sur disque)",
        "explication": "Le modèle relationnel expose des tables (l'interface) qui masquent les fichiers physiques."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Modèle relationnel",
        "question": "Dans un SGBD relationnel, comment est masquée la complexité des composants sous-jacents ?",
        "reponses": [
            "Par l'encapsulation et un système en couches (l'utilisateur ne voit que des tables et parle en SQL)",
            "En supprimant les fichiers sur disque",
            "En interdisant les requêtes complexes",
            "En stockant tout dans la RAM"
        ],
        "bonne": "Par l'encapsulation et un système en couches (l'utilisateur ne voit que des tables et parle en SQL)",
        "explication": "Requêtes, mémoire et disques restent cachés derrière les couches du SGBD."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Modèle relationnel",
        "question": "Est-ce que les index font partie du modèle relationnel ?",
        "reponses": [
            "Non, ils relèvent de la conception physique",
            "Oui, ils font partie du modèle logique",
            "Oui, chaque colonne est un index",
            "Non, ils n'existent pas dans les SGBD relationnels"
        ],
        "bonne": "Non, ils relèvent de la conception physique",
        "explication": "Ils relèvent de l'étape 'Physical design / Select index' chez Lightstone."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Modèle relationnel",
        "question": "Par rapport à l'analogie de la voiture, à quoi correspond la disposition binaire des données sur le disque dur ?",
        "reponses": [
            "Au moteur (l'implémentation)",
            "Au volant et aux pédales (l'interface)",
            "Au conducteur",
            "À la route"
        ],
        "bonne": "Au moteur (l'implémentation)",
        "explication": "La disposition binaire sur disque est l'implémentation interne, comme le moteur."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Modèle relationnel",
        "question": "Dans l'analogie « voiture », à quoi correspondent les tables ?",
        "reponses": [
            "Au volant et aux pédales (l'interface)",
            "Au moteur (l'implémentation)",
            "À la transmission interne",
            "Au carburant"
        ],
        "bonne": "Au volant et aux pédales (l'interface)",
        "explication": "Les tables sont l'interface exposée à l'utilisateur."
    },

    # ==========================================
    # 4. PARADIGME OBJET & MODÈLES
    # ==========================================
    {
        "theme": "Objectifs du cours",
        "titre": "Paradigme objet & Modèles",
        "question": "Dans le paradigme objet, que masquent l'interface et ses opérations ?",
        "reponses": [
            "Les données et attributs internes de l'objet (encapsulation)",
            "Le nom des méthodes publiques",
            "Les autres objets du système",
            "Les requêtes SQL"
        ],
        "bonne": "Les données et attributs internes de l'objet (encapsulation)",
        "explication": "L'encapsulation cache les données et attributs internes derrière les opérations de l'interface."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Paradigme objet & Modèles",
        "question": "Dans le paradigme objet, à quoi correspondent les données et les attributs internes de l'objet ?",
        "reponses": [
            "À l'état interne de l'objet, son implémentation",
            "À son interface publique",
            "À la vue utilisateur",
            "À la spécification"
        ],
        "bonne": "À l'état interne de l'objet, son implémentation",
        "explication": "Les attributs internes constituent l'état interne et l'implémentation de l'objet."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Paradigme objet & Modèles",
        "question": "Dans l'analogie « voiture », à quoi correspondent les données et les attributs internes de l'objet ?",
        "reponses": [
            "Au moteur",
            "Au volant",
            "Aux pédales",
            "Au conducteur"
        ],
        "bonne": "Au moteur",
        "explication": "Comme le moteur, ils font partie de l'implémentation cachée."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Paradigme objet & Modèles",
        "question": "Dans le paradigme objet, quel est le point de vue du concepteur/architecte du système ?",
        "reponses": [
            "L'intérieur : comment le système est construit et fonctionne",
            "L'interface seulement : les opérations qu'il peut appeler",
            "Uniquement l'ergonomie visuelle",
            "Uniquement les tables SQL"
        ],
        "bonne": "L'intérieur : comment le système est construit et fonctionne",
        "explication": "Le concepteur/architecte s'intéresse à la construction interne du système."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Paradigme objet & Modèles",
        "question": "Dans le paradigme objet, quel est le point de vue de l'utilisateur du système ?",
        "reponses": [
            "L'interface seulement : les opérations qu'il peut appeler",
            "L'intérieur : la structure mémoire des attributs",
            "Le code source du noyau",
            "Les blocs disque"
        ],
        "bonne": "L'interface seulement : les opérations qu'il peut appeler",
        "explication": "L'utilisateur ne voit et n'utilise que l'interface exposée."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Paradigme objet & Modèles",
        "question": "Comment définit-on la notion de Modèle dans le cas du paradigme objet et des SGBD relationnels ?",
        "reponses": [
            "Une vue simplifiée du système, exposée par une interface (ex: les tables pour le relationnel)",
            "Le stockage binaire exact sur le disque",
            "Un algorithme de tri en mémoire",
            "Un langage de programmation"
        ],
        "bonne": "Une vue simplifiée du système, exposée par une interface (ex: les tables pour le relationnel)",
        "explication": "Un modèle est une vue simplifiée exposée via une interface."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Paradigme objet & Modèles",
        "question": "Comment qualifie-t-on une vue simplifiée de la réalité ou du système ?",
        "reponses": [
            "Un modèle (une abstraction)",
            "Une implémentation",
            "Un buffer",
            "Une persistance"
        ],
        "bonne": "Un modèle (une abstraction)",
        "explication": "Une vue simplifiée de la réalité s'appelle un modèle ou une abstraction."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Paradigme objet & Modèles",
        "question": "Quelle est la différence entre la vue logique et la vue physique d'un système ?",
        "reponses": [
            "Vue logique : ce que voit l'utilisateur (tables, fichiers, mode utilisateur) ; Vue physique : réalité du stockage (blocs disque, descripteurs, mode noyau)",
            "Vue logique : les blocs disque ; Vue physique : les tables SQL",
            "Vue logique : le matériel ; Vue physique : le logiciel",
            "Il n'y a aucune différence"
        ],
        "bonne": "Vue logique : ce que voit l'utilisateur (tables, fichiers, mode utilisateur) ; Vue physique : réalité du stockage (blocs disque, descripteurs, mode noyau)",
        "explication": "La vue logique est en mode utilisateur (abstrait), la vue physique en mode noyau (blocs réels)."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Paradigme objet & Modèles",
        "question": "Pourquoi faut-il distinguer le point de vue de l'utilisateur de celui du concepteur/administrateur du système ?",
        "reponses": [
            "L'utilisateur n'a besoin que de l'interface ; le concepteur doit connaître l'intérieur pour optimiser (index, I/O, buffers) et changer l'implémentation sans impacter l'utilisateur",
            "Pour empêcher l'utilisateur d'écrire des requêtes SQL",
            "Parce que le concepteur n'utilise pas d'ordinateur",
            "Pour ralentir les accès disque"
        ],
        "bonne": "L'utilisateur n'a besoin que de l'interface ; le concepteur doit connaître l'intérieur pour optimiser (index, I/O, buffers) et changer l'implémentation sans impacter l'utilisateur",
        "explication": "Cette séparation garantit l'indépendance entre l'interface utilisateur et les optimisations internes."
    },

    # ==========================================
    # 5. RECHERCHE & INDEXATION
    # ==========================================
    {
        "theme": "Objectifs du cours",
        "titre": "Recherche & Indexation",
        "question": "Quelle est la différence fondamentale de nature entre la recherche par mots-clés et la recherche par similarité vectorielle ?",
        "reponses": [
            "Mots-clés : déterministe ; Similarité vectorielle : probabiliste",
            "Mots-clés : probabiliste ; Similarité vectorielle : déterministe",
            "Les deux sont déterministes",
            "Les deux sont probabilistes"
        ],
        "bonne": "Mots-clés : déterministe ; Similarité vectorielle : probabiliste",
        "explication": "Mots-clés = déterministe ; similarité vectorielle = probabiliste."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Recherche & Indexation",
        "question": "La recherche par mots-clés est-elle probabiliste ?",
        "reponses": ["Non, elle est déterministe", "Oui, elle est probabiliste"],
        "bonne": "Non, elle est déterministe",
        "explication": "La recherche par mots-clés repose sur une correspondance exacte (déterministe)."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Recherche & Indexation",
        "question": "La recherche par similarité vectorielle est-elle probabiliste ?",
        "reponses": ["Oui", "Non, elle est déterministe"],
        "bonne": "Oui",
        "explication": "La recherche par similarité vectorielle évalue une proximité sémantique (probabiliste)."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Recherche & Indexation",
        "question": "Quel type de recherche est déterministe ?",
        "reponses": [
            "La recherche par mots-clés",
            "La recherche par similarité vectorielle",
            "La recherche par embeddings",
            "La recherche HNSW"
        ],
        "bonne": "La recherche par mots-clés",
        "explication": "C'est la recherche par mots-clés qui est déterministe."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Recherche & Indexation",
        "question": "Comment accélérer les recherches ?",
        "reponses": [
            "Par l'indexation",
            "En supprimant le buffer",
            "En faisant un parcours séquentiel complet",
            "En désactivant la persistance"
        ],
        "bonne": "Par l'indexation",
        "explication": "L'indexation est le mécanisme clé pour accélérer les recherches."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Recherche & Indexation",
        "question": "À quoi sert l'indexation ?",
        "reponses": [
            "À retrouver une donnée directement à partir d'une clé (recherche associative) sans tout parcourir",
            "À chiffrer les données sur le disque",
            "À compresser les tables SQL",
            "À créer des interfaces graphiques"
        ],
        "bonne": "À retrouver une donnée directement à partir d'une clé (recherche associative) sans tout parcourir",
        "explication": "Elle évite le parcours séquentiel en permettant un accès direct par clé."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Recherche & Indexation",
        "question": "Citez une analogie de l'indexation :",
        "reponses": [
            "L'index à la fin d'un livre",
            "Le moteur d'une voiture",
            "Un circuit électrique",
            "Une mémoire vive"
        ],
        "bonne": "L'index à la fin d'un livre",
        "explication": "Comme l'index d'un livre, il permet d'aller directement à la bonne page sans tout lire."
    },

    # ==========================================
    # 6. NOSQL & NEWSQL
    # ==========================================
    {
        "theme": "Objectifs du cours",
        "titre": "NoSQL & NewSQL",
        "question": "Que signifie l'acronyme NoSQL ?",
        "reponses": [
            "Not only SQL",
            "No SQL at all",
            "New Object SQL",
            "Network of SQL"
        ],
        "bonne": "Not only SQL",
        "explication": "NoSQL signifie « Not only SQL »."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "NoSQL & NewSQL",
        "question": "À quels modèles de stockage correspond NoSQL ?",
        "reponses": [
            "Clé-valeur, colonnes, graphe (et document)",
            "Hiérarchique et réseau",
            "Tables relationnelles ACID uniquement",
            "Cartes perforées et bandes magnétiques"
        ],
        "bonne": "Clé-valeur, colonnes, graphe (et document)",
        "explication": "Les 4 grandes familles NoSQL sont Clé-valeur, Colonnes, Graphe et Document."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "NoSQL & NewSQL",
        "question": "À quels modèles de stockage correspond le NewSQL ?",
        "reponses": [
            "Le retour de SQL (vers 2020) : relationnel et ACID, avec la scalabilité des systèmes distribués du NoSQL",
            "Uniquement des bases clé-valeur sans schéma",
            "Des bases hiérarchiques des années 1960",
            "Des fichiers plats non indexés"
        ],
        "bonne": "Le retour de SQL (vers 2020) : relationnel et ACID, avec la scalabilité des systèmes distribués du NoSQL",
        "explication": "NewSQL combine relationnel/ACID et scalabilité horizontale distribuée."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "NoSQL & NewSQL",
        "question": "Citez un exemple de SGBD NoSQL :",
        "reponses": [
            "MongoDB, Redis, Cassandra, Neo4j",
            "PostgreSQL, MySQL, Oracle",
            "Weaviate, Chroma",
            "Excel, Access"
        ],
        "bonne": "MongoDB, Redis, Cassandra, Neo4j",
        "explication": "MongoDB (document), Redis (clé-valeur), Cassandra (colonnes), Neo4j (graphe)."
    },

    # ==========================================
    # 7. BASES DE DONNÉES VECTORIELLES
    # ==========================================
    {
        "theme": "Objectifs du cours",
        "titre": "Bases de données vectorielles",
        "question": "Quelle approche permet la vectorisation contextuelle du contenu dans les bases de données vectorielles ?",
        "reponses": [
            "Les embeddings produits par des Transformers",
            "Les requêtes SQL JOIN",
            "Les arbres B-tree",
            "La normalisation en 3NF"
        ],
        "bonne": "Les embeddings produits par des Transformers",
        "explication": "Les Transformers génèrent des embeddings (vecteurs contextuels)."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Bases de données vectorielles",
        "question": "Quelle est la différence entre recherche par mots-clés et recherche par similarité vectorielle ?",
        "reponses": [
            "Correspondance exacte et déterministe d'un côté ; proximité sémantique entre vecteurs (probabiliste) de l'autre",
            "La recherche par mots-clés utilise des vecteurs et la vectorielle utilise SQL",
            "Aucune différence",
            "La recherche vectorielle ne fonctionne que sur des entiers"
        ],
        "bonne": "Correspondance exacte et déterministe d'un côté ; proximité sémantique entre vecteurs (probabiliste) de l'autre",
        "explication": "L'une cherche l'exactitude (déterministe), l'autre la proximité de sens (probabiliste)."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Bases de données vectorielles",
        "question": "Citez un algorithme d'indexation vectorielle :",
        "reponses": ["HNSW", "Nested Loop", "QuickSort", "Bubble Sort"],
        "bonne": "HNSW",
        "explication": "HNSW est l'algorithme d'indexation vectorielle vu en cours."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Bases de données vectorielles",
        "question": "Que signifie l'acronyme HNSW ?",
        "reponses": [
            "Hierarchical Navigable Small World",
            "High-speed Network Search Weight",
            "Hash Node Storage Web",
            "Hybrid Neural SQL Wrapper"
        ],
        "bonne": "Hierarchical Navigable Small World",
        "explication": "HNSW = Hierarchical Navigable Small World."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Bases de données vectorielles",
        "question": "Quel est le rôle de HNSW ?",
        "reponses": [
            "Index vectoriel : un graphe à plusieurs niveaux qui trouve vite les plus proches voisins d'un vecteur sans comparer avec tous",
            "Exécuter des transactions ACID",
            "Gérer la mémoire tampon du disque",
            "Compresser les fichiers JSON"
        ],
        "bonne": "Index vectoriel : un graphe à plusieurs niveaux qui trouve vite les plus proches voisins d'un vecteur sans comparer avec tous",
        "explication": "Le graphe multiniveau permet une recherche rapide des plus proches voisins."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Bases de données vectorielles",
        "question": "Citez un exemple de SGBD vectoriel :",
        "reponses": [
            "Weaviate, Chroma, pgvector",
            "MySQL, Oracle",
            "Neo4j, Cassandra",
            "Redis, MongoDB"
        ],
        "bonne": "Weaviate, Chroma, pgvector",
        "explication": "Weaviate, Chroma et pgvector sont les 3 produits cités dans le cours."
    },

    # ==========================================
    # 8. ARCHITECTURE PHYSIQUE (I/O) & INDEX
    # ==========================================
    {
        "theme": "Objectifs du cours",
        "titre": "Architecture physique (I/O) & Index",
        "question": "Dans l'architecture des flux d'Entrées/Sorties (I/O), quel rôle joue le composant situé entre le disque et la mémoire principale ?",
        "reponses": [
            "C'est la mémoire tampon (buffer) : il joue le rôle d'intermédiaire",
            "C'est le compilateur SQL",
            "C'est le processeur",
            "C'est le réseau Ethernet"
        ],
        "bonne": "C'est la mémoire tampon (buffer) : il joue le rôle d'intermédiaire",
        "explication": "Le buffer est placé entre le disque et la mémoire principale (Main Memory)."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Architecture physique (I/O) & Index",
        "question": "À quoi sert la mémoire tampon (Buffer) ?",
        "reponses": [
            "À garder en mémoire les blocs déjà lus pour éviter de relire le disque et amortir l'écart de temps de réponse",
            "À assurer la persistance en cas de coupure de courant",
            "À remplacer le disque dur",
            "À traduire le SQL en binaire"
        ],
        "bonne": "À garder en mémoire les blocs déjà lus pour éviter de relire le disque et amortir l'écart de temps de réponse",
        "explication": "Il limite les accès disque coûteux et amortit l'écart de vitesse."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Architecture physique (I/O) & Index",
        "question": "Comment optimiser les I/O disques ?",
        "reponses": [
            "Buffer (cache), index, lecture par blocs, moins d'accès disque (bon plan d'exécution, bon algorithme de jointure)",
            "En faisant uniquement des parcours séquentiels",
            "En désactivant le buffer",
            "En écrivant octet par octet sans cache"
        ],
        "bonne": "Buffer (cache), index, lecture par blocs, moins d'accès disque (bon plan d'exécution, bon algorithme de jointure)",
        "explication": "Tout vise à minimiser le nombre d'accès physiques au disque."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Architecture physique (I/O) & Index",
        "question": "Quel composant sert d'intermédiaire entre le disque et la mémoire principale pour atténuer les écarts de temps de réponse lors des I/O ?",
        "reponses": [
            "Le buffer (mémoire tampon)",
            "L'index HNSW",
            "Le modèle relationnel",
            "Le client driver"
        ],
        "bonne": "Le buffer (mémoire tampon)",
        "explication": "Le buffer amortit l'écart de temps de réponse entre le disque et la RAM."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Architecture physique (I/O) & Index",
        "question": "Citez 3 mécanismes d'indexation :",
        "reponses": [
            "Tri, B-tree, Hash (et HNSW pour le vectoriel)",
            "Nested Loop, Merge Join, Hash Join",
            "Stack, Heap, Data",
            "ACID, SQL, NoSQL"
        ],
        "bonne": "Tri, B-tree, Hash (et HNSW pour le vectoriel)",
        "explication": "Les 3 mécanismes classiques sont le Tri, le B-tree et le Hash."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Architecture physique (I/O) & Index",
        "question": "Comment les mécanismes d'indexation peuvent-ils améliorer les recherches ?",
        "reponses": [
            "On accède directement à la clé (logarithmique pour un B-tree, quasi constant pour un hash) au lieu d'un parcours séquentiel : beaucoup moins d'I/O",
            "Ils augmentent la vitesse de rotation du disque dur",
            "Ils suppriment le besoin de mémoire vive",
            "Ils convertissent les tables en graphes"
        ],
        "bonne": "On accède directement à la clé (logarithmique pour un B-tree, quasi constant pour un hash) au lieu d'un parcours séquentiel : beaucoup moins d'I/O",
        "explication": "Éviter le parcours séquentiel réduit drastiquement le nombre d'I/O."
    },

    # ==========================================
    # 9. PERSISTANCE
    # ==========================================
    {
        "theme": "Objectifs du cours",
        "titre": "Persistance",
        "question": "Quel est l'avantage du disque dur ?",
        "reponses": [
            "Il est persistant (et de grande capacité)",
            "Il est plus rapide que la mémoire vive (RAM)",
            "Il est volatile",
            "Il ne nécessite aucun buffer"
        ],
        "bonne": "Il est persistant (et de grande capacité)",
        "explication": "Le disque dur offre persistance et grande capacité de stockage."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Persistance",
        "question": "À quoi correspond la persistance des données ?",
        "reponses": [
            "Conserver les données au-delà de la durée d'exécution du programme qui les a créées",
            "Stocker les données dans la pile (Stack) du processus",
            "Accélérer les requêtes avec un index",
            "Séparer l'interface de l'implémentation"
        ],
        "bonne": "Conserver les données au-delà de la durée d'exécution du programme qui les a créées",
        "explication": "Les données survivent à la fin du programme qui les a créées."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Persistance",
        "question": "Pourquoi la persistance est-elle nécessaire ?",
        "reponses": [
            "Pour que les données survivent à la fermeture de l'application, au redémarrage ou à une coupure de courant",
            "Pour rendre la RAM plus rapide",
            "Pour éviter d'utiliser SQL",
            "Pour réduire la taille des tables"
        ],
        "bonne": "Pour que les données survivent à la fermeture de l'application, au redémarrage ou à une coupure de courant",
        "explication": "Sans persistance, toute fermeture ou coupure de courant entraîne la perte des données."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Persistance",
        "question": "Que se passe-t-il lorsque les données restent dans l'espace mémoire d'un processus ?",
        "reponses": [
            "Elles sont perdues à la fin de son exécution",
            "Elles sont automatiquement écrites sur le disque",
            "Elles survivent à une coupure de courant",
            "Elles deviennent persistantes"
        ],
        "bonne": "Elles sont perdues à la fin de son exécution",
        "explication": "L'espace mémoire d'un processus (RAM) est volatile."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Persistance",
        "question": "Est-ce que la persistance est la capacité à stocker des données en mémoire vive uniquement ?",
        "reponses": [
            "Non, c'est l'inverse : la RAM est volatile, la persistance demande un stockage durable (disque)",
            "Oui, la mémoire vive est persistante"
        ],
        "bonne": "Non, c'est l'inverse : la RAM est volatile, la persistance demande un stockage durable (disque)",
        "explication": "La RAM est volatile ; seul un stockage durable (comme le disque) assure la persistance."
    },

    # ==========================================
    # 10. ADAPTATION D'IMPÉDANCE & JOINTURES
    # ==========================================
    {
        "theme": "Objectifs du cours",
        "titre": "Adaptation d'impédance & Jointures",
        "question": "Quelles sont les différences/performances impliquant une adaptation d'impédance ?",
        "reponses": [
            "Taille (données bien plus grandes que la mémoire), temps de réponse (disque beaucoup plus lent) et organisation (blocs disque vs structures mémoire)",
            "Uniquement le langage de programmation utilisé",
            "La couleur de l'interface et la taille de l'écran",
            "Le nombre de développeurs sur le projet"
        ],
        "bonne": "Taille (données bien plus grandes que la mémoire), temps de réponse (disque beaucoup plus lent) et organisation (blocs disque vs structures mémoire)",
        "explication": "L'impedance mismatch disque/mémoire repose sur ces 3 différences fondamentales."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Adaptation d'impédance & Jointures",
        "question": "Est-ce que la différence de langage de programmation utilisé crée un problème d'« impedance mismatch » disque/mémoire ?",
        "reponses": [
            "Non, le problème vient des différences de taille, de temps de réponse et d'organisation entre mémoire et disque",
            "Oui, c'est la cause principale"
        ],
        "bonne": "Non, le problème vient des différences de taille, de temps de réponse et d'organisation entre mémoire et disque",
        "explication": "Ce n'est pas lié au langage de programmation mais aux caractéristiques physiques disque vs RAM."
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Adaptation d'impédance & Jointures",
        "question": "Qu'évoque cette illustration ?",
        "reponses": [
            "L'adaptation d'impédance (impedance mismatch), empruntée à l'électronique et appliquée à l'écart disque / mémoire",
            "La séparation interface / implémentation",
            "L'indexation par B-tree",
            "Le modèle relationnel"
        ],
        "bonne": "L'adaptation d'impédance (impedance mismatch), empruntée à l'électronique et appliquée à l'écart disque / mémoire",
        "explication": "Source Vs avec Rs branchée sur une charge RL : analogie de l'écart disque / mémoire.",
        "pdf": PDF_OBJ, "page": 15
    },
    {
        "theme": "Objectifs du cours",
        "titre": "Adaptation d'impédance & Jointures",
        "question": "Citez 3 algorithmes de jointure physique :",
        "reponses": [
            "Nested Loop, Merge Join (Sort Merge Join sur disque), Hash Join",
            "Tri, B-tree, Hash",
            "Inner Join, Left Join, Right Join",
            "ACID, NoSQL, NewSQL"
        ],
        "bonne": "Nested Loop, Merge Join (Sort Merge Join sur disque), Hash Join",
        "explication": "Ce sont les 3 algorithmes physiques classiques de jointure."
    }
]

QUESTIONS_BIBLIO_1 = [
    # ==========================================
    # 1. COMPÉTENCES, SOFT SKILLS & DUNNING-KRUGER
    # ==========================================
    {
        "theme": "Biblio Part 1",
        "titre": "Compétences & Soft Skills",
        "question": "Quels sont les 3 types de compétences d'un bon professionnel de l'informatique ?",
        "reponses": [
            "Techniques, organisationnelles et non techniques (Soft Skills)",
            "Matérielles, logicielles et réseau",
            "Logiques, physiques et conceptuelles",
            "Développement, test et déploiement"
        ],
        "bonne": "Techniques, organisationnelles et non techniques (Soft Skills)",
        "explication": "Techniques (langages/frameworks), organisationnelles (gestion de projet) et non techniques (soft skills)."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Compétences & Soft Skills",
        "question": "À quel type de compétence les « Soft Skills » correspondent-elles ?",
        "reponses": ["Compétences non techniques", "Compétences techniques", "Compétences organisationnelles", "Compétences matérielles"],
        "bonne": "Compétences non techniques",
        "explication": "Les Soft Skills sont les compétences non techniques (communication, esprit d'apprentissage, etc.)."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Compétences & Soft Skills",
        "question": "À quel type de compétence correspond l'esprit d'apprentissage (Learning Mindset) ?",
        "reponses": ["Compétences non techniques (Soft Skills)", "Compétences techniques", "Compétences organisationnelles", "Compétences algorithmiques"],
        "bonne": "Compétences non techniques (Soft Skills)",
        "explication": "L'esprit d'apprentissage fait partie des compétences non techniques."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Compétences & Soft Skills",
        "question": "À quel type de compétence correspond la gestion de projet ?",
        "reponses": ["Compétences organisationnelles", "Compétences techniques", "Compétences non techniques", "Compétences système"],
        "bonne": "Compétences organisationnelles",
        "explication": "La gestion de projet relève des compétences organisationnelles."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Compétences & Soft Skills",
        "question": "Qu'est-ce qu'une « Soft Skill » ?",
        "reponses": [
            "Une compétence non technique (communication interpersonnelle, esprit d'apprentissage, savoir-être)",
            "Un langage de programmation de haut niveau",
            "Une méthode de gestion de base de données",
            "Un outil de test unitaire"
        ],
        "bonne": "Une compétence non technique (communication interpersonnelle, esprit d'apprentissage, savoir-être)",
        "explication": "Elles complètent les compétences techniques (hard skills) et organisationnelles."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Compétences & Soft Skills",
        "question": "À quel type de compétence correspond l'effet Dunning-Kruger ?",
        "reponses": ["Compétences non techniques (Soft Skills)", "Compétences techniques", "Compétences organisationnelles", "Compétences réseau"],
        "bonne": "Compétences non techniques (Soft Skills)",
        "explication": "C'est un biais cognitif lié au savoir-être et à la conscience de ses limites."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Compétences & Soft Skills",
        "question": "Qui a dit « Those who cannot remember the past are condemned to repeat it » ?",
        "reponses": ["George Santayana", "Fred Brooks", "C.J. Date", "Abraham Maslow"],
        "bonne": "George Santayana",
        "explication": "Tiré de 'Reason in Common Sense' (1905) de George Santayana."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Compétences & Soft Skills",
        "question": "Qu'est-ce que l'effet « Dunning-Kruger » ?",
        "reponses": [
            "Un biais cognitif où le manque de connaissances amène à surestimer ses propres compétences (et les experts à sous-estimer les leurs)",
            "Le fait d'ajouter des développeurs à un projet en retard",
            "L'utilisation systématique du même outil pour tout problème",
            "La perte de mémoire vive lors d'une coupure"
        ],
        "bonne": "Un biais cognitif où le manque de connaissances amène à surestimer ses propres compétences (et les experts à sous-estimer les leurs)",
        "explication": "Les novices surestiment leur niveau, tandis que les experts pensent que les tâches sont faciles pour tout le monde."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Compétences & Soft Skills",
        "question": "Comment éviter l'effet « Dunning-Kruger » et quel « mindset » adopter ?",
        "reponses": [
            "Humilité, apprentissage continu (Learning Mindset), solliciter l'avis d'experts et remettre en question ses positions",
            "Travailler seul sans jamais demander de feedback",
            "Éviter d'étudier l'histoire de l'informatique",
            "Utiliser uniquement des outils connus"
        ],
        "bonne": "Humilité, apprentissage continu (Learning Mindset), solliciter l'avis d'experts et remettre en question ses positions",
        "explication": "Le 'Learning Mindset' et l'humilité permettent d'atténuer ce biais."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Compétences & Soft Skills",
        "question": "Citez le titre du roman d'apprentissage mentionné dans le cours :",
        "reponses": ["Martin Eden (de Jack London)", "Le Petit Prince", "1984", "Candide"],
        "bonne": "Martin Eden (de Jack London)",
        "explication": "Jack London — Martin Eden."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Compétences & Soft Skills",
        "question": "À quel biais cognitif correspond ce dessin ?",
        "reponses": ["L'effet Dunning-Kruger", "Le biais des survivants", "La loi de l'instrument", "Le biais de confirmation"],
        "bonne": "L'effet Dunning-Kruger",
        "explication": "Exemple visuel : attaquer un mammouth avec un simple bâton par excès de confiance.",
        "pdf": PDF_B1, "page": 3
    },

    # ==========================================
    # 2. C.J. DATE & FRED BROOKS (MMM)
    # ==========================================
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "Quel est le titre du livre de C.J. Date ?",
        "reponses": ["An Introduction to Database Systems", "Database Systems: The Complete Book", "Physical Database Design", "The Mythical Man-Month"],
        "bonne": "An Introduction to Database Systems",
        "explication": "Publié en 1975 (8e édition en 2004)."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "Dans quel langage les tables de la base de données sont-elles décrites ?",
        "reponses": ["DDL (Data Definition Language)", "DML (Data Manipulation Language)", "HTML", "Smalltalk"],
        "bonne": "DDL (Data Definition Language)",
        "explication": "DDL = langage de définition des données (schémas/tables)."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "Quels sont les composants principaux de l'architecture d'un SGBD selon C.J. Date ?",
        "reponses": [
            "Traitement DDL (Schémas) + Traitement DML/Requêtes → Optimiseur (avec Métadonnées & Log/Statistiques) → Gestionnaire d'exécution → Données & Métadonnées",
            "Client → Buffer → Disque dur uniquement",
            "Interface → Moteur → Transmission",
            "Parser → Compilateur → Machine virtuelle"
        ],
        "bonne": "Traitement DDL (Schémas) + Traitement DML/Requêtes → Optimiseur (avec Métadonnées & Log/Statistiques) → Gestionnaire d'exécution → Données & Métadonnées",
        "explication": "Chez C.J. Date, les métadonnées sont elles-mêmes stockées dans des tables SQL."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "Qui est l'auteur de l'ouvrage de référence MMM (et à quel livre correspond l'acronyme MMM) ?",
        "reponses": [
            "Frederick P. Brooks, Jr. — The Mythical Man-Month",
            "Jeffrey D. Ullman — Mining Massive Datasets",
            "C.J. Date — Modern Model Management",
            "Erich Gamma — Micro-architecture Management"
        ],
        "bonne": "Frederick P. Brooks, Jr. — The Mythical Man-Month",
        "explication": "Fred Brooks (chef de projet IBM OS/360) a publié MMM en 1975."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "Qui a écrit en 1986 « There is No Silver Bullet » ?",
        "reponses": ["Frederick P. Brooks, Jr.", "C.J. Date", "Jeffrey D. Ullman", "Alan Kay"],
        "bonne": "Frederick P. Brooks, Jr.",
        "explication": "Essai célèbre de Fred Brooks intégré dans la 2e édition de MMM (1995)."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "Qui a écrit « Adding manpower to a late software project makes it later » (loi de Brooks) ?",
        "reponses": ["Frederick P. Brooks, Jr.", "Sam Lightstone", "George Santayana", "Tim Berners-Lee"],
        "bonne": "Frederick P. Brooks, Jr.",
        "explication": "C'est la célèbre loi de Brooks, tirée de 'The Mythical Man-Month'."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "Qui parle du principe d'intégrité conceptuelle (Conceptual Integrity) ?",
        "reponses": ["Frederick P. Brooks, Jr.", "C.J. Date", "Abraham Maslow", "Bob Metcalfe"],
        "bonne": "Frederick P. Brooks, Jr.",
        "explication": "L'intégrité conceptuelle est la qualité la plus importante d'une architecture logicielle selon Brooks."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "À quel type de compétence correspond le contenu du livre MMM ?",
        "reponses": ["Compétences organisationnelles", "Compétences techniques", "Compétences non techniques", "Compétences matérielles"],
        "bonne": "Compétences organisationnelles",
        "explication": "MMM traite de la gestion de projets logiciels complexes et de l'organisation des équipes."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "Pourquoi le fait d'ajouter des personnes à un projet en retard ralentit-il celui-ci ?",
        "reponses": [
            "Explosion du nombre de canaux de communication n(n-1)/2, temps de formation et tâches séquentielles non partitionnables",
            "Manque de mémoire RAM sur les postes",
            "Limitation du nombre de connexions SQL",
            "Augmentation du nombre de bugs matériels"
        ],
        "bonne": "Explosion du nombre de canaux de communication n(n-1)/2, temps de formation et tâches séquentielles non partitionnables",
        "explication": "Ex: 2 personnes = 1 lien, 5 = 10 liens, 12 = 66 liens ; et 9 femmes ne font pas un bébé en 1 mois."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "Dans quel livre trouve-t-on cette illustration ?",
        "reponses": ["The Mythical Man-Month (Fred Brooks)", "Database Systems (Ullman)", "Design Patterns (GoF)", "AntiPatterns"],
        "bonne": "The Mythical Man-Month (Fred Brooks)",
        "explication": "C'est l'illustration de couverture/chapitre 1 de 'The Mythical Man-Month'.",
        "pdf": PDF_B1, "page": 8
    },
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "Que représente cette illustration ?",
        "reponses": [
            "Le 'Tar Pit' (fosse à goudron) : l'enlisement des grands projets logiciels",
            "L'évolution des SGBD depuis 1960",
            "La pyramide de Maslow",
            "L'architecture d'un compilateur"
        ],
        "bonne": "Le 'Tar Pit' (fosse à goudron) : l'enlisement des grands projets logiciels",
        "explication": "Les bêtes préhistoriques piégées dans le goudron illustrent les grands projets qui s'enlisent.",
        "pdf": PDF_B1, "page": 9
    },
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "Qu'évoque cette illustration (Month / Men) ?",
        "reponses": [
            "Le mythe du mois-homme (croire que temps et effectif sont interchangeables)",
            "La loi de Moore",
            "La complexité d'un index Hash",
            "Le cycle de vie Lightstone"
        ],
        "bonne": "Le mythe du mois-homme (croire que temps et effectif sont interchangeables)",
        "explication": "En réalité, pour les tâches séquentielles, la courbe est horizontale : ajouter des gens ne réduit pas la durée.",
        "pdf": PDF_B1, "page": 10
    },
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "Qu'évoque cette illustration (Glorious Arches / Slurpi Burgers) ?",
        "reponses": [
            "L'intégrité conceptuelle (Conceptual Integrity) — architecture initiale vs Add-on architecture",
            "L'anti-pattern The Blob",
            "Le design pattern Proxy",
            "L'encapsulation objet"
        ],
        "bonne": "L'intégrité conceptuelle (Conceptual Integrity) — architecture initiale vs Add-on architecture",
        "explication": "Un ajout mal intégré détruit la cohérence de l'architecture initiale.",
        "pdf": PDF_B1, "page": 11
    },
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "Dans quel livre trouve-t-on cette illustration (Managerial / Technical Ladder) ?",
        "reponses": ["The Mythical Man-Month (Fred Brooks)", "Design Patterns (GoF)", "Physical Database Design", "An Introduction to Database Systems"],
        "bonne": "The Mythical Man-Month (Fred Brooks)",
        "explication": "Elle provient de 'The Mythical Man-Month' (chapitre sur les grands concepteurs).",
        "pdf": PDF_B1, "page": 12
    },
    {
        "theme": "Biblio Part 1",
        "titre": "C.J. Date & Fred Brooks",
        "question": "Qu'évoque cette illustration (Managerial / Technical Ladder) ?",
        "reponses": [
            "La 'Dual Ladder' : permettre aux grands concepteurs techniques d'évoluer sans devenir managers",
            "L'héritage multiple en programmation objet",
            "La séparation interface / implémentation",
            "Les deux modes d'exécution d'un OS"
        ],
        "bonne": "La 'Dual Ladder' : permettre aux grands concepteurs techniques d'évoluer sans devenir managers",
        "explication": "Une double échelle de carrière pour valoriser l'expertise technique au même niveau que le management.",
        "pdf": PDF_B1, "page": 13
    },

    # ==========================================
    # 3. AGILE & FIBONACCI
    # ==========================================
    {
        "theme": "Biblio Part 1",
        "titre": "Agile & Fibonacci",
        "question": "Dans une démarche agile, à quoi servent les « story points » ?",
        "reponses": [
            "À estimer la difficulté relative des user stories les unes par rapport aux autres",
            "À mesurer le nombre exact d'heures travaillées",
            "À évaluer individuellement les développeurs",
            "À compter le nombre de tables SQL"
        ],
        "bonne": "À estimer la difficulté relative des user stories les unes par rapport aux autres",
        "explication": "Une story de 4 points est estimée deux fois plus difficile qu'une story de 2 points."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Agile & Fibonacci",
        "question": "Qu'est-ce que « 0, 1, 2, 3, 5, 8, 13, 21... » ?",
        "reponses": ["La suite de Fibonacci", "Une suite géométrique", "La suite des nombres premiers", "Une suite arithmétique"],
        "bonne": "La suite de Fibonacci",
        "explication": "Utilisée en Agile pour l'estimation en story points."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Agile & Fibonacci",
        "question": "Comment construit-on la suite de Fibonacci ?",
        "reponses": [
            "Chaque nombre est la somme des deux nombres précédents (ex: 5 + 8 = 13)",
            "On multiplie chaque nombre par 2",
            "On ajoute toujours 3 au nombre précédent",
            "On élève chaque nombre au carré"
        ],
        "bonne": "Chaque nombre est la somme des deux nombres précédents (ex: 5 + 8 = 13)",
        "explication": "F(n) = F(n-1) + F(n-2)."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Agile & Fibonacci",
        "question": "Dans une approche agile, quelle est l'unité des « story points » ?",
        "reponses": ["Aucune unité ('unit-less')", "L'heure", "Le jour-homme", "La ligne de code"],
        "bonne": "Aucune unité ('unit-less')",
        "explication": "Ce sont des nombres sans unité représentant une difficulté relative."
    },

    # ==========================================
    # 4. ULLMAN, AUTOMATES & LIGHTSTONE
    # ==========================================
    {
        "theme": "Biblio Part 1",
        "titre": "Ullman, Automates & Lightstone",
        "question": "Qui est l'auteur de « Introduction to Automata Theory, Languages, and Computation » (le Cinderella Book) ?",
        "reponses": ["John E. Hopcroft et Jeffrey D. Ullman (et Rajeev Motwani)", "Alfred Aho et C.J. Date", "Fred Brooks", "Sam Lightstone"],
        "bonne": "John E. Hopcroft et Jeffrey D. Ullman (et Rajeev Motwani)",
        "explication": "Surnommé le 'Cinderella Book' à cause de son illustration de couverture."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Ullman, Automates & Lightstone",
        "question": "Qui est l'auteur de « Database Systems: The Complete Book » ?",
        "reponses": ["Jeffrey D. Ullman (avec Hector Garcia-Molina et Jennifer Widom)", "C.J. Date", "Sam Lightstone", "Fred Brooks"],
        "bonne": "Jeffrey D. Ullman (avec Hector Garcia-Molina et Jennifer Widom)",
        "explication": "Ouvrage de référence sur les systèmes de bases de données (2002)."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Ullman, Automates & Lightstone",
        "question": "À quel livre correspond le « Cinderella Book » et quel est son sujet ?",
        "reponses": [
            "Introduction to Automata Theory, Languages, and Computation — théorie des automates, langages et calculabilité",
            "Principles of Compiler Design — conception de compilateurs",
            "The Mythical Man-Month — gestion de projet",
            "Design Patterns — programmation objet"
        ],
        "bonne": "Introduction to Automata Theory, Languages, and Computation — théorie des automates, langages et calculabilité",
        "explication": "Le Cinderella Book traite des automates finis, langages formels et calculabilité."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Ullman, Automates & Lightstone",
        "question": "Citez un cas d'emploi des automates finis :",
        "reponses": [
            "Analyseur lexical de compilateur, test de circuits numériques, robot d'indexation (scan de texte), protocoles de communication",
            "Jointures physiques sur disque",
            "Normalisation en 3NF",
            "Gestion de la dette technique"
        ],
        "bonne": "Analyseur lexical de compilateur, test de circuits numériques, robot d'indexation (scan de texte), protocoles de communication",
        "explication": "Ce sont les 4 applications principales listées dans le Cinderella Book."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Ullman, Automates & Lightstone",
        "question": "Quel est le sujet du « Dragon Book » et qui en est l'auteur ?",
        "reponses": [
            "La conception de compilateurs (Principles of Compiler Design) — Alfred V. Aho et Jeffrey D. Ullman",
            "Les automates finis — Hopcroft et Ullman",
            "Les bases de données — C.J. Date",
            "Les réseaux informatiques — Andrew Tanenbaum"
        ],
        "bonne": "La conception de compilateurs (Principles of Compiler Design) — Alfred V. Aho et Jeffrey D. Ullman",
        "explication": "Le Dragon Book est la référence mondiale sur la compilation."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Ullman, Automates & Lightstone",
        "question": "Qu'est-ce que ce schéma (et comment représente-t-on une bascule 'Two States Switch') ?",
        "reponses": [
            "Un automate fini à 2 états ('off' initial et 'on') reliés par deux transitions 'Push'",
            "Un diagramme de classes UML",
            "Un arbre B-tree d'ordre 2",
            "Un cycle de vie Agile"
        ],
        "bonne": "Un automate fini à 2 états ('off' initial et 'on') reliés par deux transitions 'Push'",
        "explication": "Exemple 1.1 du Cinderella Book modélisant un interrupteur on/off.",
        "pdf": PDF_B1, "page": 25
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Ullman, Automates & Lightstone",
        "question": "Combien de relations voit-on sur ce diagramme ?",
        "reponses": ["4 relations (les 4 tables)", "3 relations (les 3 flèches)", "7 relations", "2 relations"],
        "bonne": "4 relations (les 4 tables)",
        "explication": "Dans le modèle relationnel, une table EST une relation (Customers, Vendors, Items, Providers = 4).",
        "pdf": PDF_B1, "page": 15
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Portraits",
        "question": "Qui est-ce ?",
        "reponses": ["Jeffrey D. Ullman", "C.J. Date", "Fred Brooks", "Erich Gamma"],
        "bonne": "Jeffrey D. Ullman",
        "explication": "Auteur de 'Database Systems: The Complete Book', du 'Cinderella Book' et du 'Dragon Book'.",
        "pdf": PDF_B1, "page": 16, "crop": (0.0, 0.0, 1.0, 0.34)
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Portraits",
        "question": "Qui est-ce ?",
        "reponses": ["C.J. Date", "Jeffrey D. Ullman", "Fred Brooks", "Sam Lightstone"],
        "bonne": "C.J. Date",
        "explication": "Auteur de 'An Introduction to Database Systems'.",
        "pdf": PDF_B1, "page": 16, "crop": (0.0, 0.33, 1.0, 0.67)
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Portraits",
        "question": "Qui est-ce ?",
        "reponses": ["Frederick P. Brooks, Jr.", "C.J. Date", "Jeffrey D. Ullman", "Alan Kay"],
        "bonne": "Frederick P. Brooks, Jr.",
        "explication": "Auteur de 'The Mythical Man-Month' (MMM) et 'No Silver Bullet'.",
        "pdf": PDF_B1, "page": 16, "crop": (0.0, 0.66, 1.0, 1.0)
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Ullman, Automates & Lightstone",
        "question": "D'après Lightstone, quelles sont les 4 étapes du cycle de vie d'une base de données ?",
        "reponses": [
            "Requirements Analysis & specification, Logical design, Physical design, Implementation",
            "Plan, Code, Build, Test",
            "Analyse, Codage, Compilation, Déploiement",
            "Conceptual, Specification, Implementation, Refactoring"
        ],
        "bonne": "Requirements Analysis & specification, Logical design, Physical design, Implementation",
        "explication": "Tiré de 'Physical Database Design' (Sam Lightstone, 2010)."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Ullman, Automates & Lightstone",
        "question": "D'après Lightstone, dans quelle étape du cycle de vie d'une BD a lieu la normalisation des tables ?",
        "reponses": ["Logical design", "Physical design", "Requirements Analysis", "Implementation"],
        "bonne": "Logical design",
        "explication": "La création et la normalisation des tables SQL ont lieu dans 'Logical design' (les index dans 'Physical design')."
    },

    # ==========================================
    # 5. GOF, DESIGN PATTERNS & INTERFACES
    # ==========================================
    {
        "theme": "Biblio Part 1",
        "titre": "Portraits",
        "question": "Qui est-ce ?",
        "reponses": ["Erich Gamma", "Ralph Johnson", "Richard Helm", "John Vlissides"],
        "bonne": "Erich Gamma",
        "explication": "Membre du Gang of Four (GoF) et co-créateur de JUnit.",
        "pdf": PDF_B1, "page": 17, "crop": (0.0, 0.0, 1.0, 0.45)
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Portraits",
        "question": "Qui est ce groupe de 4 personnes ?",
        "reponses": [
            "Le Gang of Four (GoF : Gamma, Helm, Johnson, Vlissides)",
            "Les créateurs d'UML",
            "L'équipe du Xerox PARC",
            "Les créateurs de Unix"
        ],
        "bonne": "Le Gang of Four (GoF : Gamma, Helm, Johnson, Vlissides)",
        "explication": "Auteurs de 'Design Patterns: Elements of Reusable Object-Oriented Software' (1994).",
        "pdf": PDF_B1, "page": 17, "crop": (0.0, 0.45, 1.0, 1.0)
    },
    {
        "theme": "Biblio Part 1",
        "titre": "GoF, Design Patterns & Interfaces",
        "question": "Quelle est la signification du trigramme GoF ?",
        "reponses": ["Gang of Four", "Group of Frameworks", "Graph of Functions", "General Object Factory"],
        "bonne": "Gang of Four",
        "explication": "Surnom des 4 auteurs : Erich Gamma, Richard Helm, Ralph Johnson et John Vlissides."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "GoF, Design Patterns & Interfaces",
        "question": "Citez un langage de programmation offrant une prise en charge explicite des interfaces :",
        "reponses": ["Java (ou C#, TypeScript)", "C", "Assembleur", "Fortran"],
        "bonne": "Java (ou C#, TypeScript)",
        "explication": "Java possède le mot-clé explicite 'interface'."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "GoF, Design Patterns & Interfaces",
        "question": "À quoi sert le polymorphisme ?",
        "reponses": [
            "Permettre à un client d'utiliser différents objets via une même interface (liaison dynamique) et ajouter de nouvelles implémentations sans modifier le client",
            "Compresser les fichiers sur disque",
            "Exécuter des requêtes SQL plus vite",
            "Remplacer le système d'exploitation"
        ],
        "bonne": "Permettre à un client d'utiliser différents objets via une même interface (liaison dynamique) et ajouter de nouvelles implémentations sans modifier le client",
        "explication": "L'utilisation d'une interface mène à la liaison dynamique et au polymorphisme."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "GoF, Design Patterns & Interfaces",
        "question": "Citez un avantage de concevoir par interfaces plutôt que par implémentation :",
        "reponses": [
            "Les clients ignorent les classes concrètes qui implémentent les objets (découplage et évolutivité)",
            "Le programme n'a plus besoin de mémoire RAM",
            "Il n'y a plus besoin de compiler",
            "On supprime toutes les classes"
        ],
        "bonne": "Les clients ignorent les classes concrètes qui implémentent les objets (découplage et évolutivité)",
        "explication": "Tant que l'objet respecte l'interface, son implémentation peut changer librement."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "GoF, Design Patterns & Interfaces",
        "question": "Dans quel livre trouve-t-on la maxime « Program to an interface, not an implementation » (et le principe de micro-architecture) ?",
        "reponses": [
            "Design Patterns: Elements of Reusable Object-Oriented Software (GoF)",
            "The Mythical Man-Month",
            "An Introduction to Database Systems",
            "A Pattern Language"
        ],
        "bonne": "Design Patterns: Elements of Reusable Object-Oriented Software (GoF)",
        "explication": "C'est la règle n°1 du GoF (1994)."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "GoF, Design Patterns & Interfaces",
        "question": "De quel livre est issu le principe des Design Patterns ?",
        "reponses": [
            "A Pattern Language: Towns, Buildings, Construction (Christopher Alexander, 1977)",
            "The Mythical Man-Month (Fred Brooks)",
            "POSA (Buschmann)",
            "Clean Code (Robert C. Martin)"
        ],
        "bonne": "A Pattern Language: Towns, Buildings, Construction (Christopher Alexander, 1977)",
        "explication": "Un livre d'architecture du bâtiment qui a inspiré les design patterns logiciels."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "GoF, Design Patterns & Interfaces",
        "question": "Qui a dit : « Programming in the 'Future' tense » ?",
        "reponses": ["Scott Meyers", "Fred Brooks", "C.J. Date", "Alan Kay"],
        "bonne": "Scott Meyers",
        "explication": "Dans 'More Effective C++' (concevoir pour anticiper les évolutions futures via des interfaces)."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "GoF, Design Patterns & Interfaces",
        "question": "Citez une analogie de la conception par « interface » plutôt que par « implementation » (et qu'évoque l'illustration de la voiture) :",
        "reponses": [
            "La voiture (conducteur = volant/pédales vs moteur sous le capot)",
            "La fosse à goudron (Tar Pit)",
            "L'index d'un livre",
            "Le circuit électrique Vs/Rs/RL"
        ],
        "bonne": "La voiture (conducteur = volant/pédales vs moteur sous le capot)",
        "explication": "Le conducteur ne connaît que l'interface, pas le fonctionnement interne du moteur.",
        "pdf": PDF_B1, "page": 24
    },
    {
        "theme": "Biblio Part 1",
        "titre": "GoF, Design Patterns & Interfaces",
        "question": "Quelle est la signification du trigramme API ?",
        "reponses": [
            "Application Programming Interface",
            "Automated Program Implementation",
            "Abstract Pattern Integration",
            "Advanced Protocol Index"
        ],
        "bonne": "Application Programming Interface",
        "explication": "API = Application Programming Interface."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "GoF, Design Patterns & Interfaces",
        "question": "Comment est structuré le diagramme de classes du Design Pattern Proxy ?",
        "reponses": [
            "Client → Interface Subject (Request()) ← implémentée par RealSubject et Proxy (qui possède une référence realSubject)",
            "Client → Singleton → Factory",
            "Client → Base de données directement",
            "Proxy hérite de Client"
        ],
        "bonne": "Client → Interface Subject (Request()) ← implémentée par RealSubject et Proxy (qui possède une référence realSubject)",
        "explication": "Le Proxy implémente la même interface Subject que RealSubject pour s'interposer de manière transparente."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "GoF, Design Patterns & Interfaces",
        "question": "Citez un design pattern « Creational » du GoF :",
        "reponses": ["Abstract Factory, Prototype, Singleton, Builder, Factory Method", "Proxy, Adapter, Bridge", "Observer, Visitor, Strategy", "The Blob, Golden Hammer"],
        "bonne": "Abstract Factory, Prototype, Singleton, Builder, Factory Method",
        "explication": "Les patterns de création gèrent l'instanciation des objets."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "GoF, Design Patterns & Interfaces",
        "question": "Citez un design pattern « Structural » du GoF :",
        "reponses": ["Adapter, Bridge, Proxy, Composite, Decorator, Facade", "Singleton, Prototype, Builder", "Observer, Mediator, Visitor", "Wolf Ticket, Swiss Knife"],
        "bonne": "Adapter, Bridge, Proxy, Composite, Decorator, Facade",
        "explication": "Les patterns structuraux organisent la composition des classes et objets."
    },

    # ==========================================
    # 6. XEROX PARC, NEXT, WEB & LOGIQUE
    # ==========================================
    {
        "theme": "Biblio Part 1",
        "titre": "Xerox PARC, NeXT & Web",
        "question": "Que signifie le sigle PARC, où se trouve-t-il et à quelle compagnie appartient-il ?",
        "reponses": [
            "Palo Alto Research Center — Palo Alto (Californie), 3333 Coyote Hill Road — Xerox",
            "Pacific Architecture Research Center — Seattle — Microsoft",
            "Programming And Research Center — Cupertino — Apple",
            "Parallel Architecture Research Corp — New York — IBM"
        ],
        "bonne": "Palo Alto Research Center — Palo Alto (Californie), 3333 Coyote Hill Road — Xerox",
        "explication": "Le Xerox PARC (3333 Coyote Hill Road, Palo Alto) est également lié aux travaux du GoF dans le cours."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Xerox PARC, NeXT & Web",
        "question": "Quel protocole « LAN » a été inventé au PARC (par Bob Metcalfe) et quel était son média ?",
        "reponses": ["Ethernet (IEEE 802.3) — câble coaxial", "Wi-Fi — ondes radio", "Token Ring — fibre optique", "Bluetooth — infrarouge"],
        "bonne": "Ethernet (IEEE 802.3) — câble coaxial",
        "explication": "Bob Metcalfe a défini Ethernet en mai 1973 au Xerox PARC sur un bus en câble coaxial."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Xerox PARC, NeXT & Web",
        "question": "Quel langage objet a été inventé au PARC et par qui ?",
        "reponses": ["Smalltalk — par Alan Kay", "Java — par James Gosling", "C++ — par Bjarne Stroustrup", "Python — par Guido van Rossum"],
        "bonne": "Smalltalk — par Alan Kay",
        "explication": "Smalltalk (1970) a été développé par Alan Kay au Xerox PARC."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Xerox PARC, NeXT & Web",
        "question": "Quel ordinateur (conçu au PARC) a été le premier à utiliser une souris et une interface graphique (GUI) ?",
        "reponses": ["Le Xerox Alto", "L'IBM System/360", "Le NeXT Cube", "L'Apple I"],
        "bonne": "Le Xerox Alto",
        "explication": "L'Alto, conçu au Xerox PARC, a inspiré Steve Jobs (Macintosh) et Windows."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Xerox PARC, NeXT & Web",
        "question": "Quel est le nom de cet opérateur logique ?",
        "reponses": ["Porte logique ET (AND)", "Porte logique OU (OR)", "Porte logique NON (NOT)", "Porte logique XOR"],
        "bonne": "Porte logique ET (AND)",
        "explication": "C'est le symbole standard de la porte logique AND.",
        "pdf": PDF_B1, "page": 23
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Xerox PARC, NeXT & Web",
        "question": "Qui est Tim Berners-Lee et sur quelle machine a fonctionné le premier serveur Web ?",
        "reponses": [
            "L'inventeur du World Wide Web (CERN, mars 1989) — sur une machine NeXT (NeXTSTEP OS)",
            "L'inventeur d'Ethernet — sur un Xerox Alto",
            "Le créateur de Smalltalk — sur un IBM 360",
            "Le créateur de Unix — sur un PDP-11"
        ],
        "bonne": "L'inventeur du World Wide Web (CERN, mars 1989) — sur une machine NeXT (NeXTSTEP OS)",
        "explication": "Il a relié hypertexte, TCP et DNS pour créer le Web (CERN httpd sur NeXTSTEP)."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Xerox PARC, NeXT & Web",
        "question": "Qui est le créateur de l'entreprise NeXT ?",
        "reponses": ["Steve Jobs (1985)", "Bill Gates", "Alan Kay", "Tim Berners-Lee"],
        "bonne": "Steve Jobs (1985)",
        "explication": "Steve Jobs a fondé NeXT en 1985 après avoir quitté Apple."
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Xerox PARC, NeXT & Web",
        "question": "De quel OS NeXTSTEP OS est-il l'ancêtre, et quel est son OS sous-jacent ?",
        "reponses": [
            "Ancêtre de macOS (Mac OS X) — basé sur Unix (noyau Mach + BSD)",
            "Ancêtre de Windows — basé sur MS-DOS",
            "Ancêtre de Linux — basé sur MINIX",
            "Ancêtre d'Android — basé sur Solaris"
        ],
        "bonne": "Ancêtre de macOS (Mac OS X) — basé sur Unix (noyau Mach + BSD)",
        "explication": "NeXTSTEP (Unix Mach + BSD + Objective-C) a donné naissance à Darwin / Mac OS X."
    },

    # ==========================================
    # 7. ANTI-PATTERNS & ABRAHAM MASLOW
    # ==========================================
    {
        "theme": "Biblio Part 1",
        "titre": "Anti-patterns & Maslow",
        "question": "À quel anti-pattern correspond cette illustration (monstre vert) ?",
        "reponses": ["The Blob", "Golden Hammer", "Swiss Knife", "Wolf Ticket"],
        "bonne": "The Blob",
        "explication": "The Blob est un anti-pattern où une seule classe/module concentre presque toute la logique.",
        "pdf": PDF_B1, "page": 14
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Anti-patterns & Maslow",
        "question": "Qui a décrit la pyramide de la motivation, énoncé la 'Law of the Instrument' (biais du marteau) et écrit 'A Theory of Human Motivation' (1943) ?",
        "reponses": ["Abraham Maslow", "Fred Brooks", "George Santayana", "Christopher Alexander"],
        "bonne": "Abraham Maslow",
        "explication": "« If the only tool you have is a hammer, you tend to see every problem as a nail. »"
    },
    {
        "theme": "Biblio Part 1",
        "titre": "Anti-patterns & Maslow",
        "question": "Quel Anti-pattern fait référence aux travaux d'Abraham Maslow, et à quel type de compétence correspond sa pyramide ?",
        "reponses": [
            "Golden Hammer — Compétences non techniques (Soft Skills)",
            "The Blob — Compétences techniques",
            "Wolf Ticket — Compétences organisationnelles",
            "Swiss Knife — Compétences matérielles"
        ],
        "bonne": "Golden Hammer — Compétences non techniques (Soft Skills)",
        "explication": "Golden Hammer = utiliser toujours le même outil familier ; la pyramide de Maslow relève des Soft Skills."
    }
]

QUESTIONS_BIBLIO_2 = [
    # ==========================================
    # 1. PORTRAITS (BIBLIO PART 2)
    # ==========================================
    {
        "theme": "Biblio Part 2",
        "titre": "Portraits",
        "question": "Qui est-ce ?",
        "reponses": ["Martin Fowler", "Olivier Sibony", "Yann Le Cun", "Ward Cunningham"],
        "bonne": "Martin Fowler",
        "explication": "Auteur de 'UML Distilled', 'Refactoring', 'Analysis Patterns' et 'NoSQL Distilled'.",
        "pdf": PDF_B2, "page": 1, "crop": (0.0, 0.0, 1.0, 0.34)
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Portraits",
        "question": "Qui est-ce ?",
        "reponses": ["Olivier Sibony", "Martin Fowler", "Yann Le Cun", "Alistair Cockburn"],
        "bonne": "Olivier Sibony",
        "explication": "Auteur de 'Vous allez commettre une terrible erreur !' sur les biais cognitifs dans la décision.",
        "pdf": PDF_B2, "page": 1, "crop": (0.0, 0.33, 1.0, 0.67)
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Portraits",
        "question": "Qui est-ce ?",
        "reponses": ["Yann Le Cun", "Jordan Ellenberg", "Darrell Huff", "Ivar Jacobson"],
        "bonne": "Yann Le Cun",
        "explication": "Prix Turing 2018, inventeur des CNN et auteur de 'Quand la machine apprend'.",
        "pdf": PDF_B2, "page": 1, "crop": (0.0, 0.66, 1.0, 1.0)
    },

    # ==========================================
    # 2. MARTIN FOWLER, UML & DETTE TECHNIQUE
    # ==========================================
    {
        "theme": "Biblio Part 2",
        "titre": "Martin Fowler & UML",
        "question": "D'après Martin Fowler, quelles sont les 4 sources de changement au cours d'un projet logiciel ?",
        "reponses": [
            "Requirements, Technology, Skill, Short Term Politic",
            "Budget, Délai, Qualité, Périmètre",
            "Plan, Code, Build, Test",
            "Conceptual, Specification, Implementation, Refactoring"
        ],
        "bonne": "Requirements, Technology, Skill, Short Term Politic",
        "explication": "Les clients découvrent leurs besoins en cours de route, la techno évolue, l'équipe apprend sur le tas et la politique court-terme intervient."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Martin Fowler & UML",
        "question": "Dans quel livre Martin Fowler présente-t-il les 4 sources de changement et les 3 'perspectives' d'un diagramme de classes UML ?",
        "reponses": [
            "UML Distilled (1997)",
            "Refactoring (1999)",
            "Analysis Patterns (1996)",
            "NoSQL Distilled"
        ],
        "bonne": "UML Distilled (1997)",
        "explication": "Les 3 perspectives UML définies dans 'UML Distilled' sont : Conceptual, Specification et Implementation."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Martin Fowler & UML",
        "question": "À quoi correspond la dette technique (Technical Debt) ?",
        "reponses": [
            "Le travail de développement supplémentaire généré lorsqu'on prend des raccourcis à court terme au lieu de la meilleure solution à long terme",
            "Le coût financier des licences logicielles",
            "Le nombre de bugs trouvés en production",
            "Le temps passé à écrire de la documentation"
        ],
        "bonne": "Le travail de développement supplémentaire généré lorsqu'on prend des raccourcis à court terme au lieu de la meilleure solution à long terme",
        "explication": "Métaphore inventée par Ward Cunningham (1992) : plus on attend pour rembourser (via le refactoring), plus les intérêts augmentent."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Martin Fowler & UML",
        "question": "Quels sont les 4 cadrans de la dette technique selon Martin Fowler ?",
        "reponses": [
            "Reckless/Deliberate, Prudent/Deliberate, Reckless/Inadvertent, Prudent/Inadvertent",
            "Leaders, Challengers, Visionaries, Niche Players",
            "Fast/Slow, Cheap/Expensive",
            "Short-term, Mid-term, Long-term, Permanent"
        ],
        "bonne": "Reckless/Deliberate, Prudent/Deliberate, Reckless/Inadvertent, Prudent/Inadvertent",
        "explication": "Ex: Prudent/Deliberate = 'We must ship now and deal with consequences' ; Reckless/Inadvertent = 'What's Layering?'."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Martin Fowler & UML",
        "question": "Donnez un exemple de « problem domains » cités dans 'Analysis Patterns' de Martin Fowler :",
        "reponses": [
            "Trading, Measurement, Accounting, Organizational relationships, Communication",
            "SQL, NoSQL, NewSQL, Vectoriel",
            "Stack, Heap, Data, Program",
            "TCP, IP, HTTP, DNS"
        ],
        "bonne": "Trading, Measurement, Accounting, Organizational relationships, Communication",
        "explication": "Analysis Patterns (1996) propose des modèles objet réutilisables pour ces domaines métier."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Martin Fowler & UML",
        "question": "Qui sont les 3 créateurs d'UML (et qui a inventé les 'Use Case') ?",
        "reponses": [
            "Grady Booch, Ivar Jacobson (inventeur des Use Case), James Rumbaugh",
            "Martin Fowler, Kent Beck, Ward Cunningham",
            "Erich Gamma, Richard Helm, Ralph Johnson",
            "Ken Schwaber, Jeff Sutherland, Alistair Cockburn"
        ],
        "bonne": "Grady Booch, Ivar Jacobson (inventeur des Use Case), James Rumbaugh",
        "explication": "Ivar Jacobson a inventé les Use Cases (OOSE) avant de co-créer UML (soumis à l'OMG en 1997)."
    },

    # ==========================================
    # 3. GARTNER (HYPE CYCLE & MAGIC QUADRANT)
    # ==========================================
    {
        "theme": "Biblio Part 2",
        "titre": "Gartner Hype Cycle & Magic Quadrant",
        "question": "Quel est l'ordre des 5 phases du cycle du « Gartner Hype » ?",
        "reponses": [
            "Innovation/Technology Trigger → Peak of Inflated Expectations → Trough of Disillusionment → Slope of Enlightenment → Plateau of Productivity",
            "Peak → Trigger → Plateau → Slope → Trough",
            "Trigger → Trough → Peak → Slope → Plateau",
            "Trigger → Slope → Peak → Trough → Plateau"
        ],
        "bonne": "Innovation/Technology Trigger → Peak of Inflated Expectations → Trough of Disillusionment → Slope of Enlightenment → Plateau of Productivity",
        "explication": "Le cycle décrit la maturité et la visibilité médiatique d'une nouvelle technologie dans le temps."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Gartner Hype Cycle & Magic Quadrant",
        "question": "Qu'est-ce que le « pic des attentes » (Peak of Inflated Expectations) ?",
        "reponses": [
            "Quelques réussites déclenchent l'engouement général : on promet monts et merveilles et on oublie les limites",
            "Les premiers projets échouent et les médias se désintéressent du sujet",
            "La technologie devient courante et standardisée",
            "Une première annonce attire l'attention mais la techno n'est pas encore utilisable"
        ],
        "bonne": "Quelques réussites déclenchent l'engouement général : on promet monts et merveilles et on oublie les limites",
        "explication": "C'est le sommet de la courbe de visibilité avant la désillusion."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Gartner Hype Cycle & Magic Quadrant",
        "question": "Qu'est-ce que le « gouffre de la désillusion » (Trough of Disillusionment) ?",
        "reponses": [
            "Les premiers projets échouent ou butent sur des obstacles ; les médias se désintéressent et seuls les persévérants continuent",
            "On comprend mieux ce que la technologie apporte et on lance des pilotes",
            "La technologie devient courante et sa valeur est prouvée",
            "Tout le monde promet monts et merveilles"
        ],
        "bonne": "Les premiers projets échouent ou butent sur des obstacles ; les médias se désintéressent et seuls les persévérants continuent",
        "explication": "C'est le creux de la courbe qui suit le pic des attentes."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Gartner Hype Cycle & Magic Quadrant",
        "question": "Qu'est-ce que la « pente de l'illumination » (Slope of Enlightenment) ?",
        "reponses": [
            "On comprend mieux ce que la technologie apporte vraiment, de meilleurs outils apparaissent et les entreprises lancent des pilotes prudemment",
            "Les premiers projets échouent massivement",
            "La technologie est complètement abandonnée",
            "C'est le tout début avant même que la technologie soit utilisable"
        ],
        "bonne": "On comprend mieux ce que la technologie apporte vraiment, de meilleurs outils apparaissent et les entreprises lancent des pilotes prudemment",
        "explication": "La pente de l'illumination précède le plateau de productivité."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Gartner Hype Cycle & Magic Quadrant",
        "question": "Qu'est-ce que le « plateau de productivité » (Plateau of Productivity) ?",
        "reponses": [
            "La technologie devient courante, les critères de choix des fournisseurs se standardisent et sa valeur est prouvée dans la durée",
            "La technologie est au sommet du buzz médiatique",
            "Les médias se désintéressent complètement du sujet",
            "La technologie est encore au stade de prototype"
        ],
        "bonne": "La technologie devient courante, les critères de choix des fournisseurs se standardisent et sa valeur est prouvée dans la durée",
        "explication": "C'est la phase de maturité finale du Gartner Hype Cycle."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Gartner Hype Cycle & Magic Quadrant",
        "question": "Où faut-il être dans le « Magic Quadrant » du Gartner (et comment s'appelle le quadrant en haut à droite) ?",
        "reponses": ["En haut à droite : Leaders", "En haut à gauche : Challengers", "En bas à droite : Visionaries", "En bas à gauche : Niche Players"],
        "bonne": "En haut à droite : Leaders",
        "explication": "Les 'Leaders' combinent forte capacité d'exécution (Ability to Execute) et vision complète (Completeness of Vision)."
    },

    # ==========================================
    # 4. AGILE, SCRUM, USE CASES & USER STORIES
    # ==========================================
    {
        "theme": "Biblio Part 2",
        "titre": "Agile, Scrum & User Stories",
        "question": "Quel est le nom du livre d'Alistair Cockburn ?",
        "reponses": [
            "Writing Effective Use Cases",
            "UML Distilled",
            "Agile Software Development",
            "The Mythical Man-Month"
        ],
        "bonne": "Writing Effective Use Cases",
        "explication": "Alistair Cockburn fait le lien entre Use Case et User Story."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Agile, Scrum & User Stories",
        "question": "Qu'est-ce qu'une « Epic » dans un contexte Agile / Scrum ?",
        "reponses": [
            "Un grand ensemble (regroupement) de plusieurs User Stories liées à un même objectif",
            "Une tâche technique de moins d'une heure",
            "Un bug critique en production",
            "Un diagramme de classes UML"
        ],
        "bonne": "Un grand ensemble (regroupement) de plusieurs User Stories liées à un même objectif",
        "explication": "Hiérarchie Scrum : Theme → Epic → User Stories → Tasks."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Agile, Scrum & User Stories",
        "question": "Que signifie l'acronyme US, quel est son but, et quel en est un exemple dans Scrum ?",
        "reponses": [
            "User Story : exprimer un besoin du point de vue utilisateur (ex: 'As a user, I can backup my hard drive')",
            "Unified System : décrire l'architecture matérielle",
            "Universal SQL : écrire des requêtes portables",
            "Unit Specification : écrire des tests unitaires"
        ],
        "bonne": "User Story : exprimer un besoin du point de vue utilisateur (ex: 'As a user, I can backup my hard drive')",
        "explication": "Autre exemple du cours : 'As a power user, I can have my reports on my dashboard'."
    },

    # ==========================================
    # 5. STRUCTURES, MODÈLE ANÉMIQUE, NOSQL & GRAPHQL
    # ==========================================
    {
        "theme": "Biblio Part 2",
        "titre": "Structures, Modèle anémique & NoSQL",
        "question": "À quoi correspond une « struct » (nom d'un enregistrement en C) dans une table de base de données ?",
        "reponses": ["Une ligne (row / enregistrement)", "Une colonne", "Un index", "Une base de données entière"],
        "bonne": "Une ligne (row / enregistrement)",
        "explication": "En C/C++, un enregistrement s'appelle 'struct' ; dans une table BD, il correspond à une ligne (row)."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Structures, Modèle anémique & NoSQL",
        "question": "Qu'est-ce qu'un modèle anémique (ou objet anémique) et quel est l'équivalent d'une 'struct' en Java ?",
        "reponses": [
            "Une classe Java qui ne contient que des champs de données sans méthodes métier (anti-pattern 'Data Object', ex: class Employee { String empName; int empId; })",
            "Une classe Java qui ne contient que des méthodes sans attributs",
            "Une base de données sans index",
            "Un diagramme UML sans flèches"
        ],
        "bonne": "Une classe Java qui ne contient que des champs de données sans méthodes métier (anti-pattern 'Data Object', ex: class Employee { String empName; int empId; })",
        "explication": "Martin Fowler critique cet anti-pattern car la POO vise à combiner données et traitements ensemble."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Structures, Modèle anémique & NoSQL",
        "question": "Quel est l'équivalent d'une « relationship » (relation/jointure SQL) en Java ?",
        "reponses": ["Une collection d'objets (ex: Collection<Book> books)", "Un entier (int)", "Une chaîne de caractères (String)", "Une boucle while"],
        "bonne": "Une collection d'objets (ex: Collection<Book> books)",
        "explication": "En relationnel les liens sont calculés par JOIN ; en objet ce sont des collections d'objets."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Structures, Modèle anémique & NoSQL",
        "question": "Qu'évoque cette illustration (cube rouge forcé au marteau dans un trou rond) ?",
        "reponses": [
            "L'Impedance Mismatch / Mapping ('Round Pegs into Square Holes') entre modèle objet et modèle relationnel",
            "Le biais des survivants",
            "Le cycle de vie Scrum",
            "Le rasoir d'Ockham"
        ],
        "bonne": "L'Impedance Mismatch / Mapping ('Round Pegs into Square Holes') entre modèle objet et modèle relationnel",
        "explication": "Illustre la difficulté de mapper des structures/agrégats objet vers des tables relationnelles.",
        "pdf": PDF_B2, "page": 5
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Structures, Modèle anémique & NoSQL",
        "question": "Quel est le principe de GraphQL ?",
        "reponses": [
            "Un langage de requête et runtime pour API permettant au client de demander exactement les données dont il a besoin, et rien de plus",
            "Un SGBD orienté graphe concurrent de Neo4j",
            "Un outil de dessin de graphiques statistiques",
            "Un protocole réseau remplaçant HTTP"
        ],
        "bonne": "Un langage de requête et runtime pour API permettant au client de demander exactement les données dont il a besoin, et rien de plus",
        "explication": "GraphQL évite l'over-fetching et l'under-fetching des API REST classiques."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Structures, Modèle anémique & NoSQL",
        "question": "Quel est le langage de requête de la base de données orientée graphe Neo4j ?",
        "reponses": ["Cypher (CQL)", "GraphQL", "SQL", "SPARQL"],
        "bonne": "Cypher (CQL)",
        "explication": "Exemple : MATCH (a:Actor)-[:ACTED_IN]->(m:Movie) RETURN a, m."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Structures, Modèle anémique & NoSQL",
        "question": "Qui est associé à l'ouvrage de référence 'NoSQL Distilled' (et qui a inventé le terme NoSQL) ?",
        "reponses": [
            "Pramod Sadalage & Martin Fowler ('NoSQL Distilled') — terme inventé par Carlo Strozzi (1998) et popularisé en 2009",
            "C.J. Date & Fred Brooks",
            "Darrell Huff & Jordan Ellenberg",
            "Yann Le Cun & Olivier Sibony"
        ],
        "bonne": "Pramod Sadalage & Martin Fowler ('NoSQL Distilled') — terme inventé par Carlo Strozzi (1998) et popularisé en 2009",
        "explication": "NoSQL = Not Only SQL (Clé-valeur, Document, Colonnes, Graphe)."
    },

    # ==========================================
    # 6. YANN LE CUN & HISTOIRE DE L'IA
    # ==========================================
    {
        "theme": "Biblio Part 2",
        "titre": "Yann Le Cun & IA",
        "question": "Quel est le titre du livre de Yann Le Cun ?",
        "reponses": [
            "Quand la machine apprend : La révolution des neurones artificiels et de l'apprentissage profond",
            "Vous allez commettre une terrible erreur !",
            "How Not to Be Wrong",
            "A Path Towards SQL"
        ],
        "bonne": "Quand la machine apprend : La révolution des neurones artificiels et de l'apprentissage profond",
        "explication": "Yann Le Cun a reçu le Prix Turing en 2018."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Yann Le Cun & IA",
        "question": "Quelle est l'invention majeure de Yann Le Cun et quelles sont ses principales contributions ?",
        "reponses": [
            "Invention : Réseaux de neurones convolutifs (CNN / ConvNets) — Contributions : Rétropropagation du gradient et base MNIST (chiffres manuscrits)",
            "Invention : Transformers — Contributions : ChatGPT et GPT-4",
            "Invention : Test de Turing — Contributions : Eliza",
            "Invention : HNSW — Contributions : pgvector"
        ],
        "bonne": "Invention : Réseaux de neurones convolutifs (CNN / ConvNets) — Contributions : Rétropropagation du gradient et base MNIST (chiffres manuscrits)",
        "explication": "Les CNN et la rétropropagation sont au cœur du Deep Learning moderne."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Yann Le Cun & IA",
        "question": "Qu'est-ce qu'un « World Model » (Modèle du Monde) selon Yann Le Cun ?",
        "reponses": [
            "Un système capable d'apprendre seul à comprendre le fonctionnement du monde (au-delà des simples grands modèles de langage)",
            "Une base de données géographique mondiale",
            "Un diagramme UML global de l'entreprise",
            "Un algorithme de tri distribué"
        ],
        "bonne": "Un système capable d'apprendre seul à comprendre le fonctionnement du monde (au-delà des simples grands modèles de langage)",
        "explication": "Présenté dans son papier 'A Path Towards Autonomous Machine Intelligence'."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Yann Le Cun & IA",
        "question": "Quand a eu lieu le premier hiver de l'IA (First AI Winter) ?",
        "reponses": ["Dans les années 1970 (vers 1973-1980)", "En 1950", "En 1997", "En 2012"],
        "bonne": "Dans les années 1970 (vers 1973-1980)",
        "explication": "Le premier hiver a eu lieu vers 1973-1980, et le second vers 1988."
    },

    # ==========================================
    # 7. STATISTIQUES, BIAIS COGNITIFS & OCKHAM
    # ==========================================
    {
        "theme": "Biblio Part 2",
        "titre": "Statistiques & Biais cognitifs",
        "question": "Quel est le titre du livre d'Olivier Sibony ?",
        "reponses": [
            "Vous allez commettre une terrible erreur ! (You're About to Make a Terrible Mistake!)",
            "How to Lie with Statistics",
            "How Not to Be Wrong",
            "Quand la machine apprend"
        ],
        "bonne": "Vous allez commettre une terrible erreur ! (You're About to Make a Terrible Mistake!)",
        "explication": "Il décrit les 9 pièges cognitifs dans la prise de décision managériale."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Statistiques & Biais cognitifs",
        "question": "Quel est le nom du livre de Darrell Huff (1954), et qui recommande de le lire pendant les vacances d'été ?",
        "reponses": [
            "How to Lie with Statistics — recommandé par Bill Gates",
            "How Not to Be Wrong — recommandé par Steve Jobs",
            "SQL Antipatterns — recommandé par Martin Fowler",
            "Clean Code — recommandé par Yann Le Cun"
        ],
        "bonne": "How to Lie with Statistics — recommandé par Bill Gates",
        "explication": "Bill Gates l'a inclus dans ses 7 livres à lire pendant l'été."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Statistiques & Biais cognitifs",
        "question": "Quel est le nom du livre de Jordan Ellenberg ?",
        "reponses": [
            "How Not to Be Wrong: The Power of Mathematical Thinking",
            "How to Lie with Statistics",
            "Writing Effective Use Cases",
            "SQL Antipatterns"
        ],
        "bonne": "How Not to Be Wrong: The Power of Mathematical Thinking",
        "explication": "Un best-seller sur la pensée mathématique appliquée à la vie réelle."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Statistiques & Biais cognitifs",
        "question": "Quel biais cognitif évoque cette illustration (avion avec impacts rouges — Abraham Wald) ?",
        "reponses": [
            "Le biais des survivants (Survivorship bias)",
            "Le biais d'ancrage",
            "Le Streetlight Effect",
            "L'effet Dunning-Kruger"
        ],
        "bonne": "Le biais des survivants (Survivorship bias)",
        "explication": "Se concentrer uniquement sur les éléments qui ont passé un processus de sélection en oubliant ceux qui ont disparu (les avions abattus).",
        "pdf": PDF_B2, "page": 8
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Statistiques & Biais cognitifs",
        "question": "Expliquez le biais d'ancrage (et citez d'autres exemples de biais cognitifs) :",
        "reponses": [
            "Se fier excessivement à la première information reçue (autres exemples : biais de confirmation, biais des survivants, effet Dunning-Kruger, groupthink)",
            "Chercher ses clés sous un réverbère",
            "Ajouter des développeurs à un projet en retard",
            "Choisir l'explication la plus simple"
        ],
        "bonne": "Se fier excessivement à la première information reçue (autres exemples : biais de confirmation, biais des survivants, effet Dunning-Kruger, groupthink)",
        "explication": "Les biais cognitifs sont des distorsions systématiques de la pensée."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Statistiques & Biais cognitifs",
        "question": "Quel « biais cognitif » évoque cette illustration (homme cherchant ses clés sous un lampadaire) ?",
        "reponses": [
            "Le Streetlight Effect (effet réverbère / biais du lampadaire)",
            "Le biais des survivants",
            "Le biais de confirmation",
            "L'effet de groupe"
        ],
        "bonne": "Le Streetlight Effect (effet réverbère / biais du lampadaire)",
        "explication": "Origine : la blague de l'ivrogne qui cherche ses clés sous le réverbère car c'est le seul endroit éclairé.",
        "pdf": PDF_B2, "page": 9
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Statistiques & Biais cognitifs",
        "question": "Quel est le principe du Streetlight Effect (et son origine) ?",
        "reponses": [
            "Chercher une réponse là où c'est le plus facile/commode de regarder plutôt que là où elle a le plus de chances de se trouver (blague de l'ivrogne sous le réverbère)",
            "Se fier à la première information reçue (étude de Kahneman)",
            "Ne regarder que les avions revenus de mission (Abraham Wald)",
            "Surestimer ses compétences (Dunning & Kruger)"
        ],
        "bonne": "Chercher une réponse là où c'est le plus facile/commode de regarder plutôt que là où elle a le plus de chances de se trouver (blague de l'ivrogne sous le réverbère)",
        "explication": "Aussi appelé l'illusion de facilité."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Statistiques & Biais cognitifs",
        "question": "En philosophie, que désigne le terme « rasoir », et comment s'énonce le rasoir d'Ockham ?",
        "reponses": [
            "Un principe permettant d'éliminer ('raser') les explications improbables — Rasoir d'Ockham : l'explication la plus simple (en nombre d'hypothèses) est généralement la meilleure",
            "Un outil mathématique pour diviser les données — Rasoir d'Ockham : la solution la plus rapide est la meilleure",
            "Une méthode de test logiciel — Rasoir d'Ockham : supprimer le code mort",
            "Un biais cognitif — Rasoir d'Ockham : toujours suivre la majorité"
        ],
        "bonne": "Un principe permettant d'éliminer ('raser') les explications improbables — Rasoir d'Ockham : l'explication la plus simple (en nombre d'hypothèses) est généralement la meilleure",
        "explication": "Le rasoir d'Ockham privilégie la parcimonie en nombre d'hypothèses."
    },
    {
        "theme": "Biblio Part 2",
        "titre": "Statistiques & Biais cognitifs",
        "question": "Quel est le piège du principe du rasoir d'Ockham et quel effet s'en rapproche ?",
        "reponses": [
            "Confondre « simple » (en nombre d'hypothèses) et « facile » (commode à vérifier), ce qui mène au Streetlight Effect (effet réverbère)",
            "Confondre cause et corrélation, ce qui mène au biais des survivants",
            "Oublier le passé, ce qui mène à l'effet Dunning-Kruger",
            "Prendre des raccourcis de code, ce qui mène à la dette technique"
        ],
        "bonne": "Confondre « simple » (en nombre d'hypothèses) et « facile » (commode à vérifier), ce qui mène au Streetlight Effect (effet réverbère)",
        "explication": "Une explication facile à vérifier n'est pas forcément la bonne."
    }
]

QUESTIONS_BIBLIO_3 = [
    # ==========================================
    # 1. OS, MÉMOIRE, UNIX & COMPOSANTS
    # ==========================================
    {
        "theme": "Biblio Part 3",
        "titre": "OS, Mémoire & Composants",
        "question": "Quelles sont les 4 zones mémoire d'un « process » ?",
        "reponses": [
            "Stack, Heap, Data, Program",
            "User, Kernel, Driver, Hardware",
            "RAM, Cache, Buffer, Disk",
            "Input, Output, Logic, Storage"
        ],
        "bonne": "Stack, Heap, Data, Program",
        "explication": "De 00000 à FFFFF : Program, Data, Heap, Stack."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "OS, Mémoire & Composants",
        "question": "D'après Maurice J. Bach, quels sont les 4 états d'un process Unix ?",
        "reponses": [
            "User running, Kernel running, Ready to run, Asleep",
            "New, Running, Blocked, Terminated",
            "Init, Wait, Exec, Exit",
            "Active, Passive, Zombie, Orphan"
        ],
        "bonne": "User running, Kernel running, Ready to run, Asleep",
        "explication": "Figure 2.6 de 'The Design of the UNIX Operating System' de Maurice J. Bach."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "OS, Mémoire & Composants",
        "question": "Citez deux Frameworks orientés Composants Logiciels :",
        "reponses": [
            ".NET (Microsoft) et Java EE (Sun / Java)",
            "React et Angular",
            "Docker et Kubernetes",
            "Git et Jenkins"
        ],
        "bonne": ".NET (Microsoft) et Java EE (Sun / Java)",
        "explication": "Exemples cités dans la section sur Clemens Szyperski."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "OS, Mémoire & Composants",
        "question": "Que signifie le trigramme MMU et que fait une Memory Management Unit ?",
        "reponses": [
            "Memory Management Unit : elle traduit les adresses virtuelles du CPU en adresses physiques en mémoire",
            "Main Microprocessor Unit : elle exécute les instructions",
            "Memory Mapping Utility : elle compresse la mémoire vive",
            "Multi-Model Unit : elle gère les bases NoSQL"
        ],
        "bonne": "Memory Management Unit : elle traduit les adresses virtuelles du CPU en adresses physiques en mémoire",
        "explication": "Le CPU envoie des adresses virtuelles à la MMU, qui envoie les adresses physiques à la mémoire."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "OS, Mémoire & Composants",
        "question": "Dans quel livre trouve-t-on cette illustration (CPU, MMU, Memory, Bus) ?",
        "reponses": [
            "Modern Operating Systems (MOS) — Andrew S. Tanenbaum",
            "The Design of the UNIX Operating System — Maurice J. Bach",
            "Component Software — Clemens Szyperski",
            "Object-Oriented Analysis and Design — Grady Booch"
        ],
        "bonne": "Modern Operating Systems (MOS) — Andrew S. Tanenbaum",
        "explication": "Illustration tirée de MOS (1987) d'Andrew S. Tanenbaum (AST).",
        "pdf": PDF_B3, "page": 15
    },
    {
        "theme": "Biblio Part 3",
        "titre": "OS, Mémoire & Composants",
        "question": "Qui est AST, le créateur de MINIX et l'auteur de l'ouvrage de référence MOS ?",
        "reponses": [
            "Andrew S. Tanenbaum",
            "Maurice J. Bach",
            "Linus Torvalds",
            "Ken Thompson"
        ],
        "bonne": "Andrew S. Tanenbaum",
        "explication": "AST = Andrew S. Tanenbaum (Modern Operating Systems, Computer Networks, MINIX)."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "OS, Mémoire & Composants",
        "question": "Quels sont les deux modes d'exécution d'un programme ?",
        "reponses": [
            "Mode utilisateur (User space) et mode noyau (Kernel space)",
            "Mode compilé et mode interprété",
            "Mode synchrone et mode asynchrone",
            "Mode lecture et mode écriture"
        ],
        "bonne": "Mode utilisateur (User space) et mode noyau (Kernel space)",
        "explication": "Les applications tournent en User space, l'OS et les pilotes en Kernel space."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "OS, Mémoire & Composants",
        "question": "Que signifie l'acronyme « I/O » ?",
        "reponses": [
            "Input / Output (Entrées / Sorties)",
            "Internal / Object",
            "Interface / Operation",
            "Index / Optimization"
        ],
        "bonne": "Input / Output (Entrées / Sorties)",
        "explication": "Désigne les flux d'entrées/sorties (notamment entre mémoire et disque)."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "OS, Mémoire & Composants",
        "question": "Qu'évoque cette illustration (carré jaune avec 4 ports sur les côtés) ?",
        "reponses": [
            "Un composant logiciel (Software Component) et ses interfaces — Clemens Szyperski",
            "Une porte logique AND",
            "Le modèle en couches d'un OS",
            "Le design pattern Proxy"
        ],
        "bonne": "Un composant logiciel (Software Component) et ses interfaces — Clemens Szyperski",
        "explication": "Unité de composition avec interfaces spécifiées contractuellement.",
        "pdf": PDF_B3, "page": 17
    },

    # ==========================================
    # 2. PORTRAITS (BIBLIO PART 3)
    # ==========================================
    {
        "theme": "Biblio Part 3",
        "titre": "Portraits",
        "question": "Qui est-ce ?",
        "reponses": ["Clemens Szyperski", "Andrew S. Tanenbaum", "Scott Meyers", "Robert C. Martin"],
        "bonne": "Clemens Szyperski",
        "explication": "Auteur de 'Component Software: Beyond Object-Oriented Programming'.",
        "pdf": PDF_B3, "page": 2, "crop": (0.0, 0.0, 1.0, 0.34)
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Portraits",
        "question": "Qui est-ce ?",
        "reponses": ["Andrew S. Tanenbaum (AST)", "Clemens Szyperski", "Scott Meyers", "Maurice J. Bach"],
        "bonne": "Andrew S. Tanenbaum (AST)",
        "explication": "Créateur de MINIX et auteur de 'Modern Operating Systems' (MOS).",
        "pdf": PDF_B3, "page": 2, "crop": (0.0, 0.33, 1.0, 0.67)
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Portraits",
        "question": "Qui est-ce ?",
        "reponses": ["Scott Meyers", "Bruce Eckel", "Clemens Szyperski", "Eric S. Raymond"],
        "bonne": "Scott Meyers",
        "explication": "Auteur de 'Effective C++' et 'More Effective C++' (Programming in the Future tense).",
        "pdf": PDF_B3, "page": 2, "crop": (0.0, 0.66, 1.0, 1.0)
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Portraits",
        "question": "Qui est-ce ?",
        "reponses": ["Robert C. Martin (Uncle Bob)", "Donald A. Norman", "Eric S. Raymond", "Grady Booch"],
        "bonne": "Robert C. Martin (Uncle Bob)",
        "explication": "Auteur de 'Clean Code', 'The Clean Coder' et des principes SOLID.",
        "pdf": PDF_B3, "page": 14, "crop": (0.0, 0.0, 1.0, 0.34)
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Portraits",
        "question": "Qui est-ce ?",
        "reponses": ["Donald A. Norman", "Robert C. Martin", "Eric S. Raymond", "Andrew S. Tanenbaum"],
        "bonne": "Donald A. Norman",
        "explication": "Auteur de 'The Design of Everyday Things' (Norman Doors, ergonomie).",
        "pdf": PDF_B3, "page": 14, "crop": (0.0, 0.33, 1.0, 0.67)
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Portraits",
        "question": "Qui est-ce ?",
        "reponses": ["Eric S. Raymond (ESR)", "Donald A. Norman", "Linus Torvalds", "Robert C. Martin"],
        "bonne": "Eric S. Raymond (ESR)",
        "explication": "Auteur de 'The Cathedral and the Bazaar' (1999).",
        "pdf": PDF_B3, "page": 14, "crop": (0.0, 0.66, 1.0, 1.0)
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Portraits",
        "question": "Qui est-ce ?",
        "reponses": ["Grady Booch", "Martin Fowler", "Robert C. Martin", "Scott Meyers"],
        "bonne": "Grady Booch",
        "explication": "Auteur de 'Object-Oriented Analysis and Design with Applications' et co-créateur d'UML.",
        "pdf": PDF_B3, "page": 19
    },

    # ==========================================
    # 3. GRADY BOOCH, SZYPERSKI, MEYERS & JAVA
    # ==========================================
    {
        "theme": "Biblio Part 3",
        "titre": "Booch, Szyperski, Meyers & Java",
        "question": "Quel est le titre du livre de Grady Booch ?",
        "reponses": [
            "Object-Oriented Analysis and Design with Applications (OOAD)",
            "Component Software: Beyond Object-Oriented Programming",
            "Effective C++",
            "Thinking in Java"
        ],
        "bonne": "Object-Oriented Analysis and Design with Applications (OOAD)",
        "explication": "Publié en 1992 par Grady Booch."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Booch, Szyperski, Meyers & Java",
        "question": "Dans quel livre trouve-t-on cette figure (le chat vu par la dame et le vétérinaire) ?",
        "reponses": [
            "Object-Oriented Analysis and Design with Applications (Grady Booch)",
            "UML Distilled (Martin Fowler)",
            "The Design of Everyday Things (Donald Norman)",
            "Design Patterns (GoF)"
        ],
        "bonne": "Object-Oriented Analysis and Design with Applications (Grady Booch)",
        "explication": "Illustre l'abstraction selon le point de vue de l'observateur.",
        "pdf": PDF_B3, "page": 5
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Booch, Szyperski, Meyers & Java",
        "question": "Dans quel livre trouve-t-on cette figure (le marteau : STATE, BEHAVIOR, IDENTITY) ?",
        "reponses": [
            "Object-Oriented Analysis and Design with Applications (Grady Booch)",
            "AntiPatterns (Golden Hammer)",
            "Effective C++ (Scott Meyers)",
            "Clean Coder (Robert C. Martin)"
        ],
        "bonne": "Object-Oriented Analysis and Design with Applications (Grady Booch)",
        "explication": "Illustre les 3 propriétés d'un objet : État, Comportement, Identité.",
        "pdf": PDF_B3, "page": 6
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Booch, Szyperski, Meyers & Java",
        "question": "Dans quel livre trouve-t-on cette figure (Toy Mice, Clockwork Motors, Component Parts, Atoms) ?",
        "reponses": [
            "Object-Oriented Analysis and Design with Applications (Grady Booch)",
            "Component Software (Clemens Szyperski)",
            "Gödel, Escher, Bach (Douglas Hofstadter)",
            "Modern Operating Systems (Andrew Tanenbaum)"
        ],
        "bonne": "Object-Oriented Analysis and Design with Applications (Grady Booch)",
        "explication": "Illustre la décomposition hiérarchique des systèmes.",
        "pdf": PDF_B3, "page": 7
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Booch, Szyperski, Meyers & Java",
        "question": "Quel est le titre du livre de Clemens Szyperski ?",
        "reponses": [
            "Component Software: Beyond Object-Oriented Programming",
            "Object-Oriented Analysis and Design with Applications",
            "The Art of Readable Code",
            "Modern Operating Systems"
        ],
        "bonne": "Component Software: Beyond Object-Oriented Programming",
        "explication": "Ouvrage de référence (1997) sur les composants logiciels."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Booch, Szyperski, Meyers & Java",
        "question": "Quel est le nom du livre de Scott Meyers, et à quel temps dit-il qu'il faut programmer ?",
        "reponses": [
            "Effective C++ / More Effective C++ — programmer au futur ('Programming in the Future tense')",
            "Thinking in Java — programmer au présent",
            "Clean Code — programmer au passé",
            "Refactoring — programmer en parallèle"
        ],
        "bonne": "Effective C++ / More Effective C++ — programmer au futur ('Programming in the Future tense')",
        "explication": "Programmer au futur consiste à coder vers des interfaces pour faciliter les évolutions."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Booch, Szyperski, Meyers & Java",
        "question": "À quel opérateur logique correspond ce symbole ?",
        "reponses": ["Porte logique ET (AND)", "Porte logique OU (OR)", "Porte logique NON (NOT)", "Porte logique XOR"],
        "bonne": "Porte logique ET (AND)",
        "explication": "Symbole de la porte AND (analogie du circuit caché derrière l'interface).",
        "pdf": PDF_B3, "page": 8
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Booch, Szyperski, Meyers & Java",
        "question": "Qui a créé JAVA et en quelle année ?",
        "reponses": [
            "James Gosling (chez Sun Microsystems) en 1995",
            "Bjarne Stroustrup en 1985",
            "Alan Kay en 1970",
            "Guido van Rossum en 1991"
        ],
        "bonne": "James Gosling (chez Sun Microsystems) en 1995",
        "explication": "Java a été créé par James Gosling chez Sun et lancé officiellement en 1995."
    },

    # ==========================================
    # 4. SOLID, UNCLE BOB & POLYMORPHISME
    # ==========================================
    {
        "theme": "Biblio Part 3",
        "titre": "SOLID & Uncle Bob",
        "question": "Que signifie l'acronyme SOLID et qui l'a défini ?",
        "reponses": [
            "Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion — Robert C. Martin (Uncle Bob)",
            "Simple, Object, Logical, Indexed, Distributed — Martin Fowler",
            "Structured, Open, Layered, Integrated, Dynamic — Grady Booch",
            "Safe, Optimized, Linked, Isolated, Durable — C.J. Date"
        ],
        "bonne": "Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion — Robert C. Martin (Uncle Bob)",
        "explication": "L'ouvrage de référence est 'Agile Software Development: Principles, Patterns, and Practices' (2001)."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "SOLID & Uncle Bob",
        "question": "Quel est le surnom de Robert Cecil Martin et qu'a-t-il écrit ?",
        "reponses": [
            "Uncle Bob — 'Agile Software Development: Principles, Patterns, and Practices', 'Clean Code', 'The Clean Coder'",
            "AST — 'Modern Operating Systems'",
            "ESR — 'The Cathedral and the Bazaar'",
            "GoF — 'Design Patterns'"
        ],
        "bonne": "Uncle Bob — 'Agile Software Development: Principles, Patterns, and Practices', 'Clean Code', 'The Clean Coder'",
        "explication": "Robert C. Martin est mondialement connu sous le surnom 'Uncle Bob'."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "SOLID & Uncle Bob",
        "question": "À quel principe SOLID correspond : « Classes should have a single responsibility and thus only a single reason to change » ?",
        "reponses": [
            "Single Responsibility Principle (SRP)",
            "Open/Closed Principle (OCP)",
            "Liskov Substitution Principle (LSP)",
            "Interface Segregation Principle (ISP)"
        ],
        "bonne": "Single Responsibility Principle (SRP)",
        "explication": "Une classe = une seule responsabilité = une seule raison de changer."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "SOLID & Uncle Bob",
        "question": "Que signifie LSP, à quelle affirmation SOLID correspond-il et quel est son équivalent de l'association « is-a » ?",
        "reponses": [
            "Liskov Substitution Principle — 'Objects should be replaceable by their subtypes' — association 'is-substitute for'",
            "Layered System Pattern — 'Depend on abstractions' — association 'has-a'",
            "Logical Storage Principle — 'Open for extension' — association 'uses'",
            "Local Service Proxy — 'Client specific interfaces' — association 'implements'"
        ],
        "bonne": "Liskov Substitution Principle — 'Objects should be replaceable by their subtypes' — association 'is-substitute for'",
        "explication": "Le LSP permet à du vieux code d'appeler du nouveau code sans modification."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "SOLID & Uncle Bob",
        "question": "Pourquoi faut-il privilégier plusieurs interfaces spécifiques à une interface générique (ISP) et pourquoi avoir une interface technique (ex: prise OBD) ?",
        "reponses": [
            "Pour séparer les préoccupations (métier vs diagnostic technique comme OBD) afin que les clients ne dépendent que des méthodes qu'ils utilisent",
            "Pour réduire le nombre de fichiers Java",
            "Pour éviter d'utiliser le polymorphisme",
            "Pour accélérer la compilation"
        ],
        "bonne": "Pour séparer les préoccupations (métier vs diagnostic technique comme OBD) afin que les clients ne dépendent que des méthodes qu'ils utilisent",
        "explication": "ISP (Interface Segregation Principle) : ex. interface Motor (métier) séparée de MotorDiag (technique / OBD)."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "SOLID & Uncle Bob",
        "question": "Quel principe de conception objet permet à du vieux code d'appeler du nouveau code (et à quoi sert le polymorphisme) ?",
        "reponses": [
            "Le Liskov Substitution Principle (LSP) / Polymorphisme : ex. un Client appelle Motor.start() sur n'importe quel nouveau moteur (XJ67, MM12...) sans changer le Client",
            "Le Single Responsibility Principle (SRP)",
            "La persistance des données",
            "Le modèle Cathédrale"
        ],
        "bonne": "Le Liskov Substitution Principle (LSP) / Polymorphisme : ex. un Client appelle Motor.start() sur n'importe quel nouveau moteur (XJ67, MM12...) sans changer le Client",
        "explication": "Grâce à une interface commune, le code client existant fonctionne avec de nouvelles implémentations."
    },

    # ==========================================
    # 5. AGILE, CI/CD, DEVOPS, READABLE CODE & ESR
    # ==========================================
    {
        "theme": "Biblio Part 3",
        "titre": "Agile, CI/CD, DevOps & ESR",
        "question": "Citez un outil de CI/CD et un outil de DevOps vus dans le cours :",
        "reponses": [
            "CI/CD : Jenkins (ou GitLab CI) — DevOps : Git, Jira, Jenkins, SonarQube, Artifactory",
            "CI/CD : PostgreSQL — DevOps : Word",
            "CI/CD : Smalltalk — DevOps : MINIX",
            "CI/CD : Neo4j — DevOps : GraphQL"
        ],
        "bonne": "CI/CD : Jenkins (ou GitLab CI) — DevOps : Git, Jira, Jenkins, SonarQube, Artifactory",
        "explication": "CI/CD = Continuous Integration / Continuous Delivery or Deployment."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Agile, CI/CD, DevOps & ESR",
        "question": "Que signifie le trigramme MVP et quel en est un exemple célèbre du cours ?",
        "reponses": [
            "Minimum Viable Product — ex: livrer un skateboard puis trottinette, vélo, moto, voiture (au lieu d'une roue seule inutilisable)",
            "Most Valuable Programmer — ex: Linus Torvalds",
            "Model View Presenter — ex: Java EE",
            "Minimum Valid Process — ex: Cycle en V"
        ],
        "bonne": "Minimum Viable Product — ex: livrer un skateboard puis trottinette, vélo, moto, voiture (au lieu d'une roue seule inutilisable)",
        "explication": "Un MVP possède juste assez de fonctionnalités pour être utilisable par les premiers utilisateurs et obtenir du feedback."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Agile, CI/CD, DevOps & ESR",
        "question": "En quelle année a été écrit le Manifeste Agile et quel est son 11e principe ?",
        "reponses": [
            "2001 — « The best architectures, requirements, and designs emerge from self-organizing teams »",
            "1994 — « Working software over comprehensive documentation »",
            "1986 — « There is no silver bullet »",
            "2010 — « Release early, release often »"
        ],
        "bonne": "2001 — « The best architectures, requirements, and designs emerge from self-organizing teams »",
        "explication": "Signé en 2001 par 17 auteurs (Kent Beck, Martin Fowler, Robert C. Martin, Ward Cunningham...)."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Agile, CI/CD, DevOps & ESR",
        "question": "Quel est le titre du livre de Dustin Boswell, quelle est la mesure de qualité en revue de code et quel est le ratio lecture/écriture ?",
        "reponses": [
            "The Art of Readable Code — WTF/minute — ratio lecture/écriture supérieur à 10:1",
            "Clean Code — Bugs/jour — ratio 1:1",
            "Refactoring — Lignes/heure — ratio 1:10",
            "The Clean Coder — Commits/semaine — ratio 2:1"
        ],
        "bonne": "The Art of Readable Code — WTF/minute — ratio lecture/écriture supérieur à 10:1",
        "explication": "On passe plus de 10 fois plus de temps à lire du code qu'à l'écrire : minimiser le temps de compréhension est clé."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Agile, CI/CD, DevOps & ESR",
        "question": "Qui a créé JUnit (et quel est le titre de l'ouvrage/langage de patterns de Kent Beck) ?",
        "reponses": [
            "Kent Beck (XP) et Erich Gamma (GoF) — 'Smalltalk Best Practice Patterns' (ou 'Test-Driven Development')",
            "Martin Fowler et Ward Cunningham — 'Refactoring'",
            "Robert C. Martin — 'Clean Code'",
            "Scott Meyers — 'Effective C++'"
        ],
        "bonne": "Kent Beck (XP) et Erich Gamma (GoF) — 'Smalltalk Best Practice Patterns' (ou 'Test-Driven Development')",
        "explication": "JUnit est l'outil emblématique du Test Driven Design (TDD)."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Agile, CI/CD, DevOps & ESR",
        "question": "Quel est le principe de la spirale de Barry Boehm et de l'Iterative Prototyping (Terry Winograd) ?",
        "reponses": [
            "Spirale de Boehm : développement itératif guidé par les risques (Risks Driven) et prototypes — Iterative Prototyping : 'Fail Early and Often'",
            "Développement strictement séquentiel sans jamais revenir en arrière",
            "Écrire tout le code avant de faire le moindre test",
            "Supprimer la phase de conception"
        ],
        "bonne": "Spirale de Boehm : développement itératif guidé par les risques (Risks Driven) et prototypes — Iterative Prototyping : 'Fail Early and Often'",
        "explication": "Hiérarchie : Sketches → Wireframe → Mockup → Prototype."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Agile, CI/CD, DevOps & ESR",
        "question": "Quel est le titre du livre d'Eric S. Raymond, qui a inventé le mode « bazar », et à quel process correspond le modèle « Cathedral » ?",
        "reponses": [
            "'The Cathedral and the Bazaar' (1999) — Mode bazar inventé par Linus Torvalds (Linux) — Cathedral = cycle en V / développement fermé et planifié",
            "'Modern Operating Systems' — inventé par Andrew Tanenbaum — Cathedral = Agile",
            "'Gödel, Escher, Bach' — inventé par Douglas Hofstadter — Cathedral = DevOps",
            "'The Mythical Man-Month' — inventé par Fred Brooks — Cathedral = Scrum"
        ],
        "bonne": "'The Cathedral and the Bazaar' (1999) — Mode bazar inventé par Linus Torvalds (Linux) — Cathedral = cycle en V / développement fermé et planifié",
        "explication": "Le mode Bazar repose sur RERO (Release Early, Release Often) et le développement ouvert."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "Agile, CI/CD, DevOps & ESR",
        "question": "Que signifie GEB ?",
        "reponses": [
            "Gödel, Escher, Bach : An Eternal Golden Braid (Douglas Hofstadter, 1979, Prix Pulitzer 1980)",
            "General Enterprise Bus",
            "Global Engineering Blueprint",
            "Graph Execution Backend"
        ],
        "bonne": "Gödel, Escher, Bach : An Eternal Golden Braid (Douglas Hofstadter, 1979, Prix Pulitzer 1980)",
        "explication": "En français : 'Gödel, Escher, Bach : Les Brins d'une Guirlande Éternelle'."
    },

    # ==========================================
    # 6. UX (DONALD NORMAN) & ARCHITECTURE D'ENTREPRISE
    # ==========================================
    {
        "theme": "Biblio Part 3",
        "titre": "UX (Norman) & Architecture",
        "question": "Qu'évoque cette illustration (plaques de cuisson Poor mapping / Good mapping) ?",
        "reponses": [
            "L'ergonomie / mapping naturel — Donald A. Norman ('The Design of Everyday Things')",
            "Le mapping objet-relationnel (ORM)",
            "L'adaptation d'impédance",
            "Le modèle en couches"
        ],
        "bonne": "L'ergonomie / mapping naturel — Donald A. Norman ('The Design of Everyday Things')",
        "explication": "Un bon produit enseigne intuitivement comment l'utiliser sans manuel.",
        "pdf": PDF_B3, "page": 16
    },
    {
        "theme": "Biblio Part 3",
        "titre": "UX (Norman) & Architecture",
        "question": "Qu'évoque cette illustration (portes avec barre 'PULL' et poignées 'PUSH') ?",
        "reponses": [
            "Les 'Norman Doors' (mauvais design UX : la forme suggère l'action inverse de celle requise)",
            "Le design pattern Adapter",
            "Le principe de ségrégation d'interface",
            "L'encapsulation objet"
        ],
        "bonne": "Les 'Norman Doors' (mauvais design UX : la forme suggère l'action inverse de celle requise)",
        "explication": "Décrit par Donald Norman dans 'The Design of Everyday Things' (1988).",
        "pdf": PDF_B3, "page": 18
    },
    {
        "theme": "Biblio Part 3",
        "titre": "UX (Norman) & Architecture",
        "question": "Que signifie le sigle NAF (cité avec TOGAF et ARCADIA/Capella) ?",
        "reponses": [
            "NATO Architecture Framework",
            "Network Application Framework",
            "New Agile Format",
            "Native Architecture File"
        ],
        "bonne": "NATO Architecture Framework",
        "explication": "Framework d'architecture utilisé en ingénierie système amont (comme TOGAF)."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "UX (Norman) & Architecture",
        "question": "Comment fonctionne un modèle en couches (ex: Hardware / OS / Application) ?",
        "reponses": [
            "Chaque couche fournit une abstraction (interface simplifiée) à la couche supérieure en masquant la complexité des couches inférieures",
            "Toutes les couches communiquent directement avec le matériel sans intermédiaire",
            "Chaque couche duplique exactement le code de la couche inférieure",
            "Il n'existe qu'une seule couche globale"
        ],
        "bonne": "Chaque couche fournit une abstraction (interface simplifiée) à la couche supérieure en masquant la complexité des couches inférieures",
        "explication": "Exemple de Tanenbaum : l'OS transforme un matériel 'laid' (ugly interface) en une belle abstraction (beautiful interface)."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "UX (Norman) & Architecture",
        "question": "À quoi correspondent les colonnes du Framework Zachman ?",
        "reponses": [
            "What (Data), How (Function), Where (Network), Who (People), When (Time), Why (Motivation)",
            "Plan, Code, Build, Test, Deploy, Monitor",
            "Conceptual, Logical, Physical",
            "Stack, Heap, Data, Program"
        ],
        "bonne": "What (Data), How (Function), Where (Network), Who (People), When (Time), Why (Motivation)",
        "explication": "Zachman (1987) croise ces 6 questions (colonnes) avec 6 perspectives (lignes)."
    },
    {
        "theme": "Biblio Part 3",
        "titre": "UX (Norman) & Architecture",
        "question": "Dans l'analogie de la carte routière, quel est le méta-modèle (et à quoi correspond la légende d'un plan) ?",
        "reponses": [
            "La légende du plan = le méta-modèle (la carte = le modèle, le terrain = la réalité)",
            "La légende = la réalité (la carte = le méta-modèle)",
            "La légende = l'instance",
            "La légende = le code source"
        ],
        "bonne": "La légende du plan = le méta-modèle (la carte = le modèle, le terrain = la réalité)",
        "explication": "La légende définit les symboles et règles qui permettent de lire/construire le modèle (la carte)."
    }
]

QUESTIONS = QUESTIONS_OBJECTIFS + QUESTIONS_BIBLIO_1 + QUESTIONS_BIBLIO_2 + QUESTIONS_BIBLIO_3


class QCMApp:
    def __init__(self, root):
        self.root = root
        self.root.title("QCM - Architectures des SGBD (E. Fuchs)")
        self.root.geometry("900x760")

        # Palette mode sombre (fond noir + boutons gris foncé)
        self.bg_main = "#000000"
        self.bg_card = "#262626"      # Gris foncé pour les réponses
        self.bg_hover = "#3a3a3a"     # Gris au survol
        self.bg_header = "#111111"
        self.fg_text = "#ffffff"
        self.fg_muted = "#a3a3a3"
        self.accent = "#333333"       # Gris foncé pour les boutons d'action

        self.root.configure(bg=self.bg_main)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Dark.TCombobox",
            fieldbackground=self.bg_card,
            background=self.bg_card,
            foreground=self.fg_text,
            arrowcolor=self.fg_text
        )

        self.questions_session = []
        self.index = 0
        self.score = 0
        self.erreurs = []
        self.photo_ref = None
        self.repondu = False

        self.afficher_menu()

    def creer_bouton(self, parent, text, command, bg=None, font=("Helvetica", 11), anchor="center", wraplength=0, padx=15, pady=10):
        """Crée un bouton compatible macOS (respecte toujours le fond sombre)."""
        couleur_fond = bg or self.bg_card
        lbl = tk.Label(
            parent, text=text, font=font,
            bg=couleur_fond, fg=self.fg_text,
            anchor=anchor, justify="left" if anchor == "w" else "center",
            wraplength=wraplength, padx=padx, pady=pady,
            cursor="hand2"
        )
        lbl.actif = True

        def on_enter(e):
            if lbl.actif:
                lbl.config(bg=self.bg_hover)

        def on_leave(e):
            if lbl.actif:
                lbl.config(bg=couleur_fond)

        def on_click(e):
            if lbl.actif:
                command()

        lbl.bind("<Enter>", on_enter)
        lbl.bind("<Leave>", on_leave)
        lbl.bind("<Button-1>", on_click)
        return lbl

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def afficher_menu(self):
        self.clear_window()
        frame = tk.Frame(self.root, bg=self.bg_main, pady=40)
        frame.pack(expand=True)

        tk.Label(
            frame, text="QCM - Architectures des Systèmes de Bases de Données",
            font=("Helvetica", 18, "bold"), bg=self.bg_main, fg=self.fg_text
        ).pack(pady=10)

        statut_pdf = "✅ Support des images PDF activé" if PDF_SUPPORT else "⚠️ Installez 'pymupdf' et 'pillow' pour afficher les images des PDF"
        tk.Label(frame, text=statut_pdf, font=("Helvetica", 10), bg=self.bg_main, fg=self.fg_muted).pack(pady=5)

        tk.Label(frame, text="Choisissez un thème :", font=("Helvetica", 12, "bold"), bg=self.bg_main, fg=self.fg_text).pack(pady=(20, 5))
        themes = [
            "Tous les thèmes",
            "Images / Schémas uniquement",
            "Objectifs du cours",
            "Biblio Part 1",
            "Biblio Part 2",
            "Biblio Part 3"
        ]
        self.theme_var = tk.StringVar(value="Tous les thèmes")
        combo = ttk.Combobox(
            frame, textvariable=self.theme_var, values=themes,
            state="readonly", width=35, font=("Helvetica", 11), style="Dark.TCombobox"
        )
        combo.pack(pady=5)

        tk.Label(frame, text="Nombre de questions (laisser vide = toutes) :", font=("Helvetica", 12, "bold"), bg=self.bg_main, fg=self.fg_text).pack(pady=(20, 5))
        self.nb_entry = tk.Entry(
            frame, width=10, font=("Helvetica", 12), justify="center",
            bg=self.bg_card, fg=self.fg_text, insertbackground=self.fg_text, relief="flat"
        )
        self.nb_entry.insert(0, "20")
        self.nb_entry.pack(pady=5, ipady=4)

        btn_start = self.creer_bouton(
            frame, text="Démarrer le QCM", command=self.demarrer_qcm,
            bg=self.accent, font=("Helvetica", 13, "bold"), padx=25, pady=12
        )
        btn_start.pack(pady=30)

    def demarrer_qcm(self):
        theme = self.theme_var.get()
        if theme == "Tous les thèmes":
            pool = QUESTIONS.copy()
        elif theme == "Images / Schémas uniquement":
            pool = [q for q in QUESTIONS if "pdf" in q]
        else:
            pool = [q for q in QUESTIONS if q["theme"] == theme]

        nb_str = self.nb_entry.get().strip()
        if nb_str == "":
            nb = len(pool)
        elif nb_str.isdigit() and 1 <= int(nb_str) <= len(pool):
            nb = int(nb_str)
        else:
            messagebox.showwarning("Attention", f"Entrez un nombre entre 1 et {len(pool)} (ou laissez vide).")
            return

        self.questions_session = random.sample(pool, nb)
        self.index = 0
        self.score = 0
        self.erreurs = []
        self.afficher_question()

    def charger_image_pdf(self, pdf_name, page_num, crop=None):
        if not PDF_SUPPORT or not os.path.exists(pdf_name):
            return None
        try:
            doc = fitz.open(pdf_name)
            page = doc.load_page(page_num)
            rect = page.rect
            if crop:
                x0, y0, x1, y1 = crop
                clip = fitz.Rect(rect.width * x0, rect.height * y0, rect.width * x1, rect.height * y1)
                pix = page.get_pixmap(dpi=150, clip=clip)
            else:
                pix = page.get_pixmap(dpi=110)
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            img.thumbnail((560, 310), Image.Resampling.LANCZOS)
            doc.close()
            return ImageTk.PhotoImage(img)
        except Exception:
            return None

    def afficher_question(self):
        self.clear_window()
        if self.index >= len(self.questions_session):
            self.afficher_resultat()
            return

        self.repondu = False
        q = self.questions_session[self.index]

        # En-tête
        header = tk.Frame(self.root, bg=self.bg_header, pady=12, padx=20)
        header.pack(fill="x")

        sous_titre = f" — {q['titre']}" if "titre" in q else ""
        tk.Label(
            header, text=f"Question {self.index + 1} / {len(self.questions_session)}  |  {q['theme']}{sous_titre}",
            font=("Helvetica", 12, "bold"), bg=self.bg_header, fg=self.fg_text
        ).pack(side="left")

        tk.Label(
            header, text=f"Score : {self.score}",
            font=("Helvetica", 12, "bold"), bg=self.bg_header, fg="#38bdf8"
        ).pack(side="right")

        # Corps
        body = tk.Frame(self.root, bg=self.bg_main, padx=30, pady=15)
        body.pack(fill="both", expand=True)

        tk.Label(
            body, text=q["question"], font=("Helvetica", 14, "bold"),
            bg=self.bg_main, fg=self.fg_text, wraplength=820, justify="left"
        ).pack(anchor="w", pady=(5, 10))

        # Image si présente
        if "pdf" in q:
            self.photo_ref = self.charger_image_pdf(q["pdf"], q["page"], q.get("crop"))
            if self.photo_ref:
                lbl_img = tk.Label(body, image=self.photo_ref, bg="#333333", bd=2, relief="flat")
                lbl_img.pack(pady=8)
            else:
                tk.Label(
                    body, text=f"[Image : {q['pdf']} — slide {q['page'] + 1} introuvable dans ce dossier]",
                    font=("Helvetica", 10, "italic"), bg="#422006", fg="#fde047", padx=10, pady=5
                ).pack(pady=5)

        # Boutons de réponses mélangés
        options = q["reponses"].copy()
        random.shuffle(options)
        self.boutons = []

        for opt in options:
            btn = self.creer_bouton(
                body, text=opt, command=lambda o=opt: self.verifier_reponse(o, q),
                bg=self.bg_card, font=("Helvetica", 11), anchor="w", wraplength=780, padx=15, pady=12
            )
            btn.pack(fill="x", pady=5)
            self.boutons.append(btn)

        self.feedback_lbl = tk.Label(body, text="", font=("Helvetica", 11), bg=self.bg_main, wraplength=820, justify="left")
        self.feedback_lbl.pack(anchor="w", pady=10)

        self.next_btn = self.creer_bouton(
            body, text="Question suivante →", command=self.suivante,
            bg=self.accent, font=("Helvetica", 12, "bold"), padx=20, pady=10
        )

    def verifier_reponse(self, choix, q):
        if self.repondu:
            return
        self.repondu = True

        for btn in self.boutons:
            btn.actif = False
            btn.config(cursor="arrow")
            if btn.cget("text") == q["bonne"]:
                btn.config(bg="#14532d", fg="#86efac")
            elif btn.cget("text") == choix:
                btn.config(bg="#7f1d1d", fg="#fca5a5")

        if choix == q["bonne"]:
            self.score += 1
            self.feedback_lbl.config(text=f"✅ Bonne réponse ! {q['explication']}", fg="#4ade80")
        else:
            self.erreurs.append((q, choix))
            self.feedback_lbl.config(text=f"❌ Mauvaise réponse. {q['explication']}", fg="#f87171")

        self.next_btn.pack(pady=5)

    def suivante(self):
        self.index += 1
        self.afficher_question()

    def rejouer_erreurs(self):
        if not self.erreurs:
            return
        pool = [q for q, _ in self.erreurs]
        random.shuffle(pool)
        self.questions_session = pool
        self.index = 0
        self.score = 0
        self.erreurs = []
        self.afficher_question()

    def afficher_resultat(self):
        self.clear_window()
        total = len(self.questions_session)
        pct = (self.score / total) * 100
        nb_erreurs = len(self.erreurs)

        frame = tk.Frame(self.root, bg=self.bg_main, pady=25, padx=30)
        frame.pack(fill="both", expand=True)

        tk.Label(frame, text="Résultat Final", font=("Helvetica", 22, "bold"), bg=self.bg_main, fg=self.fg_text).pack(pady=(0, 5))
        tk.Label(
            frame,
            text=f"{self.score} / {total}  ({pct:.1f}%)  —  {nb_erreurs} erreur{'s' if nb_erreurs > 1 else ''}",
            font=("Helvetica", 20, "bold"), bg=self.bg_main,
            fg="#4ade80" if nb_erreurs == 0 else "#38bdf8"
        ).pack(pady=(0, 15))

        if self.erreurs:
            tk.Label(
                frame,
                text=f"Récapitulatif de toutes vos erreurs ({nb_erreurs}) :",
                font=("Helvetica", 13, "bold"), bg=self.bg_main, fg="#f87171"
            ).pack(anchor="w", pady=(5, 8))

            # Zone scrollable pour parcourir toutes les erreurs confortablement
            container = tk.Frame(frame, bg=self.bg_main)
            container.pack(fill="both", expand=True)

            scrollbar = tk.Scrollbar(container, orient="vertical")
            scrollbar.pack(side="right", fill="y")

            txt = tk.Text(
                container, font=("Helvetica", 11), wrap="word",
                bg=self.bg_header, fg=self.fg_text, relief="flat",
                padx=15, pady=12, yscrollcommand=scrollbar.set
            )
            txt.pack(side="left", fill="both", expand=True)
            scrollbar.config(command=txt.yview)

            # Styles colorés pour la lisibilité
            txt.tag_configure("theme", foreground="#38bdf8", font=("Helvetica", 10, "bold"))
            txt.tag_configure("question", foreground="#ffffff", font=("Helvetica", 12, "bold"))
            txt.tag_configure("mauvaise", foreground="#f87171", font=("Helvetica", 11))
            txt.tag_configure("bonne", foreground="#4ade80", font=("Helvetica", 11, "bold"))
            txt.tag_configure("explication", foreground="#d4d4d4", font=("Helvetica", 10, "italic"))
            txt.tag_configure("sep", foreground="#333333")

            for idx, (q, rep) in enumerate(self.erreurs, 1):
                sous_titre = f" — {q['titre']}" if "titre" in q else ""
                txt.insert("end", f"Erreur {idx}/{nb_erreurs}  |  {q['theme']}{sous_titre}\n", "theme")
                txt.insert("end", f"❓ {q['question']}\n", "question")
                if "pdf" in q:
                    txt.insert("end", f"   🖼️ Source : {q['pdf']} (slide {q['page'] + 1})\n", "explication")
                txt.insert("end", f"   ❌ Votre réponse : {rep}\n", "mauvaise")
                txt.insert("end", f"   ✅ Bonne réponse : {q['bonne']}\n", "bonne")
                txt.insert("end", f"   💡 {q['explication']}\n", "explication")
                txt.insert("end", "─" * 75 + "\n\n", "sep")

            txt.config(state="disabled")
        else:
            tk.Label(
                frame,
                text="🎉 Parfait ! Vous n'avez fait aucune erreur sur cette session.",
                font=("Helvetica", 14, "bold"), bg=self.bg_main, fg="#4ade80"
            ).pack(expand=True)

        # Boutons d'action en bas
        btn_bar = tk.Frame(frame, bg=self.bg_main)
        btn_bar.pack(pady=18)

        if self.erreurs:
            btn_retry = self.creer_bouton(
                btn_bar, text=f"Rejouer mes {nb_erreurs} erreur{'s' if nb_erreurs > 1 else ''}",
                command=self.rejouer_erreurs,
                bg="#7f1d1d", font=("Helvetica", 12, "bold"), padx=20, pady=10
            )
            btn_retry.pack(side="left", padx=10)

        btn_menu = self.creer_bouton(
            btn_bar, text="Retour au menu", command=self.afficher_menu,
            bg=self.accent, font=("Helvetica", 12, "bold"), padx=20, pady=10
        )
        btn_menu.pack(side="left", padx=10)


if __name__ == "__main__":
    root = tk.Tk()
    app = QCMApp(root)
    root.mainloop()
