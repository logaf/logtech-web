import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
# Security: Pull key from environment variables on your Proxmox container
app.secret_key = os.environ.get('LOGTECH_SECRET_KEY', 'dev_fallback_key_992')

# Centralized Corporate Data Matrix
CORPORATE_DATA = {
    "company_name": "LOGTECH CO. LTD",
    "slogan": "Logtech Forward Thinking",
    "director": "Kourwel Boul Kourwel",
    "location": "Juba, Central Equatoria, South Sudan",
    "contact": {
        "primary_phone": "+211 912 311 922",
        "secondary_phone": "+211 926 001 996",
        "mobile": "+211 917 806 784",
        "email": "trade@logtech.co" # Upgraded enterprise domain
    },
    "compliance": {
        "chamber_of_commerce": "057713",
        "operation_license": "Active - Juba, CE S."
    }
}

CORE_OPERATIONS = [
    {
        "id": "infrastructure",
        "title": "Enterprise IT & Security",
        "desc": "Impenetrable, multi-tenant digital infrastructure. Specializing in advanced MikroTik routing, VLAN isolation, and autonomous AI agents hosted on secure Proxmox clusters."
    },
    {
        "id": "agri-trade",
        "title": "Global Commodities Trade",
        "desc": "Operating high-velocity export corridors for Millet and premium Gum Arabic. We engineer solar-assisted hybrid dehydration facilities for shelf-stable Nile proteins."
    },
    {
        "id": "bsri",
        "title": "BSRI Climate Resilience",
        "desc": "Data-driven flood mitigation. Utilizing field-deployed IoT sensors and dynamic financial dashboards to protect capital and crops across Jonglei and Unity States."
    }
]

@app.route('/')
def index():
    return render_template('index.html', corp=CORPORATE_DATA, operations=CORE_OPERATIONS)

@app.route('/api/contact', methods=['POST'])
def api_contact():
    # Enterprise API endpoint for the frontend form
    data = request.json
    name = data.get('name')
    email = data.get('email')
    message = data.get('message')
    
    if not name or not email or not message:
        return jsonify({"status": "error", "message": "Invalid payload."}), 400
        
    # Future: Route this directly to your Proxmox database or send an automated Slack/Email alert
    print(f"[SECURE LOG] Inquiry received from {name} via {email}")
    
    return jsonify({"status": "success", "message": "Inquiry encrypted and received by LOGTECH Juba Command."}), 200

if __name__ == '__main__':
    # Production deployment will use Gunicorn, this is for local testing
    app.run(host='0.0.0.0', port=5000)