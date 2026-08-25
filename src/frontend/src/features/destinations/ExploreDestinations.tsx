import React, { useEffect, useState } from 'react';

export const ExploreDestinations: React.FC = () => {
  const [destinations, setDestinations] = useState<any[]>([]);
  const [selected, setSelected] = useState<any>(null);

  useEffect(() => {
    fetch('/api/v1/destinations')
      .then(res => res.json())
      .then(data => setDestinations(data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div className="glass-card">
      <h2>Explore Zimbabwe (Destination Portal)</h2>
      <p style={{ color: 'var(--text-muted)' }}>Discover world-class national parks, UNESCO heritage sites, and wild safari destinations.</p>

      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '1rem', marginTop: '1.5rem' }}>
        {destinations.map(d => (
          <div
            key={d.id}
            onClick={() => setSelected(d)}
            style={{
              background: 'rgba(0,0,0,0.4)',
              border: selected?.id === d.id ? '2px solid var(--primary-gold)' : '1px solid var(--card-border)',
              borderRadius: '12px',
              padding: '1rem',
              cursor: 'pointer',
              transition: 'transform 0.2s'
            }}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <h3 style={{ margin: 0, color: 'var(--primary-gold)' }}>{d.name}</h3>
              <span className="badge-verified">{d.category}</span>
            </div>
            <p style={{ color: 'var(--text-muted)', fontSize: '0.85rem' }}>{d.region}</p>
            <p style={{ fontSize: '0.9rem' }}>{d.description}</p>
          </div>
        ))}
      </div>

      {/* Screen 03: Detail View */}
      {selected && (
        <div style={{ marginTop: '2rem', padding: '1.5rem', background: 'rgba(245, 158, 11, 0.1)', borderRadius: '12px', border: '1px solid var(--primary-gold)' }}>
          <h3>📍 {selected.name} Overview</h3>
          <p>{selected.description}</p>
          <p><strong>Coordinates (PostGIS WGS84):</strong> Latitude {selected.latitude}, Longitude {selected.longitude}</p>
          <button className="btn-primary" onClick={() => alert(`Exploring listings near ${selected.name}`)}>View Available Lodges & Tours</button>
        </div>
      )}
    </div>
  );
};
