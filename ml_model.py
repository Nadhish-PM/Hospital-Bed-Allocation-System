import numpy as np
from sklearn.linear_model import LogisticRegression
import joblib

class SeverityPredictor:
    def __init__(self):
        # In a real scenario, we would load a pre-trained model.
        # For this academic prototype, we initialize with logical coefficients.
        self.model = LogisticRegression(max_iter=1000)
        # Features: Age, Oxygen, HeartRate, Temp, Comorbidity
        # We'll use a simple threshold-based scoring if no data is available to train,
        # but the requirement asks for scikit-learn.
        self._mock_train()

    def _mock_train(self):
        # Generate synthetic training data
        # priority_score = f(oxygen, heart_rate, temp, age, comorbidity)
        X = []
        y = []
        for _ in range(100):
            age = np.random.randint(20, 90)
            o2 = np.random.randint(80, 100)
            hr = np.random.randint(60, 120)
            temp = np.random.uniform(36.0, 40.0)
            comorb = np.random.randint(1, 10)
            
            # Simple heuristic for "Ground Truth" priority (1-10)
            score = 0
            if o2 < 90: score += 4
            elif o2 < 94: score += 2
            
            if temp > 38.5: score += 2
            if age > 70: score += 1
            if comorb > 5: score += 2
            if hr > 100: score += 1
            
            score = min(10, max(1, score))
            X.append([age, o2, hr, temp, comorb])
            y.append(score)
        
        self.model.fit(X, y)

    def predict_priority(self, patient_data):
        """
        patient_data: list/array [age, oxygen_level, heart_rate, temperature, comorbidity_level]
        Returns int: 1-10
        """
        features = np.array(patient_data).reshape(1, -1)
        return int(self.model.predict(features)[0])

# Singleton instance
predictor = SeverityPredictor()
