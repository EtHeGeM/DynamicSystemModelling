import React, { useState, useEffect, useRef } from 'react';
import {
    LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
    AreaChart, Area
} from 'recharts';
import { Settings, Zap, Cpu, Activity, Info, Play, Pause, RotateCcw, Box } from 'lucide-react';
import { motion, useAnimation } from 'framer-motion';
import axios from 'axios';

// --- VISUAL COMPONENTS ---

const DamperVisual = ({ value, maxValue }) => {
    // Normalize value for display (0 to 100px movement)
    const x = (value / maxValue) * 100 || 0;

    return (
        <div style={{ height: '200px', width: '100%', position: 'relative', borderBottom: '2px solid #334155', background: 'rgba(255,255,255,0.02)', borderRadius: '12px', overflow: 'hidden' }}>
            {/* Wall */}
            <div style={{ position: 'absolute', left: 0, top: 0, bottom: 0, width: '10px', background: '#475569' }} />

            {/* Spring (Simple SVG) */}
            <svg style={{ position: 'absolute', left: '10px', top: '90px', width: `${40 + x}px`, height: '20px' }} preserveAspectRatio="none">
                <path d={`M 0 10 L 5 0 L 15 20 L 25 0 L 35 20 L 45 0 L 55 20 L ${40 + x} 10`} fill="none" stroke="#94a3b8" strokeWidth="2" />
            </svg>

            {/* Damper */}
            <div style={{ position: 'absolute', left: '10px', top: '130px', width: '100px', height: '20px', display: 'flex', alignItems: 'center' }}>
                <div style={{ width: '40px', height: '15px', border: '2px solid #94a3b8', borderRight: 'none' }} />
                <div style={{ width: '2px', height: '20px', background: '#94a3b8', marginLeft: `${x}px` }} />
                <div style={{ width: '60px', height: '2px', background: '#94a3b8' }} />
            </div>

            {/* Mass Block */}
            <motion.div
                animate={{ x: 100 + x }}
                transition={{ type: "spring", stiffness: 300, damping: 30 }}
                style={{
                    position: 'absolute', left: 0, top: '70px',
                    width: '60px', height: '60px',
                    background: 'linear-gradient(135deg, #3b82f6, #1d4ed8)',
                    borderRadius: '8px',
                    display: 'flex', alignItems: 'center', justifyContent: 'center',
                    boxShadow: '0 10px 15px -3px rgba(59, 130, 246, 0.5)'
                }}
            >
                <span style={{ fontWeight: 'bold' }}>M</span>
            </motion.div>
            <div style={{ position: 'absolute', bottom: '10px', right: '10px', fontSize: '0.75rem', color: '#64748b' }}>Pos x(t): {value.toFixed(4)}</div>
        </div>
    );
};

