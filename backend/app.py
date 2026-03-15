"""
AI Smart Campus Assistant - Backend API
Andhra University
Using Flask with REST APIs
"""

from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime
import json

app = Flask(__name__)
CORS(app)

# ============== DUMMY DATA ==============

# Campus Locations
locations = [
    {"id": 1, "building_name": "CSE Block", "latitude": 17.7285, "longitude": 83.3210, "description": "Computer Science Department", "icon": "💻", "color": "#FF6B6B"},
    {"id": 2, "building_name": "Central Library", "latitude": 17.7290, "longitude": 83.3221, "description": "Main university library", "icon": "📚", "color": "#4ECDC4"},
    {"id": 3, "building_name": "Admin Building", "latitude": 17.7270, "longitude": 83.3200, "description": "Administration office", "icon": "🏛️", "color": "#FFE66D"},
    {"id": 4, "building_name": "Main Auditorium", "latitude": 17.7280, "longitude": 83.3235, "description": "Event auditorium", "icon": "🎭", "color": "#95E1D3"},
    {"id": 5, "building_name": "Sports Complex", "latitude": 17.7275, "longitude": 83.3245, "description": "Indoor & outdoor sports facilities", "icon": "🏆", "color": "#DDA0DD"},
    {"id": 6, "building_name": "Cafeteria", "latitude": 17.7282, "longitude": 83.3218, "description": "Food court & dining hall", "icon": "🍽️", "color": "#F0E68C"},
    {"id": 7, "building_name": "Physics Block", "latitude": 17.7278, "longitude": 83.3215, "description": "Physics Department", "icon": "⚛️", "color": "#87CEEB"},
    {"id": 8, "building_name": "Chemistry Block", "latitude": 17.7273, "longitude": 83.3225, "description": "Chemistry Department", "icon": "🧪", "color": "#98FB98"},
]

# Events
events = [
    {"id": 1, "event_name": "Tech Expo 2026", "event_date": "2026-04-10", "location": "Main Auditorium", "description": "Technology project exhibition featuring student innovations", "category": "tech", "color": "#FF6B6B", "icon": "🚀"},
    {"id": 2, "event_name": "Cultural Fest", "event_date": "2026-04-11", "location": "Open Grounds", "description": "Music, dance, and cultural programs", "category": "cultural", "color": "#4ECDC4", "icon": "🎭"},
    {"id": 3, "event_name": "AI Workshop", "event_date": "2026-04-12", "location": "CSE Block", "description": "Introduction to Artificial Intelligence and Machine Learning", "category": "tech", "color": "#FFE66D", "icon": "🤖"},
    {"id": 4, "event_name": "Sports Meet", "event_date": "2026-04-15", "location": "Sports Complex", "description": "Annual inter-department sports competition", "category": "sports", "color": "#95E1D3", "icon": "🏆"},
    {"id": 5, "event_name": "Literary Fest", "event_date": "2026-04-18", "location": "Library Lawn", "description": "Poetry, debates, and creative writing competitions", "category": "cultural", "color": "#DDA0DD", "icon": "📖"},
    {"id": 6, "event_name": "Hackathon 2026", "event_date": "2026-04-20", "location": "CSE Block", "description": "24-hour coding challenge with exciting prizes", "category": "tech", "color": "#87CEEB", "icon": "💻"},
]

# Lost Items
lost_items = [
    {"id": 1, "item_name": "Wallet", "description": "Black leather wallet with ID cards", "location": "Library", "contact": "9876543210", "status": "lost", "date": "2026-03-10", "icon": "👛"},
    {"id": 2, "item_name": "Water Bottle", "description": "Blue steel bottle with AU logo", "location": "CSE Block", "contact": "9123456789", "status": "found", "date": "2026-03-12", "icon": "🧴"},
    {"id": 3, "item_name": "Calculator", "description": "Scientific calculator Casio FX-991", "location": "Main Auditorium", "contact": "9988776655", "status": "lost", "date": "2026-03-11", "icon": "🔢"},
    {"id": 4, "item_name": "Umbrella", "description": "Red folding umbrella", "location": "Cafeteria", "contact": "9876512340", "status": "found", "date": "2026-03-13", "icon": "☂️"},
    {"id": 5, "item_name": "Notebook", "description": "Green spiral notebook with lecture notes", "location": "Admin Building", "contact": "9123498765", "status": "lost", "date": "2026-03-09", "icon": "📓"},
]

