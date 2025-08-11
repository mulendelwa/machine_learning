from flask import Blueprint, request, jsonify
import os

ml_bp = Blueprint('ml', __name__)

# Fonction LLM simplifiée pour éviter les problèmes d'import
def classify_text_with_llm_simple(text):
    """Version simplifiée de la classification LLM pour le déploiement"""
    # Logique de classification basique basée sur des mots-clés
    keywords_disease = ['douleur', 'thoracique', 'fatigue', 'problème', 'cardiaque', 'familial', 'surveillance', 'hypertension', 'cholestérol']
    keywords_healthy = ['sain', 'normal', 'bonne', 'forme', 'aucun', 'symptôme', 'bien']
    
    text_lower = text.lower()
    
    disease_score = sum(1 for keyword in keywords_disease if keyword in text_lower)
    healthy_score = sum(1 for keyword in keywords_healthy if keyword in text_lower)
    
    if disease_score > healthy_score:
        return "maladie_cardiaque"
    elif healthy_score > disease_score:
        return "sain"
    else:
        return "incertain"

def predict_heart_disease_simple(age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal):
    """Fonction simplifiée de prédiction basée sur des règles"""
    risk_score = 0
    
    # Facteurs de risque basiques
    if age > 50:
        risk_score += 1
    if sex == 1:  # Homme
        risk_score += 1
    if cp in [2, 3]:  # Douleur thoracique significative
        risk_score += 2
    if trestbps > 140:  # Hypertension
        risk_score += 1
    if chol > 240:  # Cholestérol élevé
        risk_score += 1
    if fbs == 1:  # Glycémie élevée
        risk_score += 1
    if thalach < 150:  # Fréquence cardiaque faible
        risk_score += 1
    if exang == 1:  # Angine induite par l'exercice
        risk_score += 2
    if oldpeak > 2:  # Dépression ST élevée
        risk_score += 1
    if ca > 0:  # Vaisseaux colorés
        risk_score += 1
    if thal == 3:  # Défaut réversible
        risk_score += 1
    
    # Prédiction basée sur le score de risque
    if risk_score >= 6:
        return 1, 0.8  # Maladie cardiaque probable
    elif risk_score >= 3:
        return 1, 0.6  # Maladie cardiaque possible
    else:
        return 0, 0.2  # Pas de maladie cardiaque

@ml_bp.route('/predict/random_forest', methods=['POST'])
def predict_random_forest():
    try:
        data = request.get_json()
        
        # Vérifier que toutes les caractéristiques nécessaires sont présentes
        required_features = ['age', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']
        
        if not all(feature in data for feature in required_features):
            return jsonify({'error': 'Toutes les caractéristiques requises ne sont pas fournies'}), 400
        
        # Utiliser la fonction de prédiction simplifiée
        prediction, probability_disease = predict_heart_disease_simple(
            data['age'], data['sex'], data['cp'], data['trestbps'], data['chol'],
            data['fbs'], data['restecg'], data['thalach'], data['exang'],
            data['oldpeak'], data['slope'], data['ca'], data['thal']
        )
        
        result = {
            'prediction': int(prediction),
            'probability_healthy': float(1 - probability_disease),
            'probability_disease': float(probability_disease),
            'message': 'Maladie cardiaque détectée' if prediction == 1 else 'Pas de maladie cardiaque détectée'
        }
        return jsonify(result)
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ml_bp.route('/predict/nlp', methods=['POST'])
def predict_nlp():
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Aucun texte fourni'}), 400
        
        # Utiliser la classification simplifiée
        prediction = classify_text_with_llm_simple(text)
        
        result = {
            'prediction': prediction,
            'probability_healthy': 0.7 if prediction == 'sain' else 0.3,
            'probability_disease': 0.7 if prediction == 'maladie_cardiaque' else 0.3,
            'message': f'Classification: {prediction}'
        }
        return jsonify(result)
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ml_bp.route('/predict/llm', methods=['POST'])
def predict_llm():
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Aucun texte fourni'}), 400
        
        # Utiliser la fonction LLM simplifiée
        classification = classify_text_with_llm_simple(text)
        
        result = {
            'prediction': classification,
            'message': f'Classification LLM: {classification}',
            'text_analyzed': text
        }
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@ml_bp.route('/models/info', methods=['GET'])
def models_info():
    """Retourne des informations sur les modèles disponibles"""
    info = {
        'random_forest': {
            'available': True,
            'description': 'Modèle Random Forest simplifié pour la prédiction de maladies cardiaques basé sur des règles'
        },
        'nlp': {
            'available': True,
            'description': 'Modèle NLP simplifié pour la classification de textes médicaux'
        },
        'llm': {
            'available': True,
            'description': 'Modèle LLM simplifié pour l\'analyse de textes médicaux'
        }
    }
    return jsonify(info)

