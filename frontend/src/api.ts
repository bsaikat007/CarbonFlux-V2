import axios from 'axios';

const API_BASE = 'http://localhost:8000/api';

export interface HistogramData {
    bins: number[];
    counts: number[];
}

export interface AnalysisResult {
    mean_stress: number;
    stress_area_fraction: number;
    heatmap_url: string;
    cluster_map_url?: string;
    histograms: Record<string, HistogramData>;
}

export const api = {
    upload: async (file: File) => {
        const formData = new FormData();
        formData.append('file', file);
        return axios.post(`${API_BASE}/upload`, formData);
    },
    analyze: async (imageId: string) => {
        return axios.post<AnalysisResult>(`${API_BASE}/analyze`, {
            image_id: imageId,
            stress_threshold: 0.5
        });
    }
};
