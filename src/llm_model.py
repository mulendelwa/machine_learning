
import openai
import os

# Assurez-vous que votre clé API OpenAI est définie comme variable d'environnement
# os.environ["OPENAI_API_KEY"] = "VOTRE_CLE_API_OPENAI"

# Fonction pour classifier le texte en utilisant l'API OpenAI
def classify_text_with_llm(text):
    client = openai.OpenAI()
    try:
        response = client.chat.completions.create(
            model="gemini-2.5-flash",
            messages=[
                {"role": "system", "content": "Vous êtes un assistant médical expert en classification de textes liés aux maladies cardiaques. Votre tâche est de classer le texte fourni. Indiquez si le texte suggère une condition cardiaque ou un facteur de risque (maladie_cardiaque), ou s'il indique l'absence de problèmes de santé liés au cœur (sain)."},
                {"role": "user", "content": f"Texte à classer: {text}"}
            ],
            max_tokens=20,
            temperature=0.0
        )
        classification_raw = response.choices[0].message.content.strip().lower()
        if "maladie_cardiaque" in classification_raw or "condition cardiaque" in classification_raw or "facteur de risque" in classification_raw:
            return "maladie_cardiaque"
        elif "sain" in classification_raw or "absence de problèmes" in classification_raw or "pas de problèmes" in classification_raw:
            return "sain"
        else:
            return "incertain"
    except Exception as e:
        return f"Erreur lors de l'appel à l'API OpenAI: {e}"

# Exemples d'utilisation
if __name__ == "__main__":
    print(f"Classification pour 'Le patient présente des douleurs thoraciques': {classify_text_with_llm('Le patient présente des douleurs thoraciques')}")
    print(f"Classification pour 'Le patient est en pleine forme': {classify_text_with_llm('Le patient est en pleine forme')}")
    print(f"Classification pour 'Historique familial de problèmes cardiaques': {classify_text_with_llm('Historique familial de problèmes cardiaques')}")
    print(f"Classification pour 'Pas de symptômes': {classify_text_with_llm('Pas de symptômes')}")


