from fastapi import APIRouter, HTTPException
import cv2
import numpy as np
import os
from ..models import AnalysisRequest, AnalysisResponse, Histogram
from ...core.indices import (
    compute_gli, compute_vari, compute_exg, 
    compute_tgi, compute_ngrdi, compute_exr, compute_exb
)
from ...core.carbon import CarbonEngine

router = APIRouter()
UPLOAD_DIR = "backend/data/uploads"
OUTPUT_DIR = "backend/data/outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_image(req: AnalysisRequest):
    # Find file
    target_path = None
    for ext in ["png", "jpg", "jpeg", "tif"]:
        path = os.path.join(UPLOAD_DIR, f"{req.image_id}.{ext}")
        if os.path.exists(path):
            target_path = path
            break
            
    if not target_path:
        raise HTTPException(status_code=404, detail="Image not found")
        
    # Load Image
    img = cv2.imread(target_path)
    if img is None:
        raise HTTPException(status_code=400, detail="Coult not read image")
        
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    
    # Normalize
    img_norm = img.astype(np.float32) / 255.0
    r, g, b = img_norm[:,:,0], img_norm[:,:,1], img_norm[:,:,2]
    
    # Compute ALL Indices for the "20 Graphs" requirement
    indices = {
        'gli': compute_gli(r, g, b),
        'vari': compute_vari(r, g, b),
        'exg': compute_exg(r, g, b),
        'tgi': compute_tgi(r, g, b),
        'ngrdi': compute_ngrdi(r, g, b),
        'exr': compute_exr(r, g, b),
        'exb': compute_exb(r, g, b)
    }
    
    # Carbon Analysis (AI Enriched)
    engine = CarbonEngine(stress_threshold=req.stress_threshold)
    result = engine.analyze(req.image_id, indices)
    
    # 1. Save Stress Heatmap
    heatmap_norm = (result.stress_map * 255).astype(np.uint8)
    heatmap_color = cv2.applyColorMap(heatmap_norm, cv2.COLORMAP_JET)
    stress_name = f"{req.image_id}_stress.png"
    cv2.imwrite(os.path.join(OUTPUT_DIR, stress_name), heatmap_color)
    
    # 2. Save Cluster Map (AI Segmentation)
    # Map 0,1,2 labels to Colors
    if result.cluster_map is not None:
        cluster_vis = np.zeros_like(img, dtype=np.uint8)
        # 0: Healthy (Green), 1: Stressed (Yellow), 2: Soil (Brown/Red)
        # Note: K-Means labels are random idx, so colors might swap between runs.
        # Ideally we sort centroids to map 0->Healthy etc. For prototype, we just map distinct colors.
        colors = [
            [0, 255, 0],   # Green
            [255, 255, 0], # Yellow
            [139, 69, 19]  # Brown
        ]
        
        for i in range(3):
            mask = result.cluster_map == i
            cluster_vis[mask] = colors[i]
            
        cluster_name = f"{req.image_id}_cluster.png"
        cv2.imwrite(os.path.join(OUTPUT_DIR, cluster_name), cv2.cvtColor(cluster_vis, cv2.COLOR_RGB2BGR))
    else:
        cluster_name = None

    # Convert histograms for Pydantic
    api_histograms = {}
    for k, h in result.histograms.items():
        api_histograms[k] = Histogram(bins=h.bins, counts=h.counts)

    return AnalysisResponse(
        image_id=req.image_id,
        mean_stress=result.mean_stress,
        stress_area_fraction=result.stress_area_fraction,
        heatmap_url=f"/files/outputs/{stress_name}",
        cluster_map_url=f"/files/outputs/{cluster_name}" if cluster_name else None,
        histograms=api_histograms
    )
