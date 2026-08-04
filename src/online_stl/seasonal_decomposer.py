import numpy as np
from typing import Tuple
from loguru import logger

class OnlineSTLDecomposer:
    """
    Online Seasonal-Trend Decomposition using Holt-Winters Double Exponential Smoothing.
    Extracts stationary Residual stream R_t = Y_t - Trend_t - Seasonal_t in O(1) time per event.
    """
    def __init__(self, period: int = 24, alpha: float = 0.2, beta: float = 0.1):
        self.period = period
        self.alpha = alpha
        self.beta = beta
        self.trend = 0.0
        self.level = 0.0
        self.seasonal_buffer = np.zeros(period)
        self.step = 0

    def process_sample(self, value: float) -> Tuple[float, float, float]:
        """
        Decomposes streaming scalar into (Trend, Seasonal, Residual).
        """
        idx = self.step % self.period
        
        if self.step == 0:
            self.level = value
            self.trend = 0.0
            residual = 0.0
        else:
            prev_level = self.level
            seasonal = self.seasonal_buffer[idx]
            
            # Double Exponential Trend & Level Update
            self.level = self.alpha * (value - seasonal) + (1.0 - self.alpha) * (prev_level + self.trend)
            self.trend = self.beta * (self.level - prev_level) + (1.0 - self.beta) * self.trend
            
            residual = value - self.level - self.trend - seasonal
            self.seasonal_buffer[idx] += 0.05 * residual # Update seasonal memory

        self.step += 1
        return self.level + self.trend, self.seasonal_buffer[idx], residual
