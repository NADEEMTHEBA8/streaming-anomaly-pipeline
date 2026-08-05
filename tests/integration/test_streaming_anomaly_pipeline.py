import pytest
from src.online_stl.seasonal_decomposer import OnlineSTLDecomposer
from src.anomaly.half_space_trees import HalfSpaceTreesAnomalyDetector

def test_streaming_anomaly_detection_pipeline():
    decomposer = OnlineSTLDecomposer(period=24)
    detector = HalfSpaceTreesAnomalyDetector(n_trees=10, height=6)

    anomalies_detected = 0
    
    # Process 200 normal samples + 1 massive spike anomaly at step 150
    for step in range(200):
        if step == 150:
            val = 5000.0 # Extreme operational anomaly spike
        else:
            val = 100.0 + (step * 0.1)
            
        trend, seasonal, residual = decomposer.process_sample(val)
        score, is_anomaly = detector.score_and_update(residual)
        
        if is_anomaly:
            anomalies_detected += 1

    assert anomalies_detected >= 1 # Successfully isolated streaming anomaly
