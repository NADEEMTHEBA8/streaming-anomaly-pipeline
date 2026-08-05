import pytest
from src.online_stl.seasonal_decomposer import OnlineSTLDecomposer

def test_online_stl_decomposition():
    decomposer = OnlineSTLDecomposer(period=12)
    
    # Process 50 streaming steps
    for i in range(50):
        val = 10.0 + (i * 0.5) + (5.0 if i % 12 == 0 else 0.0)
        trend, seasonal, residual = decomposer.process_sample(val)
        
        assert isinstance(trend, float)
        assert isinstance(seasonal, float)
        assert isinstance(residual, float)
