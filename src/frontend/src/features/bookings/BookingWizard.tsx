import React, { useState } from 'react';

export const BookingWizard: React.FC = () => {
  const [step, setStep] = useState(1);
  const [date, setDate] = useState('2026-09-15');
  const [guests, setGuests] = useState(2);
  const [bookingRef, setBookingRef] = useState('');

  const submitBooking = async () => {
    try {
      const res = await fetch('/api/v1/bookings', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: 'u-9842-uuid',
          business_id: 'b-safari-uuid',
          booking_date: date,
          guests_count: guests,
          total_price_usd: 280.00
        })
      });
      const data = await res.json();
      setBookingRef(data.bookingReference || 'TL-2026-0515-0012');
      setStep(3); // Screen 16: Confirmation
    } catch (e) {
      console.error(e);
    }
  };

  return (
    <div className="glass-card" style={{ maxWidth: '600px', margin: '0 auto' }}>
      {/* Screen 13 & 14: Select & Details */}
      {step === 1 && (
        <div>
          <h2>Zambezi Helicopter Flight of Angels</h2>
          <p style={{ color: 'var(--text-muted)' }}>Victoria Falls, Zimbabwe — 15-Minute Scenic Flight over Batoka Gorge</p>

          <div style={{ margin: '1.5rem 0' }}>
            <label style={{ display: 'block', marginBottom: '0.5rem', color: 'var(--text-muted)' }}>Booking Date</label>
            <input type="date" value={date} onChange={(e) => setDate(e.target.value)} style={{ padding: '0.75rem', borderRadius: '8px', border: '1px solid var(--card-border)', background: 'rgba(0,0,0,0.3)', color: '#fff', width: '90%' }} />
          </div>

          <div style={{ marginBottom: '1.5rem' }}>
            <label style={{ display: 'block', marginBottom: '0.5rem', color: 'var(--text-muted)' }}>Guests</label>
            <input type="number" value={guests} onChange={(e) => setGuests(Number(e.target.value))} style={{ padding: '0.75rem', borderRadius: '8px', border: '1px solid var(--card-border)', background: 'rgba(0,0,0,0.3)', color: '#fff', width: '90%' }} />
          </div>

          <button className="btn-primary" onClick={() => setStep(2)}>Continue to Cost Summary</button>
        </div>
      )}

      {/* Screen 15: Booking Summary */}
      {step === 2 && (
        <div>
          <h3>Booking Summary</h3>
          <p><strong>Service:</strong> Zambezi Helicopter Flight of Angels</p>
          <p><strong>Date:</strong> {date}</p>
          <p><strong>Guests:</strong> {guests}</p>
          <p><strong>Price ($150 x {guests}):</strong> ${150 * guests} USD</p>
          <p><strong>Service Fee:</strong> $10 USD</p>
          <hr style={{ borderColor: 'var(--card-border)' }} />
          <h3>Total: ${150 * guests + 10} USD</h3>

          <button className="btn-primary" onClick={submitBooking}>Confirm & Submit Request</button>
        </div>
      )}

      {/* Screen 16: Confirmation */}
      {step === 3 && (
        <div style={{ textAlign: 'center', padding: '2rem' }}>
          <div style={{ fontSize: '3rem', color: 'var(--accent-green)' }}>✓</div>
          <h2 style={{ color: 'var(--accent-green)' }}>Booking Request Sent!</h2>
          <p>Your request has been dispatched to the service provider. You will receive an SMS/email response within 24 hours.</p>
          <p><strong>Booking Reference:</strong> <code>{bookingRef}</code></p>
          <button className="btn-primary" onClick={() => setStep(1)}>New Booking</button>
        </div>
      )}
    </div>
  );
};
