"""
Tournament Scoring System - Python Version (Flask)
Converting from HTML/JavaScript to Python while maintaining the same design and functionality.
"""

from flask import Flask, render_template, request, jsonify, send_file
import json
import os
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'tournament_secret_key_2024'

# Data storage file
DATA_FILE = 'tournament_data.json'

# Events data (same as original)
EVENTS_DATA = [
    {
        "id": "quiz",
        "name": "General Quiz",
        "icon": "📚",
        "type": "both",
        "basePoints": 10,
        "bonusMultiplier": 1.5,
        "description": "General knowledge questions across various topics",
        "timePerQuestion": 30,
        "questions": [
            {"q": "What is the capital of France?", "options": ["London", "Paris", "Berlin", "Madrid"], "correct": 1},
            {"q": "How many colors are in a rainbow?", "options": ["5", "6", "7", "8"], "correct": 2},
            {"q": "Which is the largest planet in our solar system?", "options": ["Mars", "Saturn", "Jupiter", "Earth"], "correct": 2},
            {"q": "Who wrote Hamlet?", "options": ["Shakespeare", "Mozart", "Dickens", "Hemingway"], "correct": 0},
            {"q": "What is the chemical symbol for gold?", "options": ["Ag", "Au", "Fe", "Cu"], "correct": 1}
        ]
    },
    {
        "id": "reaction",
        "name": "Reaction Test",
        "icon": "⚡",
        "type": "individual",
        "basePoints": 15,
        "bonusMultiplier": 2.0,
        "description": "Test your reaction speed",
        "rounds": 3,
        "minTime": 2000,
        "maxTime": 5000
    },
    {
        "id": "tech_quiz",
        "name": "Tech Quiz",
        "icon": "💻",
        "type": "both",
        "basePoints": 20,
        "bonusMultiplier": 1.5,
        "description": "Technical questions about programming",
        "timePerQuestion": 25,
        "questions": [
            {"q": "What is the most used web programming language?", "options": ["Python", "JavaScript", "Java", "C++"], "correct": 1},
            {"q": "What does HTML stand for?", "options": ["Hyper Text Markup", "High Tech Modern Language", "Home Tool Markup", "Hyper Transfer Markup"], "correct": 0},
            {"q": "Which is a database management system?", "options": ["HTML", "CSS", "SQL", "JSON"], "correct": 2},
            {"q": "What does API stand for?", "options": ["Application Program Interface", "Advanced Program Integration", "Automatic Protocol Interface", "Applied Programming Internet"], "correct": 0},
            {"q": "Which is a web styling language?", "options": ["Python", "Java", "HTML", "CSS"], "correct": 3}
        ]
    },
    {
        "id": "logic_puzzle",
        "name": "Logic Puzzle",
        "icon": "🧩",
        "type": "individual",
        "basePoints": 25,
        "bonusMultiplier": 2.0,
        "description": "Problem solving and logic questions",
        "timePerQuestion": 40,
        "questions": [
            {"q": "What comes next: 2, 4, 8, 16, ...", "options": ["24", "32", "28", "30"], "correct": 1},
            {"q": "If a dog runs faster than a cat, and the cat runs faster than a mouse, who is fastest?", "options": ["Dog", "Mouse", "Cat", "None"], "correct": 0},
            {"q": "What comes once in a minute, twice in a moment?", "options": ["Letter M", "Letter L", "Letter E", "Letter R"], "correct": 0},
            {"q": "A family has 5 sons, each son has 1 sister. How many children?", "options": ["5", "6", "10", "11"], "correct": 1},
            {"q": "What is the next number: 1, 1, 2, 3, 5, 8, ...", "options": ["10", "11", "12", "13"], "correct": 3}
        ]
    },
    {
        "id": "team_challenge",
        "name": "Team Challenge",
        "icon": "👥",
        "type": "team",
        "basePoints": 30,
        "bonusMultiplier": 1.5,
        "description": "Team-based challenge questions",
        "timePerQuestion": 35,
        "questions": [
            {"q": "What is the longest river in the world?", "options": ["Amazon", "Nile", "Yangtze", "Mississippi"], "correct": 1},
            {"q": "How many continents are there?", "options": ["5", "6", "7", "8"], "correct": 2},
            {"q": "What is the capital of Japan?", "options": ["Seoul", "Beijing", "Tokyo", "Bangkok"], "correct": 2},
            {"q": "What is the smallest country in the world?", "options": ["Vatican City", "Monaco", "San Marino", "Liechtenstein"], "correct": 0},
            {"q": "Which is the oldest civilization?", "options": ["Greek", "Egyptian", "Sumerian", "Chinese"], "correct": 2}
        ]
    },
    {
        "id": "critical_decision",
        "name": "Critical Decision",
        "icon": "🎯",
        "type": "both",
        "basePoints": 50,
        "bonusMultiplier": 3.0,
        "description": "High-risk high-reward decision",
        "timePerQuestion": 20,
        "questions": [
            {"q": "Choose the correct answer: 15 × 15 =", "options": ["215", "225", "235", "245"], "correct": 1},
            {"q": "What is the square root of 144?", "options": ["10", "11", "12", "13"], "correct": 2},
            {"q": "What is 25% of 200?", "options": ["10%", "12.5%", "15%", "20%"], "correct": 1},
            {"q": "If you save $10 daily, how much in a week?", "options": ["$60", "$70", "$80", "$90"], "correct": 1},
            {"q": "What is 20% of 150?", "options": ["25", "30", "35", "40"], "correct": 1}
        ]
    }
]


