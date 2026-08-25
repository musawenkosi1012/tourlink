import React, { useState } from 'react';

export const AIItineraryGenerator: React.FC = () => {
  const [prompt, setPrompt] = useState('Find me a budget 3-day wildlife trip to Victoria Falls');
  const [loading, setLoading] = useState(false);
  const [itinerary, setItinerary] = useState<any>(null);

  const handleGenerate = async () => {
    setLoading(true);
    try {
      const response = await fetch('/api/v1/ai/generate-itinerary', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ prompt })
      });
      const data = await response.json();
      setItinerary(data);
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="glass-card">
      <h2>AI Tourism Itinerary Generator (Grounded)</h2>
      <p style={{ color: 'var(--text-muted)' }}>
        AI prompt responses are strictly grounded in verified TourLink database records & prices.
      </p>

      <div style={{ display: 'flex', gap: '1rem', marginBottom: '1.5rem' }}>
        <input
          type="text"
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          style={{
            flex: 1,
            padding: '0.75rem',
            borderRadius: '8px',
            border: '1px solid var(--card-border)',
            background: 'rgba(0,0,0,0.3)',
            color: '#fff'
          }}
        />
        <button className="btn-primary" onClick={handleGenerate} disabled={loading}>
          {loading ? 'Generating...' : 'Generate Itinerary'}
        </button>
      </div>

      {itinerary && (
        <div style={{ background: 'rgba(0,0,0,0.4)', padding: '1rem', borderRadius: '8px' }}>
          <h3>{itinerary.title} <span className="badge-verified">VERIFIED GROUNDED</span></h3>
          <p><strong>Destination:</strong> {itinerary.destination}</p>
          <p><strong>Calculated Total Cost:</strong> ${itinerary.total_cost_usd} {itinerary.currency}</p>

          <h4>Scheduled Items:</h4>
          <ul>
            {itinerary.items?.map((item: any, idx: number) => (
              <li key={idx}>
                Day {item.day}: <strong>[{item.type}]</strong> {item.title} — ${item.price_usd} USD
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};
