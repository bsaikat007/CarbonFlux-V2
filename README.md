# CarbonFlux V2

## Overview

CarbonFlux V2 is an advanced multispectral analysis platform designed to assess vegetation health and carbon sequestration potential using RGB imagery. The system employs unsupervised machine learning (K-Means clustering) and a suite of spectral indices to provide automated, high-precision analytics for environmental monitoring.

## Features

- **AI Segmentation**: Unsupervised K-Means clustering automatically segments vegetation into varying health categories without manual thresholding.
- **Spectral Analysis**: Computes 8+ vegetation indices including GLI, VARI, TGI, NGRDI, ExG, ExR, and ExB.
- **Mission Control Dashboard**: A unified interface displaying real-time health scores, stress heatmaps, and spectral distribution histograms.
- **High-Performance Architecture**: Built on a FastAPI backend for efficient data processing and a Vite + React frontend for a responsive user experience.

## Architecture

The project follows a modern client-server architecture:

- **Backend**: Python (FastAPI, NumPy, OpenCV, Scikit-Learn)
- **Frontend**: TypeScript (React, Vite, Recharts, Tailwind CSS)

## Installation

### Prerequisites

- Python 3.9+
- Node.js 18+

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the API server:
   ```bash
   uvicorn main:app --reload
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```

## Usage

1. Launch the application at `http://localhost:5173`.
2. Upload a high-resolution RGB image of the target vegetation area.
3. Initiate the analysis to generate heatmaps, cluster maps, and spectral histograms.

## License

Proprietary Software. All rights reserved.
