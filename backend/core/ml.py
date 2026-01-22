"""
Machine Learning Engine (V2).
Unsupervised learning for vegetation segmentation.
"""

import numpy as np
from sklearn.cluster import KMeans
from dataclasses import dataclass
from typing import List, Dict

@dataclass
class ClusterResult:
    labels_map: np.ndarray
    centroids: List[List[float]]
    intertia: float

class VegetationClassifier:
    def __init__(self, n_clusters: int = 3):
        # 3 clusters: Healthy, Stressed, Background/Soil
        self.kmeans = KMeans(n_clusters=n_clusters, n_init=10, random_state=42)
        
    def segment(self, features: np.ndarray) -> ClusterResult:
        """
        Perform K-Means clustering on pixel features.
        Features shape: (Height * Width, N_Features)
        """
        # Subsample for speed if image is huge
        if features.shape[0] > 100000:
            train_features = features[np.random.choice(features.shape[0], 10000, replace=False)]
        else:
            train_features = features
            
        self.kmeans.fit(train_features)
        
        # Predict all pixels
        labels = self.kmeans.predict(features)
        
        return ClusterResult(
            labels_map=labels,
            centroids=self.kmeans.cluster_centers_.tolist(),
            intertia=float(self.kmeans.inertia_)
        )
