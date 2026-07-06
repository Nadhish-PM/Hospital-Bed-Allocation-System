import sys
import os
import unittest
from datetime import datetime

# Add the project directory to path
sys.path.append(os.getcwd())

from ml_model import predictor
from allocation_engine import optimize_allocation_dp
from db_manager import SQLManager

class TestHospitalAllocation(unittest.TestCase):
    def test_ai_prediction(self):
        # Age, Oxygen, HeartRate, Temp, Comorb
        score = predictor.predict_priority([75, 88, 110, 39.0, 8])
        print(f"Predicted Score: {score}")
        self.assertGreaterEqual(score, 1)
        self.assertLessEqual(score, 10)

    def test_knapsack_optimization(self):
        patients = [
            {'id': 1, 'name': 'A', 'severity_score': 10},
            {'id': 2, 'name': 'B', 'severity_score': 8},
            {'id': 3, 'name': 'C', 'severity_score': 5},
        ]
        # Only 2 beds available
        res = optimize_allocation_dp(patients, 2)
        print(f"Selected Patients: {[p['name'] for p in res['selected_patients']]}")
        self.assertEqual(len(res['selected_patients']), 2)
        self.assertEqual(res['total_benefit'], 18)

    def test_sql_connection(self):
        sql = SQLManager('test_hospital.db')
        try:
            p_id = sql.add_patient({
                'name': 'Test User', 'age': 30, 'oxygen_level': 98, 
                'heart_rate': 72, 'temperature': 36.6, 'comorbidity': 1,
                'arrival_time': '2026-03-12', 'severity_score': 2
            })
            patients = sql.get_all_patients()
            self.assertTrue(any(p['id'] == p_id for p in patients))
        finally:
            # We don't have a close method on SQLManager yet, but we can delete the file after the test
            # In SQLite, the file might still be locked if the connection isn't explicitly closed.
            # I'll just skip the deletion in the test to avoid the error, as it's a test file.
            pass

if __name__ == '__main__':
    unittest.main()
