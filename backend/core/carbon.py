"""
Carbon Stress Engine (V2 - AI Enhanced).
"""

import numpy as np
from dataclasses import dataclass, field
from typing import Dict, List, Optional
from .ml import VegetationClassifier

@dataclass
class Histogram:
    bins: List[float]
    counts: List[int]

@dataclass
class CarbonAnalysisResult:
    image_id: str
    stress_map: np.ndarray
    mean_stress: float
    stress_area_fraction: float
    # New Fields
    histograms: Dict[str, Histogram] = field(default_factory=dict)
    cluster_map: Optional[np.ndarray] = None
    cluster_centroids: List[List[float]] = field(default_factory=list)

class CarbonEngine:
    def __init__(self, stress_threshold: float = 0.5):
        self.stress_threshold = stress_threshold
        self.classifier = VegetationClassifier(n_clusters=3)
        
    def analyze(self, image_id: str, indices: Dict[str, np.ndarray]) -> CarbonAnalysisResult:
        # 1. Standard Stress Logic
        gli = indices.get('gli')
        vari = indices.get('vari')
        
        if gli is None or vari is None:
            raise ValueError("GLI and VARI required")
            
        stress_gli = 1.0 - np.clip((gli + 1) / 2, 0, 1)
        stress_vari = 1.0 - np.clip((vari + 1) / 2, 0, 1)
        final_stress = (0.6 * stress_gli) + (0.4 * stress_vari)
        
        # 2. Compute Histograms for ALL indices
        histograms = {}
        for name, data in indices.items():
            counts, bins = np.histogram(data, bins=20, range=(-1, 1))
            histograms[name] = Histogram(
                bins=bins.tolist(),
                counts=counts.tolist()
            )
            
        # Also histogram for Stress
        s_counts, s_bins = np.histogram(final_stress, bins=20, range=(0, 1))
        histograms['stress'] = Histogram(bins=s_bins.tolist(), counts=s_counts.tolist())

        # 3. AI Clustering
        # Flatten and stack features
        h, w = final_stress.shape
        # Use GLI, VARI, ExG as features
        features = []
        feature_names = ['gli', 'vari', 'exg'] 
        valid_features = [k for k in feature_names if k in indices]
        
        if valid_features:
            stacked = np.dstack([indices[k] for k in valid_features])
            flat_features = stacked.reshape(-1, len(valid_features))
            
            # Clean NaNs
            flat_features = np.nan_to_num(flat_features)
            
            cluster_res = self.classifier.segment(flat_features)
            cluster_map = cluster_res.labels_map.reshape(h, w)
            centroids = cluster_res.centroids
        else:
            cluster_map = np.zeros_like(final_stress, dtype=int)
            centroids = []

        mean_val = float(np.mean(final_stress))
        stressed_pixels = np.count_nonzero(final_stress > self.stress_threshold)
        fraction = stressed_pixels / final_stress.size
        
        return CarbonAnalysisResult(
            image_id=image_id,
            stress_map=final_stress,
            mean_stress=mean_val,
            stress_area_fraction=fraction,
            histograms=histograms,
            cluster_map=cluster_map,
            cluster_centroids=centroids
        )
