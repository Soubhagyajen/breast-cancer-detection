import os
import pickle
import warnings
import numpy as np
from django.shortcuts import render
from django.conf import settings
from .forms import CancerPredictionForm, FEATURE_NAMES

# Load model once at module level for performance
MODEL_PATH = os.path.join(settings.BASE_DIR, 'breast_cancer_model.pkl')
with open(MODEL_PATH, 'rb') as f:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        model = pickle.load(f)


def predict_view(request):
    prediction = None
    prediction_label = None
    confidence = None

    if request.method == 'POST':
        form = CancerPredictionForm(request.POST)
        if form.is_valid():
            # Extract features in the correct order
            features = [form.cleaned_data[name] for name, _ in FEATURE_NAMES]
            features_array = np.array([features])

            # Make prediction
            result = model.predict(features_array)[0]

            if result == 'M':
                prediction = 'malignant'
                prediction_label = 'Malignant'
            else:
                prediction = 'benign'
                prediction_label = 'Benign'

            # Try to get probability if the model supports it
            try:
                probabilities = model.predict_proba(features_array)[0]
                if result == 'M':
                    confidence = round(probabilities[1] * 100, 2)
                else:
                    confidence = round(probabilities[0] * 100, 2)
            except Exception:
                confidence = None
    else:
        form = CancerPredictionForm()

    return render(request, 'predictor/index.html', {
        'form': form,
        'prediction': prediction,
        'prediction_label': prediction_label,
        'confidence': confidence,
    })