def load_data():
    """Load data from JSON file"""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        except:
            pass
    return {"teams": [], "participants": [], "lastSaved": None}


def save_data(data):
    """Save data to JSON file"""
    data["lastSaved"] = datetime.now().isoformat()
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)


@app.route('/')
def index():
    """Main page"""
    data = load_data()
    return render_template('index.html',
                         events=EVENTS_DATA,
                         teams=data.get('teams', []),
                         participants=data.get('participants', []))


# API Routes
@app.route('/api/data')
def get_data():
    """Get all tournament data"""
    return jsonify(load_data())


@app.route('/api/save', methods=['POST'])
def save_app_data():
    """Save tournament data"""
    data = request.json
    save_data(data)
    return jsonify({"success": True, "message": "Data saved successfully"})


@app.route('/api/reset', methods=['POST'])
def reset_all_data():
    """Reset all tournament data"""
    save_data({"teams": [], "participants": [], "lastSaved": None})
    return jsonify({"success": True, "message": "Data reset successfully"})


@app.route('/api/register/team', methods=['POST'])
def register_team():
    """Register a new team"""
    data = load_data()
    team_data = request.json

    if len(data['teams']) >= 4:
        return jsonify({"success": False, "message": "Maximum 4 teams allowed"}), 400

    if not team_data.get('name'):
        return jsonify({"success": False, "message": "Team name required"}), 400

    members = team_data.get('members', [])
    if len(members) != 5:
        return jsonify({"success": False, "message": "Exactly 5 members required"}), 400

    new_team = {
        "id": f"team_{len(data['teams']) + 1}",
        "name": team_data['name'],
        "members": members,
        "totalScore": 0,
        "createdAt": datetime.now().isoformat()
    }

    data['teams'].append(new_team)
    save_data(data)

    return jsonify({"success": True, "message": "Team registered successfully", "team": new_team})


@app.route('/api/register/individual', methods=['POST'])
def register_individual():
    """Register a new individual participant"""
    data = load_data()
    participant_data = request.json

    if len(data['participants']) >= 20:
        return jsonify({"success": False, "message": "Maximum 20 participants"}), 400

    if not participant_data.get('name'):
        return jsonify({"success": False, "message": "Name required"}), 400

    new_participant = {
        "id": f"ind_{len(data['participants']) + 1}",
        "name": participant_data['name'],
        "type": "individual",
        "totalScore": 0,
        "createdAt": datetime.now().isoformat()
    }

    data['participants'].append(new_participant)
    save_data(data)

    return jsonify({"success": True, "message": "Registered successfully", "participant": new_participant})


@app.route('/api/apply_score', methods=['POST'])
def apply_score():
    """Apply score to a participant or team"""
    data = load_data()
    score_data = request.json

    player_id = score_data.get('playerId')
    player_type = score_data.get('playerType')
    final_score = score_data.get('score', 0)

    if player_type == 'team':
        for team in data['teams']:
            if team['id'] == player_id:
                team['totalScore'] = team.get('totalScore', 0) + final_score
                break
    else:
        for participant in data['participants']:
            if participant['id'] == player_id:
                participant['totalScore'] = participant.get('totalScore', 0) + final_score
                break

    save_data(data)
    return jsonify({"success": True, "message": f"+{final_score} points added!"})


@app.route('/api/export')
def export_data():
    """Export data as JSON file"""
    data = load_data()
    export_json = {
        "meta": {
            "version": "2.0",
            "exportDate": datetime.now().isoformat(),
            "tournamentName": "Tournament Data"
        },
        "participants": data
    }

    # Save to temporary file
    temp_file = 'tournament_export.json'
    with open(temp_file, 'w') as f:
        json.dump(export_json, f, indent=2)

    return send_file(temp_file,
                    mimetype='application/json',
                    as_attachment=True,
                    download_name=f'tournament_data_{datetime.now().strftime("%Y-%m-%d")}.json')


@app.route('/api/import', methods=['POST'])
def import_data():
    """Import data from JSON file"""
    if 'file' not in request.files:
        return jsonify({"success": False, "message": "No file provided"}), 400

    file = request.files['file']
    try:
        data = json.load(file)

        if not data.get('participants'):
            return jsonify({"success": False, "message": "Invalid file format"}), 400

        participants = data['participants']
        save_data(participants)

        return jsonify({"success": True, "message": "Data imported successfully"})
    except Exception as e:
        return jsonify({"success": False, "message": f"Error importing file: {str(e)}"}), 400


@app.route('/api/events')
def get_events():
    """Get all events"""
    return jsonify(EVENTS_DATA)


@app.route('/api/event/<event_id>')
def get_event(event_id):
    """Get specific event"""
    for event in EVENTS_DATA:
        if event['id'] == event_id:
            return jsonify(event)
    return jsonify({"error": "Event not found"}), 404


if __name__ == '__main__':
    # Create templates directory if not exists
    if not os.path.exists('templates'):
        os.makedirs('templates')
    if not os.path.exists('static'):
        os.makedirs('static')

    print("=" * 50)
    print("Tournament Scoring System - Python Version")
    print("=" * 50)
    print("Starting server at http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5000)







