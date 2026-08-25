import React, { useState } from 'react';
import { ExploreDestinations } from './features/destinations/ExploreDestinations';
import { AITripPlannerWizard } from './features/ai_planner/AITripPlannerWizard';
import { BookingWizard } from './features/bookings/BookingWizard';
import { BusinessPortal } from './features/businesses/BusinessPortal';
import { AdminDashboardPortal } from './features/admin/AdminDashboardPortal';

export const App: React.FC = () => {
  const [view, setView] = useState<'landing' | 'explore' | 'ai_planner' | 'booking' | 'business' | 'admin'>('landing');

  return (
    <div className="container">
      {/* Header & Navigation Bar */}
      <header style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem', flexWrap: 'wrap', gap: '1rem' }}>
        <div>
          <h1 style={{ margin: 0, color: 'var(--primary-gold)', cursor: 'pointer' }} onClick={() => setView('landing')}>TOURLINK</h1>
          <p style={{ margin: 0, color: 'var(--text-muted)' }}>Connecting Visitors to Zimbabwe</p>
        </div>
        
        <nav style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
          <button className="btn-primary" style={{ background: view === 'explore' ? 'var(--primary-gold)' : 'transparent', color: view === 'explore' ? '#000' : '#fff' }} onClick={() => setView('explore')}>Explore</button>
          <button className="btn-primary" style={{ background: view === 'ai_planner' ? 'var(--primary-gold)' : 'transparent', color: view === 'ai_planner' ? '#000' : '#fff' }} onClick={() => setView('ai_planner')}>🤖 AI Trip Planner</button>
          <button className="btn-primary" style={{ background: view === 'booking' ? 'var(--primary-gold)' : 'transparent', color: view === 'booking' ? '#000' : '#fff' }} onClick={() => setView('booking')}>Book Experience</button>
          <button className="btn-primary" style={{ background: view === 'business' ? 'var(--primary-gold)' : 'transparent', color: view === 'business' ? '#000' : '#fff' }} onClick={() => setView('business')}>Business Portal</button>
          <button className="btn-primary" style={{ background: view === 'admin' ? 'var(--primary-gold)' : 'transparent', color: view === 'admin' ? '#000' : '#fff' }} onClick={() => setView('admin')}>Admin Dashboard</button>
        </nav>
      </header>

      {/* Screen 01: Landing Page & Hero */}
      {view === 'landing' && (
        <main>
          <div className="glass-card" style={{ padding: '3rem 2rem', textAlign: 'center', background: 'linear-gradient(180deg, rgba(245, 158, 11, 0.15) 0%, rgba(10, 15, 29, 0.9) 100%)' }}>
            <h1 style={{ fontSize: '2.5rem', color: '#fff', margin: '0 0 1rem 0' }}>
              Discover Zimbabwe Like Never Before
            </h1>
            <p style={{ fontSize: '1.2rem', color: 'var(--text-muted)', maxWidth: '700px', margin: '0 auto 2rem auto' }}>
              AI trip planning, local experiences, verified lodges, guides, transport, and seamless bookings — all in one platform.
            </p>

            <div style={{ display: 'flex', gap: '1rem', justifyContent: 'center', flexWrap: 'wrap' }}>
              <button className="btn-primary" style={{ fontSize: '1.1rem', padding: '1rem 2rem' }} onClick={() => setView('ai_planner')}>
                🤖 Plan My Trip with AI
              </button>
              <button className="btn-primary" style={{ background: 'transparent', border: '1px solid var(--primary-gold)', color: '#fff', fontSize: '1.1rem', padding: '1rem 2rem' }} onClick={() => setView('explore')}>
                Explore Destinations
              </button>
            </div>
          </div>

          <ExploreDestinations />
        </main>
      )}

      {/* Screen 02 & 03: Explore */}
      {view === 'explore' && <ExploreDestinations />}

      {/* Screens 04..11: AI Trip Planner */}
      {view === 'ai_planner' && <AITripPlannerWizard />}

      {/* Screens 13..16: Booking Flow */}
      {view === 'booking' && <BookingWizard />}

      {/* Screens 19..21: Business Portal */}
      {view === 'business' && <BusinessPortal />}

      {/* Screens 22..25: Admin Dashboard */}
      {view === 'admin' && <AdminDashboardPortal />}
    </div>
  );
};

export default App;
