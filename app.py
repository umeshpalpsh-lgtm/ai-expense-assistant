from datetime import datetime
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

BRAND = "Tulsi Art Hub"
WHATSAPP_NUMBER = "919999999999"

PRODUCTS = [
    {
        "id": "radiant-24",
        "name": "The Radiant 24\"",
        "size": "24 inch",
        "price": 3999,
        "tagline": "Bedroom ambience & premium gifting",
        "best_for": "Bedrooms, anniversary gifts, rented-friendly accent walls",
        "image": "https://images.unsplash.com/photo-1519681393784-d120267933ba?auto=format&fit=crop&w=900&q=80",
    },
    {
        "id": "statement-36",
        "name": "The Statement 36\"",
        "size": "36 inch",
        "price": 8999,
        "tagline": "Designer living-room statement light",
        "best_for": "Living rooms, lounges, kids rooms, interior projects",
        "image": "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=900&q=80",
    },
    {
        "id": "grand-48",
        "name": "The Grand 48\"",
        "size": "48 inch",
        "price": 15999,
        "tagline": "Large-format feature wall installation",
        "best_for": "Cafes, studios, hotels, spas, show flats",
        "image": "https://images.unsplash.com/photo-1518005020951-eccb494ad742?auto=format&fit=crop&w=900&q=80",
    },
]

FEATURES = [
    "Realistic lunar texture",
    "Warm dimmable LED",
    "Remote control",
    "Easy wall mounting",
    "Hidden wire management",
    "Made in India",
    "Premium gift box",
    "1-year warranty",
]

LEADS = []


def _clean(value):
    return str(value or "").strip()


@app.route("/")
def home():
    return render_template(
        "index.html",
        brand=BRAND,
        products=PRODUCTS,
        features=FEATURES,
        whatsapp_number=WHATSAPP_NUMBER,
        year=datetime.now().year,
    )


@app.get("/api/products")
def api_products():
    return jsonify({"brand": BRAND, "products": PRODUCTS})


@app.post("/api/inquiry")
def api_inquiry():
    payload = request.get_json(silent=True) or {}
    name = _clean(payload.get("name"))
    phone = _clean(payload.get("phone"))
    interest = _clean(payload.get("interest")) or "General inquiry"
    message = _clean(payload.get("message"))

    if not name or not phone:
        return jsonify({"ok": False, "error": "Name aur phone number required hai."}), 400

    lead = {
        "id": len(LEADS) + 1,
        "name": name,
        "phone": phone,
        "interest": interest,
        "message": message,
        "created_at": datetime.utcnow().isoformat(timespec="seconds") + "Z",
    }
    LEADS.append(lead)

    whatsapp_text = (
        f"Hi {BRAND}, my name is {name}. I am interested in {interest}. "
        f"Phone: {phone}. {message}"
    )

    return jsonify(
        {
            "ok": True,
            "message": "Inquiry received. Hamari team jaldi WhatsApp par contact karegi.",
            "lead": lead,
            "whatsapp_url": f"https://wa.me/{WHATSAPP_NUMBER}?text={whatsapp_text.replace(' ', '%20')}",
        }
    )


@app.get("/api/leads")
def api_leads():
    return jsonify({"count": len(LEADS), "leads": LEADS})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
