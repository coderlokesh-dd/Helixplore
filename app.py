# app.py

import os
import numpy as np
import tensorflow as tf
import joblib
from flask import Flask, request, jsonify, render_template
from knowledge_loader import PhylumKnowledgeBase

# =============================================================================
# 1. Initialize Flask App and Load Model Components
# =============================================================================
print("--- Initializing Flask App and loading model... ---")
app = Flask(__name__, template_folder='templates')

# --- Load Model Components ONCE at startup ---
try:
    MODEL_FILE = 'eDNA_classifier_model.h5'
    ENCODER_FILE = 'label_encoder.pkl'
    PARAMS_FILE = 'model_parameters.txt'
    
    model = tf.keras.models.load_model(MODEL_FILE)
    label_encoder = joblib.load(ENCODER_FILE)
    with open(PARAMS_FILE, 'r') as f:
        max_length = int(f.read())
    kb = PhylumKnowledgeBase()
    
    print("Model and components loaded successfully.")

except Exception as e:
    print(f"CRITICAL ERROR: Could not load model files. The app cannot start. Error: {e}")

# =============================================================================
# 2. Define Preprocessing Function
# =============================================================================
def preprocess_new_sequences(sequences, max_len):
    """Takes a list of raw DNA sequences and prepares them for the model."""
    mapping = {'A': 0, 'C': 1, 'G': 2, 'T': 3, 'N': -1}
    iupac_map = { 'R':-1, 'Y':-1, 'S':-1, 'W':-1, 'K':-1, 'M':-1, 'B':-1, 'D':-1, 'H':-1, 'V':-1 }
    
    X_encoded = []
    for seq in sequences:
        encoded_seq = [mapping.get(base, iupac_map.get(base, -1)) for base in seq.upper()]
        X_encoded.append(encoded_seq)

    X_padded = tf.keras.preprocessing.sequence.pad_sequences(X_encoded, maxlen=max_len, padding='post', value=-1)
    X_one_hot = tf.keras.utils.to_categorical(X_padded + 1, num_classes=5)
    return X_one_hot

# =============================================================================
# 3. Define Flask Routes
# =============================================================================

@app.route('/')
def home():
    """Serves the main user interface page."""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """
    Receives sequences, runs the model, sorts and filters results,
    and returns the top 5 known and potential matches.
    """
    data = request.get_json()
    if not data or 'sequences' not in data:
        return jsonify({'error': 'Invalid input'}), 400

    sequences = data['sequences']
    
    try:
        processed_sequences = preprocess_new_sequences(sequences, max_length)
        predictions = model.predict(processed_sequences)

        all_results = []
        num_classes = len(label_encoder.classes_)
        for i, seq in enumerate(sequences):
            probs = predictions[i]
            pred_index = np.argmax(probs)
            confidence = float(probs[pred_index])
            phylum = label_encoder.inverse_transform([pred_index])[0]
            
            # Top 3 predictions
            top_3_idx = np.argsort(probs)[-3:][::-1]
            top_predictions = []
            for idx in top_3_idx:
                top_predictions.append({
                    "phylum": label_encoder.inverse_transform([idx])[0],
                    "probability": float(probs[idx]) * 100
                })
                
            # Novelty score
            safe_probs = np.maximum(probs, 1e-9)
            entropy = -np.sum(safe_probs * np.log(safe_probs))
            max_entropy = np.log(num_classes)
            novelty_score = float(entropy / max_entropy) if max_entropy > 0 else 0.0

            result = {
                'id': i,
                'phylum': phylum,
                'confidence': confidence * 100,
                'sequence_snippet': seq[:60] + ('...' if len(seq) > 60 else ''),
                'is_low_confidence': confidence < 0.70,
                'novelty_score': novelty_score,
                'top_predictions': top_predictions
            }
            # Enrich with knowledge base
            result = kb.enrich_result(result)
            all_results.append(result)
        
        # Separate into high and low confidence lists
        known_matches = [r for r in all_results if not r['is_low_confidence']]
        potential_discoveries = [r for r in all_results if r['is_low_confidence']]

        # Sort both lists by confidence (highest first)
        known_matches.sort(key=lambda x: x['confidence'], reverse=True)
        potential_discoveries.sort(key=lambda x: x['confidence'], reverse=True)

        # Return the top 5 of each category
        return jsonify({
            "known_matches": known_matches[:5],
            "potential_discoveries": potential_discoveries[:5]
        })

    except Exception as e:
        print(f"ERROR during prediction: {e}")
        return jsonify({'error': 'Failed to process sequences.'}), 500

if __name__ == '__main__':
    app.run(debug=True)