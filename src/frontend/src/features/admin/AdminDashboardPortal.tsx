import React, { useState } from 'react';

export const AdminDashboardPortal: React.FC = () => {
  const [activeTab, setActiveTab] = useState<'analytics' | 'verification' | 'moderation'>('analytics');

  return (
    <div className="glass-card">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
        <div>
          <h2 style={{ margin: 0, color: 'var(--primary-gold)' }}>TourLink Platform Administration</h2>
          <p style={{ margin: 0, color: 'var(--text-muted)' }}>Ministry of Higher & Tertiary Education Innovation Competition Portal</p>
        </div>
        <span className="badge-verified" style={{ background: 'rgba(245, 158, 11, 0.2)', color: 'var(--primary-gold)', border: '1px solid var(--primary-gold)' }}>NATIONAL ADMIN</span>
      </div>

      {/* Tabs */}
      <div style={{ display: 'flex', gap: '1rem', borderBottom: '1px solid var(--card-border)', paddingBottom: '0.75rem', marginBottom: '1.5rem' }}>
        <button className="btn-primary" style={{ background: activeTab === 'analytics' ? 'var(--primary-gold)' : 'transparent', color: activeTab === 'analytics' ? '#000' : '#fff' }} onClick={() => setActiveTab('analytics')}>
          Analytics (Screen 22)
        </button>
        <button className="btn-primary" style={{ background: activeTab === 'verification' ? 'var(--primary-gold)' : 'transparent', color: activeTab === 'verification' ? '#000' : '#fff' }} onClick={() => setActiveTab('verification')}>
          SME Verifications (Screen 23)
        </button>
        <button className="btn-primary" style={{ background: activeTab === 'moderation' ? 'var(--primary-gold)' : 'transparent', color: activeTab === 'moderation' ? '#000' : '#fff' }} onClick={() => setActiveTab('moderation')}>
          Review Moderation (Screen 25)
        </button>
      </div>

      {/* Screen 22: Analytics */}
      {activeTab === 'analytics' && (
        <div>
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: '1rem', marginBottom: '1.5rem' }}>
            <div style={{ background: 'rgba(0,0,0,0.4)', padding: '1rem', borderRadius: '8px' }}>
              <span style={{ color: 'var(--text-muted)' }}>Active Users</span>
              <h3 style={{ fontSize: '1.6rem', margin: '0.25rem 0' }}>1,248</h3>
            </div>
            <div style={{ background: 'rgba(0,0,0,0.4)', padding: '1rem', borderRadius: '8px' }}>
              <span style={{ color: 'var(--text-muted)' }}>Tourism Businesses</span>
              <h3 style={{ fontSize: '1.6rem', margin: '0.25rem 0' }}>342</h3>
            </div>
            <div style={{ background: 'rgba(0,0,0,0.4)', padding: '1rem', borderRadius: '8px' }}>
              <span style={{ color: 'var(--text-muted)' }}>Total Bookings</span>
              <h3 style={{ fontSize: '1.6rem', margin: '0.25rem 0' }}>1,876</h3>
            </div>
            <div style={{ background: 'rgba(0,0,0,0.4)', padding: '1rem', borderRadius: '8px' }}>
              <span style={{ color: 'var(--text-muted)' }}>Gross Volume</span>
              <h3 style={{ fontSize: '1.6rem', margin: '0.25rem 0', color: 'var(--accent-green)' }}>$12,450 USD</h3>
            </div>
          </div>
        </div>
      )}

      {/* Screen 23: Verification Audit */}
      {activeTab === 'verification' && (
        <div>
          <h3>Pending Business Approvals</h3>
          <div style={{ background: 'rgba(0,0,0,0.4)', padding: '1rem', borderRadius: '8px', display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <div>
              <strong>Adventure Zimbabwe Safaris</strong>
              <p style={{ margin: '0.25rem 0', color: 'var(--text-muted)' }}>Category: Tour Operator | Document: Registration_Cert.pdf</p>
            </div>
            <div style={{ display: 'flex', gap: '0.5rem' }}>
              <button className="btn-primary" style={{ background: 'var(--accent-green)', color: '#fff' }} onClick={() => alert('Business Verified!')}>Approve & Issue Badge</button>
              <button className="btn-primary" style={{ background: '#ef4444', color: '#fff' }} onClick={() => alert('Verification Rejected')}>Reject</button>
            </div>
          </div>
        </div>
      )}

      {/* Screen 25: Content Moderation */}
      {activeTab === 'moderation' && (
        <div>
          <h3>Reported & Pending Reviews</h3>
          <div style={{ background: 'rgba(0,0,0,0.4)', padding: '1rem', borderRadius: '8px' }}>
            <p><strong>Review on Zambezi River Cruise:</strong> <em>"Amazing experience! Staff were friendly and sunset view was breathtaking."</em> (5 Stars)</p>
            <div style={{ display: 'flex', gap: '0.5rem', marginTop: '0.75rem' }}>
              <button className="btn-primary" style={{ background: 'var(--accent-green)', color: '#fff' }} onClick={() => alert('Review Published!')}>Approve</button>
              <button className="btn-primary" style={{ background: '#ef4444', color: '#fff' }} onClick={() => alert('Review Hidden')}>Hide</button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};