const CircuitVisual = ({ value, maxValue }) => {
    const charge = Math.min(1, Math.abs(value / maxValue));
    return (
        <div style={{ height: '200px', width: '100%', position: 'relative', background: 'rgba(255,255,255,0.02)', borderRadius: '12px', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
            <svg width="300" height="150" viewBox="0 0 300 150">
                {/* Wires */}
                <path d="M 50 75 L 100 75 M 130 75 L 180 75 M 220 75 L 250 75 M 250 75 L 250 120 L 50 120 L 50 75" fill="none" stroke="#475569" strokeWidth="2" />

                {/* Resistor */}
                <path d="M 100 75 L 105 65 L 110 85 L 115 65 L 120 85 L 125 65 L 130 75" fill="none" stroke="#f59e0b" strokeWidth="2" />

                {/* Inductor */}
                <path d="M 180 75 C 185 55, 195 55, 200 75 C 205 55, 215 55, 220 75" fill="none" stroke="#10b981" strokeWidth="2" />

                {/* Capacitor */}
                <line x1="145" y1="60" x2="145" y2="90" stroke="#3b82f6" strokeWidth="4" />
                <line x1="155" y1="60" x2="155" y2="90" stroke="#3b82f6" strokeWidth="4" />

                {/* Glow effect for charging */}
                <rect x="145" y="60" width="10" height="30" fill="#3b82f6" opacity={charge * 0.5} />

                <text x="100" y="50" fill="#94a3b8" fontSize="12">R</text>
                <text x="140" y="50" fill="#94a3b8" fontSize="12">C</text>
                <text x="190" y="50" fill="#94a3b8" fontSize="12">L</text>
            </svg>
            <div style={{ position: 'absolute', bottom: '10px', right: '10px', fontSize: '0.75rem', color: '#64748b' }}>Voltage Vc(t): {value.toFixed(2)}V</div>
        </div>
    );
};

// --- MAIN APP ---

const App = () => {
    const [activeTab, setActiveTab] = useState('mechanical');
    const [params, setParams] = useState({
        mechanical: { M: 3, k: 270, b: 18 },
        electrical: { R: 8, L: 0.4, C: 0.00005 }
    });
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(false);

    // Animation state
    const [isPlaying, setIsPlaying] = useState(false);
    const [progress, setProgress] = useState(0); // 0 to length of response
    const timerRef = useRef(null);

    const fetchAnalysis = async (type) => {
        setLoading(true);
        try {
            const res = await axios.post(`/api/analyze/${type}`, params[type]);
            const chartData = res.data.time.map((t, i) => ({
                time: t.toFixed(2),
                value: res.data.response[i]
            }));
            setData({ ...res.data, chartData });
            setProgress(0);
            setIsPlaying(false);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchAnalysis(activeTab);
    }, [activeTab]);

    useEffect(() => {
        if (isPlaying && data) {
            timerRef.current = setInterval(() => {
                setProgress(prev => {
                    if (prev >= data.response.length - 1) {
                        setIsPlaying(false);
                        return prev;
                    }
                    return prev + 1;
                });
            }, 30); // ~33fps
        } else {
            clearInterval(timerRef.current);
        }
        return () => clearInterval(timerRef.current);
    }, [isPlaying, data]);

    const currentVal = data ? data.response[progress] : 0;
    const maxVal = data ? Math.max(...data.response) : 1;

    return (
        <div className="container" style={{ padding: '2rem', maxWidth: '1400px', margin: '0 auto' }}>
            <header style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '3rem' }}>
                <div>
                    <h1 style={{ fontSize: '2.5rem', letterSpacing: '-0.02em', background: 'linear-gradient(to right, #3b82f6, #10b981)', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }}>
                        ControlX Engine
                    </h1>
                    <p style={{ color: '#94a3b8' }}>Real-time Dynamics & Visual Simulation</p>
                </div>
                <div style={{ display: 'flex', gap: '1rem', background: 'rgba(255,255,255,0.05)', padding: '0.4rem', borderRadius: '12px' }}>
                    <button
                        className="btn-tab"
                        style={{
                            background: activeTab === 'mechanical' ? '#3b82f6' : 'transparent',
                            color: 'white', border: 'none', padding: '0.6rem 1.2rem', borderRadius: '8px', cursor: 'pointer', transition: '0.2s'
                        }}
                        onClick={() => setActiveTab('mechanical')}
                    >
                        Mechanical
                    </button>
                    <button
                        className="btn-tab"
                        style={{
                            background: activeTab === 'electrical' ? '#3b82f6' : 'transparent',
                            color: 'white', border: 'none', padding: '0.6rem 1.2rem', borderRadius: '8px', cursor: 'pointer', transition: '0.2s'
                        }}
                        onClick={() => setActiveTab('electrical')}
                    >
                        Electrical
                    </button>
                </div>
            </header>

            <main style={{ display: 'grid', gridTemplateColumns: '350px 1fr', gap: '2rem' }}>
                {/* Sidebar Controls */}
                <aside style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
                    <section className="glass-card" style={{ padding: '1.5rem' }}>
                        <h3 style={{ marginBottom: '1.2rem', fontSize: '1.1rem', color: '#e2e8f0' }}>System Parameters</h3>
                        <div style={{ display: 'flex', flexDirection: 'column', gap: '1.2rem' }}>
                            {Object.keys(params[activeTab]).map(key => (
                                <div key={key}>
                                    <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.4rem' }}>
                                        <label style={{ fontSize: '0.8rem', color: '#94a3b8' }}>{key}</label>
                                        <span style={{ fontSize: '0.8rem', color: '#3b82f6' }}>{params[activeTab][key]}</span>
                                    </div>
                                    <input
                                        type="range"
                                        min={key === 'C' ? 0.00001 : 0.1}
                                        max={key === 'C' ? 0.001 : 500}
                                        step={key === 'C' ? 0.00001 : 1}
                                        value={params[activeTab][key]}
                                        onChange={(e) => setParams({
                                            ...params,
                                            [activeTab]: { ...params[activeTab], [key]: parseFloat(e.target.value) }
                                        })}
                                        style={{ width: '100%', accentColor: '#3b82f6' }}
                                    />
                                </div>
                            ))}
                            <button className="btn-primary" onClick={() => fetchAnalysis(activeTab)} disabled={loading}>
                                {loading ? 'Crunching Math...' : 'Update & Re-simulate'}
                            </button>
                        </div>
                    </section>

                    <section className="glass-card" style={{ padding: '1.5rem' }}>
                        <h3 style={{ marginBottom: '1rem', fontSize: '1.1rem' }}>Simulation Visual</h3>
                        {activeTab === 'mechanical' ? (
                            <DamperVisual value={currentVal} maxValue={maxVal} />
                        ) : (
                            <CircuitVisual value={currentVal} maxValue={maxVal} />
                        )}
                        <div style={{ display: 'flex', justifyContent: 'center', gap: '1rem', marginTop: '1rem' }}>
                            <button
                                onClick={() => setIsPlaying(!isPlaying)}
                                style={{ background: 'rgba(255,255,255,0.1)', border: 'none', padding: '0.5rem', borderRadius: '50%', cursor: 'pointer', color: 'white' }}
                            >
                                {isPlaying ? <Pause size={20} /> : <Play size={20} />}
                            </button>
                            <button
                                onClick={() => setProgress(0)}
                                style={{ background: 'rgba(255,255,255,0.1)', border: 'none', padding: '0.5rem', borderRadius: '50%', cursor: 'pointer', color: 'white' }}
                            >
                                <RotateCcw size={20} />
                            </button>
                        </div>
                    </section>
                </aside>

                {/* Dashoard Area */}
                <section style={{ display: 'flex', flexDirection: 'column', gap: '1.5rem' }}>
                    <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '1.5rem' }}>
                        {data && [
                            { label: 'Overshoot', value: data.metrics.overshoot.toFixed(2), unit: '%', icon: <Zap color="#f59e0b" /> },
                            { label: 'Settling Time', value: data.metrics.settling_time.toFixed(3), unit: 's', icon: <Activity color="#3b82f6" /> },
                            { label: 'Rise Time', value: data.metrics.rise_time.toFixed(3), unit: 's', icon: <Cpu color="#10b981" /> },
                            { label: 'Stability', value: data.is_stable ? 'Pass' : 'Fail', unit: '', icon: <Info color="#10b981" /> },
                        ].map(m => (
                            <div key={m.label} className="glass-card" style={{ padding: '1.2rem', display: 'flex', alignItems: 'center', gap: '0.8rem' }}>
                                <div style={{ padding: '0.6rem', borderRadius: '10px', background: 'rgba(255,255,255,0.05)' }}>{m.icon}</div>
                                <div>
                                    <div style={{ fontSize: '0.7rem', textTransform: 'uppercase', color: '#94a3b8' }}>{m.label}</div>
                                    <div className="metric-value" style={{ fontSize: '1.2rem' }}>{m.value} <small className="metric-unit">{m.unit}</small></div>
                                </div>
                            </div>
                        ))}
                    </div>

                    <div className="glass-card" style={{ padding: '2rem', flex: 1, minHeight: '400px' }}>
                        <h3 style={{ marginBottom: '1.5rem' }}>Response Curve vs. Time</h3>
                        {data && (
                            <ResponsiveContainer width="100%" height="90%">
                                <AreaChart data={data.chartData}>
                                    <defs>
                                        <linearGradient id="colorValue" x1="0" y1="0" x2="0" y2="1">
                                            <stop offset="5%" stopColor="#3b82f6" stopOpacity={0.3} />
                                            <stop offset="95%" stopColor="#3b82f6" stopOpacity={0} />
                                        </linearGradient>
                                    </defs>
                                    <CartesianGrid strokeDasharray="3 3" stroke="rgba(255,255,255,0.05)" />
                                    <XAxis dataKey="time" stroke="#64748b" />
                                    <YAxis stroke="#64748b" />
                                    <Tooltip
                                        contentStyle={{ background: '#1e293b', border: '1px solid rgba(255,255,255,0.1)', borderRadius: '8px' }}
                                        itemStyle={{ color: '#3b82f6' }}
                                    />
                                    <Area type="monotone" dataKey="value" stroke="#3b82f6" strokeWidth={3} fillOpacity={1} fill="url(#colorValue)" />
                                    {/* Progress Line */}
                                    <Line type="monotone" dataKey="none" stroke="transparent" dot={false} strokeDasharray="5 5" />
                                </AreaChart>
                            </ResponsiveContainer>
                        )}
                    </div>
                </section>
            </main>
        </div>
    );
};

export default App;
