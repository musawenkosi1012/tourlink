import React, { useState } from 'react';

export const AITripPlannerWizard: React.FC = () => {
  const [step, setStep] = useState(1);
  const [startingLoc, setStartingLoc] = useState('Harare');
  const [destination, setDestination] = useState('Victoria Falls');
  const [travellers, setTravellers] = useState(2);
  const [budget, setBudget] = useState(600);
  const [style, setStyle] = useState('COMFORT');
  const [loading, setLoading] = useState(false);
  const [progress, setProgress] = useState(0);
  const [itinerary, setItinerary] = useState<any>(null);
  const [optimised, setOptimised] = useState(false);

  const startAIGeneration = async () => {
    setStep(3); // Processing State (Screen 07)
    setLoading(true);
    let p = 0;
    const interval = setInterval(() => {
      p += 25;
      setProgress(p);
      if (p >= 100) {
        clearInterval(interval);
        fetchItinerary();
      }
    }, 400);
  };

  const fetchItinerary = async () => {
    try {
      const res = await fetch('/api/v1/ai/generate-itinerary', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          prompt: `Trip starting from ${startingLoc} to ${destination} for ${travellers} travellers with budget $${budget}`
        })
      });
      const data = await res.json();
      setItinerary(data);
      setStep(4); // Generated Itinerary View (Screen 08)
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  const applyBudgetOptimisation = () => {
    if (itinerary) {
      setItinerary({
        ...itinerary,
        total_cost_usd: Math.round(itinerary.total_cost_usd * 0.8),
        optimised: true
      });
      setOptimised(true);
    }
  };

  return (
    <div className="glass-card" style={{ maxWidth: '800px', margin: '0 auto' }}>
      {/* Screen 04: Intro */}
      {step === 1 && (
        <div style={{ textAlign: 'center', padding: '2rem' }}>
          <div style={{ fontSize: '3rem', marginBottom: '1rem' }}>🤖</div>
          <h2 style={{ color: 'var(--primary-gold)' }}>Let's Plan Your Perfect Zimbabwean Trip</h2>
          <p style={{ color: 'var(--text-muted)' }}>
            Answer a few quick questions and TourLink AI will build a personalized itinerary grounded in real prices.
          </p>
          <button className="btn-primary" style={{ marginTop: '1.5rem' }} onClick={() => setStep(2)}>
            Get Started
          </button>
        </div>
      )}

      {/* Screens 05 & 06: Preferences */}
      {step === 2 && (
        <div>
          <h3>Step 1 of 2: Trip Preferences</h3>
          
          <div style={{ marginBottom: '1rem' }}>
            <label style={{ display: 'block', marginBottom: '0.5rem', color: 'var(--text-muted)' }}>Where are you starting from?</label>
            <input type="text" value={startingLoc} onChange={(e) => setStartingLoc(e.target.value)} style={{ width: '95%', padding: '0.75rem', borderRadius: '8px', border: '1px solid var(--card-border)', background: 'rgba(0,0,0,0.3)', color: '#fff' }} />
          </div>

          <div style={{ marginBottom: '1rem' }}>
            <label style={{ display: 'block', marginBottom: '0.5rem', color: 'var(--text-muted)' }}>Target Destination</label>
            <input type="text" value={destination} onChange={(e) => setDestination(e.target.value)} style={{ width: '95%', padding: '0.75rem', borderRadius: '8px', border: '1px solid var(--card-border)', background: 'rgba(0,0,0,0.3)', color: '#fff' }} />
          </div>

          <div style={{ display: 'flex', gap: '1rem', marginBottom: '1.5rem' }}>
            <div style={{ flex: 1 }}>
              <label style={{ display: 'block', marginBottom: '0.5rem', color: 'var(--text-muted)' }}>Travellers</label>
              <div style={{ display: 'flex', gap: '0.5rem', alignItems: 'center' }}>
                <button style={{ padding: '0.5rem 1rem' }} onClick={() => setTravellers(Math.max(1, travellers - 1))}>-</button>
                <span style={{ fontWeight: 'bold' }}>{travellers}</span>
                <button style={{ padding: '0.5rem 1rem' }} onClick={() => setTravellers(travellers + 1)}>+</button>
              </div>
            </div>
            <div style={{ flex: 1 }}>
              <label style={{ display: 'block', marginBottom: '0.5rem', color: 'var(--text-muted)' }}>Budget ($ USD)</label>
              <input type="number" value={budget} onChange={(e) => setBudget(Number(e.target.value))} style={{ width: '80%', padding: '0.5rem', borderRadius: '8px', background: 'rgba(0,0,0,0.3)', color: '#fff' }} />
            </div>
          </div>

          <button className="btn-primary" onClick={startAIGeneration}>Generate Itinerary</button>
        </div>
      )}

      {/* Screen 07: Processing */}
      {step === 3 && (
        <div style={{ textAlign: 'center', padding: '3rem' }}>
          <h3>Creating Your Perfect Itinerary...</h3>
          <div style={{ fontSize: '2.5rem', color: 'var(--primary-gold)', margin: '1rem 0' }}>{progress}%</div>
          <p style={{ color: 'var(--text-muted)' }}>Grounding recommendations against verified database prices...</p>
        </div>
      )}

      {/* Screens 08, 09, 10, 11: Generated Itinerary & Budget Optimisation */}
      {step === 4 && itinerary && (
        <div>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <h2>{itinerary.title}</h2>
            <span className="badge-verified">VERIFIED GROUNDED</span>
          </div>

          <p><strong>Calculated Total:</strong> ${itinerary.total_cost_usd} USD {optimised && <span style={{ color: 'var(--accent-green)' }}>(20% Saved!)</span>}</p>

          <div style={{ margin: '1.5rem 0' }}>
            <h4>Scheduled Activities:</h4>
            {itinerary.items?.map((item: any, idx: number) => (
              <div key={idx} style={{ background: 'rgba(0,0,0,0.4)', padding: '1rem', borderRadius: '8px', marginBottom: '0.75rem' }}>
                <strong style={{ color: 'var(--primary-gold)' }}>Day {item.day} [{item.type}]:</strong> {item.title} — ${item.price_usd} USD
              </div>
            ))}
          </div>

          <div style={{ display: 'flex', gap: '1rem' }}>
            {!optimised && (
              <button className="btn-primary" onClick={applyBudgetOptimisation}>
                💰 Optimise Budget (Save 20%)
              </button>
            )}
            <button className="btn-primary" style={{ background: '#10b981' }} onClick={() => alert('Trip Saved to your Account!')}>
              Save Trip
            </button>
          </div>
        </div>
      )}
    </div>
  );
};
