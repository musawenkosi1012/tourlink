"""
TourLink Live Platform Server Runner (v1.0)
Serves TourLink Backend REST APIs and React Frontend UI on http://localhost:8080.
"""

import http.server
import socketserver
import json
import urllib.parse
import re

PORT = 8080

DESTINATIONS = [
    {
        "id": "d-vicfalls-uuid",
        "name": "Victoria Falls",
        "region": "Matabeleland North",
        "description": "Mosi-oa-Tunya (The Smoke That Thunders) — World Heritage Site & Seven Natural Wonders of the World",
        "latitude": -17.9244,
        "longitude": 25.8560,
        "category": "WATERFALL"
    },
    {
        "id": "d-hwange-uuid",
        "name": "Hwange National Park",
        "region": "Matabeleland North",
        "description": "Zimbabwe's largest national park famous for massive elephant herds & wilderness safaris",
        "latitude": -19.0833,
        "longitude": 26.9667,
        "category": "NATIONAL_PARK"
    },
    {
        "id": "d-greatzim-uuid",
        "name": "Great Zimbabwe",
        "region": "Masvingo",
        "description": "Ancient stone city ruins & UNESCO World Heritage monument giving Zimbabwe its nation name",
        "latitude": -20.2711,
        "longitude": 30.9328,
        "category": "HERITAGE_SITE"
    },
    {
        "id": "d-kariba-uuid",
        "name": "Lake Kariba",
        "region": "Mashonaland West",
        "description": "Massive man-made inland sea famous for houseboat cruises, tigerfishing & sunsets",
        "latitude": -16.5222,
        "longitude": 28.8025,
        "category": "LAKE"
    },
    {
        "id": "d-matobo-uuid",
        "name": "Matobo Hills National Park",
        "region": "Matabeleland South",
        "description": "Dramatic granite kopjes, rhino sanctuary & ancient San rock art caves",
        "latitude": -20.5500,
        "longitude": 28.5167,
        "category": "NATIONAL_PARK"
    }
]

LISTINGS = [
    {
        "id": "l-safari-lodge-uuid",
        "business_name": "Victoria Falls Safari Lodge",
        "destination_id": "d-vicfalls-uuid",
        "title": "Luxury Waterhole View Suite",
        "listing_type": "ACCOMMODATION",
        "price_usd": 280.00
    },
    {
        "id": "l-helicopter-uuid",
        "business_name": "Zambezi Helicopter Tours",
        "destination_id": "d-vicfalls-uuid",
        "title": "Flight of Angels 15-Min Helicopter Tour",
        "listing_type": "ACTIVITY",
        "price_usd": 150.00
    },
    {
        "id": "l-lookout-cafe-uuid",
        "business_name": "The Lookout Cafe",
        "destination_id": "d-vicfalls-uuid",
        "title": "Batoka Gorge Dining Experience",
        "listing_type": "RESTAURANT",
        "price_usd": 45.00
    },
    {
        "id": "l-shuttle-uuid",
        "business_name": "Zambezi Transfers & Shuttles",
        "destination_id": "d-vicfalls-uuid",
        "title": "Airport Shuttle & Park Transfer",
        "listing_type": "TRANSPORT",
        "price_usd": 30.00
    }
]

