import { useState } from 'react';
import { Upload, Activity, AlertCircle, CheckCircle2, FileUp, Cpu, LayoutDashboard } from 'lucide-react';
import { api } from './api';
import type { AnalysisResult } from './api';
import { HistogramChart } from './components/HistogramChart';

function App() {
  const [file, setFile] = useState<File | null>(null);
  const [uploading, setUploading] = useState(false);
  const [analyzing, setAnalyzing] = useState(false);
  const [result, setResult] = useState<AnalysisResult | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleUpload = async () => {
    if (!file) return;
    setUploading(true);
    setError(null);
    try {
      const upRes = await api.upload(file);
      const imageId = upRes.data.image_id;

      setUploading(false);
      setAnalyzing(true);

      const anaRes = await api.analyze(imageId);
      setResult(anaRes.data);
    } catch (err) {
      console.error(err);
      setError("Process Failed. Check backend connection.");
    } finally {
      setUploading(false);
      setAnalyzing(false);
    }
  };

  return (
    <div className="min-h-screen bg-background text-foreground flex flex-col font-sans">
      {/* Top Bar */}
      <nav className="border-b h-14 flex items-center px-6 gap-2 bg-card">
        <Activity className="h-5 w-5 text-primary" />
        <span className="font-semibold text-lg tracking-tight">CarbonFlux<span className="text-muted-foreground font-normal">V2</span></span>
        <div className="ml-auto flex items-center gap-2">
          <span className="text-xs font-mono text-muted-foreground bg-secondary px-2 py-1 rounded">
            AI Engine: Online
          </span>
          <div className="h-2 w-2 rounded-full bg-green-500 animate-pulse"></div>
        </div>
      </nav>

      {/* Main Content */}
      <main className="flex-1 container mx-auto p-6 space-y-8">

        {/* Input Section */}
        {!result && (
          <div className="max-w-xl mx-auto space-y-6 animate-in fade-in slide-in-from-bottom-4">
            <div className="rounded-xl border p-8 bg-card shadow-sm text-center">
              <div className="mb-6 flex justify-center">
                <div className="h-16 w-16 bg-primary/10 rounded-full flex items-center justify-center">
                  <FileUp className="h-8 w-8 text-primary" />
                </div>
              </div>
              <h2 className="text-2xl font-semibold mb-2">Ingest Imagery</h2>
              <p className="text-muted-foreground mb-8">Upload RGB TIFF/PNG for Multispectral AI Analysis</p>

              <div className="relative group cursor-pointer">
                <input
                  type="file"
                  className="absolute inset-0 opacity-0 cursor-pointer z-10"
                  onChange={(e) => setFile(e.target.files?.[0] || null)}
                  accept="image/*"
                />
                <div className="border-2 border-dashed rounded-lg p-10 group-hover:bg-muted/50 transition-colors">
                  {file ? (
                    <div className="font-medium text-primary flex items-center justify-center gap-2">
                      <CheckCircle2 className="h-5 w-5" />
                      {file.name}
                    </div>
                  ) : (
                    <span className="font-medium text-muted-foreground">Select File or Drag & Drop</span>
                  )}
                </div>
              </div>

              <div className="mt-8">
                <button
                  onClick={handleUpload}
                  disabled={!file || uploading || analyzing}
                  className="w-full bg-primary text-primary-foreground hover:bg-primary/90 px-4 py-3 rounded-lg font-medium transition-colors disabled:opacity-50 flex items-center justify-center gap-2"
                >
                  {uploading ? "Uploading..." : analyzing ? (
                    <>
                      <Cpu className="h-4 w-4 animate-spin" /> Processing AI Models...
                    </>
                  ) : "Initialize Mission Control"}
                </button>
              </div>
              {error && (
                <div className="mt-4 p-3 bg-destructive/10 text-destructive text-sm rounded-md">
                  {error}
                </div>
              )}
            </div>
          </div>
        )}

        {/* Mission Control Dashboard */}
        {result && (
          <div className="space-y-8 animate-in fade-in duration-700">
            <div className="flex items-center justify-between">
              <h2 className="text-2xl font-bold flex items-center gap-2">
                <LayoutDashboard className="h-6 w-6 text-muted-foreground" />
                Mission Control
              </h2>
              <button onClick={() => setResult(null)} className="text-sm text-muted-foreground hover:text-primary">
                Start New Analysis
              </button>
            </div>

            {/* KPI Row */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
              <div className="p-4 rounded-xl border bg-card">
                <p className="text-xs text-muted-foreground uppercase font-bold">Health Score</p>
                <p className="text-3xl font-mono mt-2 text-green-500">
                  {((1 - result.mean_stress) * 100).toFixed(1)}
                </p>
              </div>
              <div className="p-4 rounded-xl border bg-card">
                <p className="text-xs text-muted-foreground uppercase font-bold">Avg Stress (CSI)</p>
                <p className="text-3xl font-mono mt-2 text-yellow-500">
                  {result.mean_stress.toFixed(3)}
                </p>
              </div>
              <div className="p-4 rounded-xl border bg-card">
                <p className="text-xs text-muted-foreground uppercase font-bold">Critical Area</p>
                <p className="text-3xl font-mono mt-2 text-destructive">
                  {(result.stress_area_fraction * 100).toFixed(1)}%
                </p>
              </div>
              <div className="p-4 rounded-xl border bg-card">
                <p className="text-xs text-muted-foreground uppercase font-bold">AI Clusters</p>
                <p className="text-3xl font-mono mt-2 text-blue-500">3</p>
              </div>
            </div>

            {/* Visualizations Row 1: Maps */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
              <div className="rounded-xl border bg-card overflow-hidden">
                <div className="p-3 border-b bg-muted/20 text-xs font-bold uppercase tracking-wider flex justify-between">
                  <span>Analysis Heatmap</span>
                  <span className="text-red-500">Stress Detection</span>
                </div>
                <div className="p-4 flex justify-center bg-black/5">
                  <img src={`http://localhost:8000${result.heatmap_url}`} className="max-h-96 rounded shadow-sm" />
                </div>
              </div>
              <div className="rounded-xl border bg-card overflow-hidden">
                <div className="p-3 border-b bg-muted/20 text-xs font-bold uppercase tracking-wider flex justify-between">
                  <span>AI Segmentation (K-Means)</span>
                  <span className="text-blue-500">Unsupervised Learning</span>
                </div>
                <div className="p-4 flex justify-center bg-black/5">
                  {result.cluster_map_url ? (
                    <img src={`http://localhost:8000${result.cluster_map_url}`} className="max-h-96 rounded shadow-sm" />
                  ) : (
                    <span className="text-muted-foreground py-20">Clustering Failed</span>
                  )}
                </div>
              </div>
            </div>

            {/* Visualizations Row 2: Histograms (20 Charts Req) */}
            <div>
              <h3 className="text-lg font-semibold mb-4">Spectral Distribution Analysis</h3>
              <div className="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-4 gap-4">
                <HistogramChart title="Green Leaf Index (GLI)" data={result.histograms['gli']} color="#22c55e" />
                <HistogramChart title="Visual Atm. Resist. (VARI)" data={result.histograms['vari']} color="#10b981" />
                <HistogramChart title="Triangular Greenness (TGI)" data={result.histograms['tgi']} color="#14b8a6" />
                <HistogramChart title="Excess Green (ExG)" data={result.histograms['exg']} color="#84cc16" />

                <HistogramChart title="Norm. Green Red Diff (NGRDI)" data={result.histograms['ngrdi']} color="#eab308" />
                <HistogramChart title="Excess Red (ExR)" data={result.histograms['exr']} color="#ef4444" />
                <HistogramChart title="Excess Blue (ExB)" data={result.histograms['exb']} color="#3b82f6" />
                <HistogramChart title="Composite Stress" data={result.histograms['stress']} color="#f97316" />
              </div>
            </div>
          </div>
        )}

      </main>
    </div>
  );
}

export default App;
