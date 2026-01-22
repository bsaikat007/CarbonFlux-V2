"""
Verification Script (AI/ML).
"""

import numpy as np
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from core.indices import compute_gli, compute_vari, compute_exg, compute_tgi
from core.carbon import CarbonEngine
from core.ml import VegetationClassifier

def test_ml_pipeline():
    print("Testing AI/ML Pipeline...")
    
    # Create Synthetic Image (Gradient)
    x = np.linspace(-1, 1, 100)
    y = np.linspace(-1, 1, 100)
    xx, yy = np.meshgrid(x, y)
    
    # Simulate Indices
    indices = {
        'gli': xx, # Gradient Left to Right
        'vari': yy, # Gradient Top to Bottom
        'exg': (xx + yy) / 2
    }
    
    engine = CarbonEngine()
    result = engine.analyze("test_id", indices)
    
    # Verify Histograms
    assert 'gli' in result.histograms
    assert len(result.histograms['gli'].counts) == 20
    print("✓ Histogram Generation Passed")
    
    # Verify Clustering
    assert result.cluster_map is not None
    assert result.cluster_map.shape == (100, 100)
    print("✓ K-Means Clustering Passed")
    
    print("\nALL AI/ML TESTS PASSED")

if __name__ == "__main__":
    test_ml_pipeline()