# Chatbot Knowledge Base
knowledge_base = {
    "library": {
        "keywords": ["library", "books", "reading", "study"],
        "response": "📚 **Central Library Information**\n\nThe Central Library is located near the Arts College building.\n\n⏰ **Timings:** 9AM - 8PM (Mon-Sat)\n📍 **Coordinates:** 17.7290, 83.3221\n\n**Facilities:**\n• Digital library section\n• Reference section\n• Periodicals & Journals\n• Reading halls\n\nYou can view it on the campus map!"
    },
    "cse": {
        "keywords": ["cse", "computer", "cs", "programming", "coding", "it"],
        "response": "💻 **CSE Block Information**\n\nThe CSE Block houses the Computer Science & Engineering Department.\n\n📍 **Coordinates:** 17.7285, 83.3210\n\n**Facilities:**\n• Modern computer labs\n• Project halls\n• Faculty offices\n• Seminar rooms\n\nHead of Department: Prof. Dr. Sharma"
    },
    "events": {
        "keywords": ["events", "fest", "program", "function", "activities"],
        "response": "🎉 **Upcoming Events at AU**\n\n🚀 **Tech Expo 2026** - April 10\n   @ Main Auditorium\n\n🎭 **Cultural Fest** - April 11\n   @ Open Grounds\n\n🤖 **AI Workshop** - April 12\n   @ CSE Block\n\n🏆 **Sports Meet** - April 15\n   @ Sports Complex\n\nRegister now on the Events page!"
    },
    "admin": {
        "keywords": ["admin", "administration", "office", "principal", "registrar"],
        "response": "🏛️ **Admin Building Information**\n\nThe Administration Building handles all university administrative matters.\n\n📍 **Coordinates:** 17.7270, 83.3200\n⏰ **Office Hours:** 9AM - 5PM (Mon-Fri)\n\n**Services:**\n• Student admissions\n• Fee payment\n• Certificate requests\n• Complaints & queries"
    },
    "auditorium": {
        "keywords": ["auditorium", "hall", "stage", "seminar"],
        "response": "🎭 **Main Auditorium Information**\n\nThe Main Auditorium is the primary venue for university events.\n\n📍 **Coordinates:** 17.7280, 83.3235\n👥 **Capacity:** 1000+ seats\n\n**Features:**\n• AC facility\n• Modern sound system\n• Projector & screen\n• Green rooms"
    },
    "cafeteria": {
        "keywords": ["cafeteria", "food", "canteen", "eat", "lunch", "breakfast"],
        "response": "🍽️ **Cafeteria Information**\n\nThe Campus Cafeteria offers a variety of food options.\n\n📍 **Coordinates:** 17.7282, 83.3218\n⏰ **Timings:** 8AM - 9PM\n\n**Available:**\n• South Indian cuisine\n• North Indian dishes\n• Fast food counter\n• Beverages & snacks"
    },
    "sports": {
        "keywords": ["sports", "gym", "playground", "cricket", "football", "basketball"],
        "response": "🏆 **Sports Complex Information**\n\nThe Sports Complex offers various athletic facilities.\n\n📍 **Coordinates:** 17.7275, 83.3245\n\n**Facilities:**\n• Cricket ground\n• Football field\n• Basketball court\n• Indoor badminton\n• Gymnasium"
    },
    "lost": {
        "keywords": ["lost", "found", "missing", "item", "wallet", "phone"],
        "response": "🔍 **Lost & Found Service**\n\nLost something on campus? We can help!\n\n**Steps:**\n1. Visit the Lost & Found page\n2. Browse reported items\n3. Report your lost item\n4. Contact the finder\n\nItems are also collected at the Admin Building security desk."
    },
    "help": {
        "keywords": ["help", "assist", "support", "guide"],
        "response": "👋 **I can help you with:**\n\n🗺️ **Locations** - Find buildings on campus\n📅 **Events** - Upcoming university events\n🔍 **Lost & Found** - Report or find items\n📚 **Facilities** - Library, cafeteria, sports\n🏛️ **Administration** - Office info & timings\n\nJust ask me anything about AU campus!"
    },
    "hello": {
        "keywords": ["hello", "hi", "hey", "good morning", "good afternoon"],
        "response": "Hello there! 😊 Welcome to Andhra University Smart Campus Assistant!\n\nI'm here to help you navigate the campus, find locations, check events, and more.\n\nWhat would you like to know today?"
    },
    "thanks": {
        "keywords": ["thanks", "thank you", "thx", "appreciate"],
        "response": "You're welcome! 🌟\n\nI'm always here to help you navigate the AU campus. Feel free to ask if you need anything else!\n\nHave a great day! 🎓"
    },
    "bye": {
        "keywords": ["bye", "goodbye", "see you", "later"],
        "response": "Goodbye! 👋\n\nThank you for using AU Smart Campus Assistant.\n\nHave a wonderful day at Andhra University! 🎓\n\nCome back anytime you need help!"
    }
}


