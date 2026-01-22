import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Cell } from 'recharts';

interface HistogramChartProps {
    data: { bins: number[], counts: number[] };
    color: string;
    title: string;
}

export function HistogramChart({ data, color, title }: HistogramChartProps) {
    if (!data) return null;

    // Transform for Recharts
    // bins is edges (N+1), counts is N. We take left edge.
    const chartData = data.counts.map((count, i) => ({
        bin: data.bins[i].toFixed(2),
        count: count
    }));

    return (
        <div className="h-48 w-full border rounded-lg bg-card p-4 flex flex-col">
            <h4 className="text-xs font-semibold text-muted-foreground uppercase mb-2">{title}</h4>
            <div className="flex-1">
                <ResponsiveContainer width="100%" height="100%">
                    <BarChart data={chartData}>
                        <XAxis dataKey="bin" hide />
                        <YAxis hide />
                        <Tooltip
                            contentStyle={{ backgroundColor: 'hsl(var(--card))', borderRadius: '4px', border: '1px solid hsl(var(--border))' }}
                            itemStyle={{ color: 'hsl(var(--foreground))' }}
                            cursor={{ fill: 'hsl(var(--muted))' }}
                        />
                        <Bar dataKey="count" fill={color} radius={[2, 2, 0, 0]} />
                    </BarChart>
                </ResponsiveContainer>
            </div>
        </div>
    );
}
