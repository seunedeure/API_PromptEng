# ============================
# IMPORTS
# ============================

import os          # Permet d'accéder aux variables d'environnement
import sys         # Permet de récupérer les arguments de la ligne de commande
from openai import OpenAI  # Client officiel OpenAI


# ============================
# RÉCUPÉRATION DE LA CLÉ API
# ============================

# On récupère la clé API stockée dans les variables d'environnement
api_key = os.getenv("OPENAI_API_KEY")

# Si la clé n'existe pas, on affiche une erreur claire
if not api_key:
    print("❌ Erreur : la variable OPENAI_API_KEY n'est pas définie.")
    sys.exit(1)


# ============================
# RÉCUPÉRATION DU PROMPT
# ============================

# sys.argv contient ce que tu tapes dans le terminal
# sys.argv[0] = nom du fichier
# sys.argv[1] = premier argument (ton prompt)
if len(sys.argv) < 2:
    print("❌ Erreur : tu dois fournir un prompt.")
    print('Exemple : python chat_openai.py "Explique les listes en Python"')
    sys.exit(1)

# On transforme tous les mots du prompt en une seule phrase
prompt = " ".join(sys.argv[1:])


# ============================
# INITIALISATION DU CLIENT OPENAI
# ============================

client = OpenAI(api_key=api_key)


# ============================
# APPEL À L'API
# ============================

response = client.chat.completions.create(
    model="gpt-4o-mini",   # Modèle économique et suffisant pour débuter
    messages=[
        {
            "role": "system",
            "content": "Tu es un professeur de Python très pédagogue."
        },
        {
            "role": "user",
            "content": prompt
        }
    ]
)


# ============================
# AFFICHAGE DE LA RÉPONSE
# ============================

# On récupère uniquement le texte de la réponse
answer = response.choices[0].message.content

print("\n🤖 Réponse de l'IA :\n")
print(answer)
