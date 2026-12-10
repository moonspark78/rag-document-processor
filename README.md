# rag-document-processor

Outil de préparation de documents pour un pipeline **RAG** (Retrieval-Augmented Generation). Il découpe des textes en morceaux (*chunks*) adaptés aux modèles de langage (LLM), afin de les indexer puis de les retrouver au moment de la recherche.

## Pourquoi découper les documents ?

Un LLM ne peut lire qu'une quantité limitée de texte à la fois. Dans un système RAG, on découpe donc les documents en petits morceaux, on les indexe, puis on ne renvoie au modèle que les morceaux les plus pertinents pour répondre à une question.

Un **chevauchement** (*overlap*) entre deux morceaux consécutifs évite de couper une idée en deux et de perdre du contexte à la frontière.

## Fonctionnalités

- Découpage d'un texte en chunks de taille configurable
- Chevauchement configurable entre les chunks

## Prérequis

- Python 3.9 ou supérieur

## Installation

```bash
git clone https://github.com/moonspark78/rag-document-processor.git
cd rag-document-processor
```

Aucune dépendance externe n'est nécessaire pour l'instant.

## Utilisation

```python
from llm_chunks import split_into_chunks

texte = "Votre long document ici..."

chunks = split_into_chunks(texte, chunk_size=100, overlap=20)

for i, chunk in enumerate(chunks):
    print(f"Chunk {i} : {chunk}")
```

### Paramètres

| Paramètre    | Valeur par défaut | Description                                        |
|--------------|-------------------|----------------------------------------------------|
| `text`       | (obligatoire)     | Le texte à découper                                |
| `chunk_size` | `100`             | Taille maximale d'un chunk                         |
| `overlap`    | `20`              | Taille du chevauchement entre deux chunks voisins  |

## Structure du projet

```
rag-document-processor/
├── llm_chunks.py   # Fonction de découpage en chunks
└── README.md
```

## Feuille de route

- [ ] Lecture de fichiers (PDF, TXT, DOCX)
- [ ] Génération d'embeddings
- [ ] Stockage dans une base vectorielle
- [ ] Recherche des chunks les plus pertinents
- [ ] Tests unitaires

## Auteur

[moonspark78](https://github.com/moonspark78)