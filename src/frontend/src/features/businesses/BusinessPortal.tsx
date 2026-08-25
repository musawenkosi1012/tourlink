import React, { useState } from 'react';

export const BusinessPortal: React.FC = () => {
  const [activeTab, setActiveTab] = useState<'dashboard' | 'requests' | 'listings'>('dashboard');

  return (
    <div className="glass-card">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
        <div>
          <h2 style={{ margin: 0, color: 'var(--primary-gold)' }}>Safari Dreams Lodge — Business Portal</h2>
          <p style={{ margin: 0, color: 'var(--text-muted)' }}>Victoria Falls, Zimbabwe</p>
        </div>
        <span className="badge-verified">VERIFIED TOURISM SME</span>
      </div>

      {/* Tabs */}
      <div style={{ display: 'flex', gap: '1rem', borderBottom: '1px solid var(--card-border)', paddingBottom: '0.75rem', marginBottom: '1.5rem' }}>
        <button className="btn-primary" style={{ background: activeTab === 'dashboard' ? 'var(--primary-gold)' : 'transparent', color: activeTab === 'dashboard' ? '#000' : '#fff' }} onClick={() => setActiveTab('dashboard')}>
          Dashboard Overview (Screen 19)
        </button>
        <button className="btn-primary" style={{ background: activeTab === 'requests' ? 'var(--primary-gold)' : 'transparent', color: activeTab === 'requests' ? '#000' : '#fff' }} onClick={() => setActiveTab('requests')}>
          Booking Requests (Screen 20)
        </button>
      </div>

      {/* Screen 19: Dashboard Overview */}
      {activeTab === 'dashboard' && (
        <div>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3, 1fr)', gap: '1rem', marginBottom: '1.5rem' }}>
            <div style={{ background: 'rgba(0,0,0,0.4)', padding: '1rem', borderRadius: '8px' }}>
              <span style={{ color: 'var(--text-muted)' }}>Total Bookings</span>
              <h3 style={{ fontSize: '1.8rem', margin: '0.25rem 0' }}>12</h3>
            </div>
            <div style={{ background: 'rgba(0,0,0,0.4)', padding: '1rem', borderRadius: '8px' }}>
              <span style={{ color: 'var(--text-muted)' }}>Monthly Revenue</span>
              <h3 style={{ fontSize: '1.8rem', margin: '0.25rem 0', color: 'var(--accent-green)' }}>$2,450 USD</h3>
            </div>
            <div style={{ background: 'rgba(0,0,0,0.4)', padding: '1rem', borderRadius: '8px' }}>
              <span style={{ color: 'var(--text-muted)' }}>Tourist Rating</span>
              <h3 style={{ fontSize: '1.8rem', margin: '0.25rem 0', color: 'var(--primary-gold)' }}>4.8 ★</h3>
            </div>
          </div>
        </div>
      )}

      {/* Screen 20: Booking Management */}
      {activeTab === 'requests' && (
        <div>
          <h3>Pending Booking Inquiries</h3>
          <div style={{ background: 'rgba(0,0,0,0.4)', padding: '1rem', borderRadius: '8px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <div>
              <strong>Zambezi River Sunset Cruise</strong>
              <p style={{ margin: '0.25rem 0', color: 'var(--text-muted)' }}>Date: 15 May 2026 | Guests: 2 Adults | Total: $190 USD</p>
            </div>
            <div style={{ display: 'flex', gap: '0.5rem' }}>
              <button className="btn-primary" style={{ background: 'var(--accent-green)', color: '#fff' }} onClick={() => alert('Booking Approved!')}>Accept</button>
              <button className="btn-primary" style={{ background: '#ef4444', color: '#fff' }} onClick={() => alert('Booking Declined')}>Reject</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