# ============== API ROUTES ==============

@app.route('/')
def home():
    """API Welcome Page"""
    return jsonify({
        "message": "🎓 Welcome to AU Smart Campus API",
        "version": "1.0.0",
        "endpoints": {
            "chat": "POST /api/chat",
            "locations": "GET /api/locations",
            "events": "GET /api/events",
            "lost_items": "GET, POST /api/lost-items"
        }
    })


@app.route('/api/chat', methods=['POST'])
def chat():
    """Chatbot API - Process user questions and return AI responses"""
    data = request.get_json()
    user_message = data.get('message', '').lower().strip()
    
    if not user_message:
        return jsonify({
            "response": "I didn't receive any message. Please try again!",
            "status": "error"
        })
    
    # Search knowledge base
    for topic, info in knowledge_base.items():
        for keyword in info['keywords']:
            if keyword in user_message:
                return jsonify({
                    "response": info['response'],
                    "topic": topic,
                    "status": "success"
                })
    
    # Check for location queries
    if 'where' in user_message or 'location' in user_message or 'find' in user_message:
        return jsonify({
            "response": "🗺️ I can help you find locations! Try asking about:\n\n• Library\n• CSE Block\n• Admin Building\n• Auditorium\n• Cafeteria\n• Sports Complex\n\nOr check the Campus Map for all locations!",
            "status": "success"
        })
    
    # Check for time/schedule queries
    if 'time' in user_message or 'timing' in user_message or 'open' in user_message or 'close' in user_message:
        return jsonify({
            "response": "⏰ **Campus Timings:**\n\n📚 Library: 9AM - 8PM\n🍽️ Cafeteria: 8AM - 9PM\n🏛️ Admin Office: 9AM - 5PM\n🏆 Sports Complex: 6AM - 9PM\n\nWhich specific place would you like to know about?",
            "status": "success"
        })
    
    # Default response
    return jsonify({
        "response": "🤔 I'm still learning! Here's what I can help with:\n\n• Campus locations (library, CSE, admin)\n• Upcoming events\n• Lost & Found information\n• Facility timings\n\nTry asking something like:\n\"Where is the library?\"\n\"Show me upcoming events\"",
        "status": "success"
    })


@app.route('/api/locations', methods=['GET'])
def get_locations():
    """Get all campus locations"""
    return jsonify({
        "locations": locations,
        "count": len(locations),
        "status": "success"
    })


@app.route('/api/locations/<int:location_id>', methods=['GET'])
def get_location(location_id):
    """Get a specific location by ID"""
    location = next((loc for loc in locations if loc['id'] == location_id), None)
    
    if location:
        return jsonify({
            "location": location,
            "status": "success"
        })
    
    return jsonify({
        "message": "Location not found",
        "status": "error"
    }), 404


