"""
Verification Script (V2).
Validates mathematical correctness of indices and carbon logic without starting a server.
"""

import numpy as np
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from core.indices import compute_gli, compute_vari, compute_exg
from core.carbon import CarbonEngine

def test_pure_green():
    print("Testing Pure Green Image...")
    # R=0, G=1, B=0
    shape = (10, 10)
    r = np.zeros(shape)
    g = np.ones(shape)
    b = np.zeros(shape)
    
    gli = compute_gli(r, g, b)
    # GLI = (2 - 0 - 0) / (2 + 0 + 0) = 1.0
    assert np.allclose(gli, 1.0), f"GLI should be 1.0, got {np.mean(gli)}"
    
    vari = compute_vari(r, g, b)
    # VARI = (1 - 0) / (1 + 0 - 0) = 1.0
    assert np.allclose(vari, 1.0), f"VARI should be 1.0, got {np.mean(vari)}"
    
    print("✓ Pure Green Test Passed")

def test_carbon_stress():
    print("Testing Carbon Stress Logic...")
    engine = CarbonEngine(stress_threshold=0.5)
    
    # Healthy (High indices, e.g. 1.0) -> Low Stress (0.0)
    healthy_indices = {
        'gli': np.ones((10, 10)),
        'vari': np.ones((10, 10))
    }
    res_healthy = engine.analyze(healthy_indices)
    assert res_healthy.mean_stress < 0.1, f"Healthy vegetation should have low stress, got {res_healthy.mean_stress}"
    
    # Dead/Soil (Low indices, e.g. -0.5) -> High Stress
    dead_indices = {
        'gli': np.full((10, 10), -0.5),
        'vari': np.full((10, 10), -0.5)
    }
    res_dead = engine.analyze(dead_indices)
    assert res_dead.mean_stress > 0.6, f"Dead vegetation should have high stress, got {res_dead.mean_stress}"
    
    print("✓ Carbon Logic Test Passed")

if __name__ == "__main__":
    try:
        test_pure_green()
        test_carbon_stress()
        print("\nALL TESTS PASSED")
    except AssertionError as e:
        print(f"\nFAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
