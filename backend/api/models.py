from pydantic import BaseModel
from typing import List, Dict, Optional

class Histogram(BaseModel):
    bins: List[float]
    counts: List[int]

class ImageMetadata(BaseModel):
    filename: str
    content_type: str
    size_bytes: int

class AnalysisRequest(BaseModel):
    image_id: str
    stress_threshold: float = 0.5

class AnalysisResponse(BaseModel):
    image_id: str
    mean_stress: float
    stress_area_fraction: float
    # New Visuals
    heatmap_url: Optional[str] = None
    cluster_map_url: Optional[str] = None
    # Data for Charts
    histograms: Dict[str, Histogram]