@app.route('/api/locations', methods=['POST'])
def add_location():
    """Add a new location (Admin)"""
    data = request.get_json()
    
    new_location = {
        "id": len(locations) + 1,
        "building_name": data.get('building_name'),
        "latitude": data.get('latitude'),
        "longitude": data.get('longitude'),
        "description": data.get('description'),
        "icon": data.get('icon', '📍'),
        "color": data.get('color', '#667eea')
    }
    
    locations.append(new_location)
    
    return jsonify({
        "message": "Location added successfully",
        "location": new_location,
        "status": "success"
    }), 201


@app.route('/api/events', methods=['GET'])
def get_events():
    """Get all events"""
    category = request.args.get('category')
    
    if category and category != 'all':
        filtered_events = [e for e in events if e['category'] == category]
        return jsonify({
            "events": filtered_events,
            "count": len(filtered_events),
            "category": category,
            "status": "success"
        })
    
    return jsonify({
        "events": events,
        "count": len(events),
        "status": "success"
    })


@app.route('/api/events/<int:event_id>', methods=['GET'])
def get_event(event_id):
    """Get a specific event by ID"""
    event = next((e for e in events if e['id'] == event_id), None)
    
    if event:
        return jsonify({
            "event": event,
            "status": "success"
        })
    
    return jsonify({
        "message": "Event not found",
        "status": "error"
    }), 404


@app.route('/api/events', methods=['POST'])
def add_event():
    """Add a new event (Admin)"""
    data = request.get_json()
    
    new_event = {
        "id": len(events) + 1,
        "event_name": data.get('event_name'),
        "event_date": data.get('event_date'),
        "location": data.get('location'),
        "description": data.get('description'),
        "category": data.get('category', 'general'),
        "color": data.get('color', '#667eea'),
        "icon": data.get('icon', '📅')
    }
    
    events.append(new_event)
    
    return jsonify({
        "message": "Event added successfully",
        "event": new_event,
        "status": "success"
    }), 201


@app.route('/api/lost-items', methods=['GET'])
def get_lost_items():
    """Get all lost items"""
    status_filter = request.args.get('status')
    
    if status_filter:
        filtered_items = [item for item in lost_items if item['status'] == status_filter]
        return jsonify({
            "items": filtered_items,
            "count": len(filtered_items),
            "filter": status_filter,
            "status": "success"
        })
    
    return jsonify({
        "items": lost_items,
        "count": len(lost_items),
        "status": "success"
    })


@app.route('/api/lost-items', methods=['POST'])
def add_lost_item():
    """Report a lost or found item"""
    data = request.get_json()
    
    new_item = {
        "id": len(lost_items) + 1,
        "item_name": data.get('item_name'),
        "description": data.get('description'),
        "location": data.get('location'),
        "contact": data.get('contact'),
        "status": data.get('status', 'lost'),
        "date": datetime.now().strftime("%Y-%m-%d"),
        "icon": data.get('icon', '📦')
    }
    
    lost_items.append(new_item)
    
    return jsonify({
        "message": "Item reported successfully",
        "item": new_item,
        "status": "success"
    }), 201


@app.route('/api/lost-items/<int:item_id>', methods=['PUT'])
def update_lost_item(item_id):
    """Update a lost item status"""
    data = request.get_json()
    item = next((i for i in lost_items if i['id'] == item_id), None)
    
    if item:
        item['status'] = data.get('status', item['status'])
        return jsonify({
            "message": "Item updated successfully",
            "item": item,
            "status": "success"
        })
    
    return jsonify({
        "message": "Item not found",
        "status": "error"
    }), 404


@app.route('/api/stats', methods=['GET'])
def get_stats():
    """Get campus statistics"""
    return jsonify({
        "stats": {
            "locations": len(locations),
            "events": len(events),
            "lost_items": len(lost_items),
            "lost": len([i for i in lost_items if i['status'] == 'lost']),
            "found": len([i for i in lost_items if i['status'] == 'found'])
        },
        "status": "success"
    })


# ============== ERROR HANDLERS ==============

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "message": "Resource not found",
        "status": "error"
    }), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({
        "message": "Internal server error",
        "status": "error"
    }), 500


# ============== RUN APP ==============

if __name__ == '__main__':
    print("🎓 AU Smart Campus API Server Starting...")
    print("📍 Running on http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