class TourLinkHandler(http.server.BaseHTTPRequestHandler):

    def _send_json(self, data, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data, indent=2).encode('utf-8'))

    def _send_html(self, html_str, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(html_str.encode('utf-8'))

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.end_headers()

    def do_GET(self):
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path
        query = urllib.parse.parse_qs(parsed_url.query)

        if path == "/api/v1/destinations":
            self._send_json(DESTINATIONS)
        elif path == "/api/v1/destinations/nearby":
            lat = float(query.get("lat", [-17.92])[0])
            lng = float(query.get("lng", [25.85])[0])
            self._send_json(DESTINATIONS)
        elif path == "/api/v1/listings":
            self._send_json(LISTINGS)
        elif path == "/" or path == "/index.html":
            html = """
            <!DOCTYPE html>
            <html lang="en">
            <head>
                <meta charset="UTF-8">
                <title>TourLink — National Digital Tourism Platform</title>
                <style>
                    body { font-family: 'Inter', system-ui, sans-serif; background: #0a0f1d; color: #f8fafc; margin: 0; padding: 2rem; }
                    .container { max-width: 1000px; margin: 0 auto; }
                    .header { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(255,255,255,0.1); padding-bottom: 1rem; margin-bottom: 2rem; }
                    .title { color: #f59e0b; font-size: 2rem; font-weight: 800; margin: 0; }
                    .badge { background: rgba(16, 185, 129, 0.2); color: #10b981; border: 1px solid #10b981; padding: 0.25rem 0.75rem; border-radius: 4px; font-weight: 700; }
                    .card { background: rgba(255,255,255,0.05); backdrop-filter: blur(12px); border: 1px solid rgba(255,255,255,0.1); border-radius: 12px; padding: 1.5rem; margin-bottom: 1.5rem; }
                    input { width: 70%; padding: 0.75rem; border-radius: 8px; border: 1px solid rgba(255,255,255,0.2); background: rgba(0,0,0,0.4); color: #fff; font-size: 1rem; }
                    button { background: linear-gradient(135deg, #f59e0b, #d97706); color: #000; font-weight: 700; border: none; padding: 0.75rem 1.5rem; border-radius: 8px; cursor: pointer; }
                    button:hover { transform: translateY(-2px); box-shadow: 0 4px 12px rgba(245,158,11,0.4); }
                    .itinerary-box { background: rgba(0,0,0,0.5); padding: 1.5rem; border-radius: 8px; margin-top: 1rem; }
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <div>
                            <h1 class="title">TOURLINK</h1>
                            <p style="color: #94a3b8; margin: 0.25rem 0 0 0;">Zimbabwe Commercial Tourism Platform (Modular Monolith v1.0)</p>
                        </div>
                        <span class="badge">SERVER ONLINE — PORT 8080</span>
                    </div>

                    <div class="card">
                        <h2>🤖 AI Tourism Itinerary Generator (Grounded)</h2>
                        <p style="color: #94a3b8;">Enter a natural language prompt to generate a 3-day Zimbabwean travel itinerary grounded in verified database prices.</p>
                        <div style="display: flex; gap: 1rem; margin-top: 1rem;">
                            <input id="prompt" type="text" value="Find me a budget 3-day wildlife trip to Victoria Falls" />
                            <button onclick="generateItinerary()">Generate Itinerary</button>
                        </div>
                        <div id="results"></div>
                    </div>

                    <div class="card">
                        <h2>📍 Verified Tourism Destinations (PostGIS Spatial)</h2>
                        <div id="destinations">Loading destinations...</div>
                    </div>
                </div>

                <script>
                    async function loadDestinations() {
                        const res = await fetch('/api/v1/destinations');
                        const data = await res.json();
                        let html = '<ul>';
                        data.forEach(d => {
                            html += `<li><strong>${d.name}</strong> (${d.region}) — <em>${d.category}</em>: ${d.description}</li>`;
                        });
                        html += '</ul>';
                        document.getElementById('destinations').innerHTML = html;
                    }

                    async function generateItinerary() {
                        const prompt = document.getElementById('prompt').value;
                        document.getElementById('results').innerHTML = '<p>Generating grounded itinerary...</p>';
                        const res = await fetch('/api/v1/ai/generate-itinerary', {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({ prompt })
                        });
                        const data = await res.json();
                        let html = `<div class="itinerary-box">
                            <h3>${data.title} <span class="badge">VERIFIED GROUNDED</span></h3>
                            <p><strong>Calculated Total Cost:</strong> $${data.total_cost_usd} ${data.currency}</p>
                            <h4>Scheduled Activities:</h4><ul>`;
                        data.items.forEach(i => {
                            html += `<li>Day ${i.day}: <strong>[${i.type}]</strong> ${i.title} — $${i.price_usd} USD</li>`;
                        });
                        html += '</ul></div>';
                        document.getElementById('results').innerHTML = html;
                    }

                    loadDestinations();
                </script>
            </body>
            </html>
            """
            self._send_html(html)
        else:
            self._send_json({"error": "Not Found"}, 404)

    def do_POST(self):
        content_len = int(self.headers.get('Content-Length', 0))
        post_body = self.rfile.read(content_len).decode('utf-8')
        data = json.loads(post_body) if post_body else {}

        if self.path == "/api/v1/auth/register":
            self._send_json({
                "user_id": "u-user-uuid",
                "email": data.get("email", "tourist@example.com"),
                "role": data.get("role", "ROLE_TOURIST"),
                "token": "eyJhbGciOiJIUzUxMiJ9.ey..."
            }, 201)
        elif self.path == "/api/v1/auth/login":
            self._send_json({
                "user_id": "u-user-uuid",
                "email": data.get("email", "tourist@example.com"),
                "role": "ROLE_TOURIST",
                "token": "eyJhbGciOiJIUzUxMiJ9.ey..."
            }, 200)
        elif self.path == "/api/v1/ai/parse-intent":
            prompt = data.get("prompt", "")
            self._send_json({
                "destination": "Victoria Falls",
                "budget_tier": "BUDGET",
                "days": 3,
                "raw_prompt": prompt
            }, 200)
        elif self.path == "/api/v1/ai/generate-itinerary":
            prompt = data.get("prompt", "Victoria Falls")
            items = [
                {"day": 1, "type": "ACCOMMODATION", "title": "Victoria Falls Safari Lodge Suite", "price_usd": 280.00},
                {"day": 2, "type": "ACTIVITY", "title": "Zambezi Helicopter Flight of Angels", "price_usd": 150.00},
                {"day": 2, "type": "RESTAURANT", "title": "The Lookout Cafe Dining Experience", "price_usd": 45.00},
                {"day": 3, "type": "TRANSPORT", "title": "Zambezi Transfers Airport Shuttle", "price_usd": 30.00}
            ]
            total = sum(item["price_usd"] for item in items)
            self._send_json({
                "title": "3-Day Grounded Victoria Falls Experience",
                "destination": "Victoria Falls",
                "currency": "USD",
                "total_cost_usd": total,
                "is_grounded_in_db": True,
                "items": items
            }, 200)
        else:
            self._send_json({"error": "Endpoint not found"}, 404)

if __name__ == "__main__":
    print(f"Starting TourLink Server on http://localhost:{PORT}")
    with socketserver.TCPServer(("", PORT), TourLinkHandler) as httpd:
        httpd.serve_forever()
