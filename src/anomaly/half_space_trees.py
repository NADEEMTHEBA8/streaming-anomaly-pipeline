import time
import numpy as np
from river.anomaly import HalfSpaceTrees
from loguru import logger

class HalfSpaceTreesAnomalyDetector:
    """
    Streaming Half-Space Trees (HST) Anomaly Detector.
    Maintains dynamic node mass bounds in O(T * h) time complexity per event.
    """
    def __init__(self, n_trees: int = 25, height: int = 10, window_size: int = 50):
        self.hst = HalfSpaceTrees(n_trees=n_trees, height=height, window_size=window_size, seed=42)

    def score_and_update(self, residual_feature: float) -> Tuple[float, bool]:
        """
        Calculates streaming anomaly score and updates online tree mass counts.
        """
        start = time.perf_counter()
        sample = {"residual": residual_feature}
        
        # 1. Compute Anomaly Score
        score = self.hst.score_one(sample)
        
        # 2. Update Mass Count Traversals
        self.hst.learn_one(sample)
        
        latency_ms = (time.perf_counter() - start) * 1000.0
        is_anomaly = score > 0.50
        
        return float(score), is_anomaly
