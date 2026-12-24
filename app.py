
from flask import Flask, jsonify, request

app = Flask(__name__)

rooms = [
    {"roomid": 101, "type": "single", "price": 1500, "available": True},
    {"roomid": 102, "type": "double", "price": 2500, "available": True},
    {"roomid": 103, "type": "deluxe", "price": 3500, "available": False},
    {"roomid": 104, "type": "single", "price": 1500, "available": True}
]

bookings = []

# Home API
@app.route('/')
def home():
    return jsonify({"message": "Welcome to Hotel Management API"})

# Get all rooms
@app.route('/rooms', methods=['GET'])
def get_rooms():
    return jsonify(rooms)

# Get room by ID
@app.route('/rooms/<int:roomid>', methods=['GET'])
def get_room(roomid):
    for room in rooms:
        if room["roomid"] == roomid:
            return jsonify(room)
    return jsonify({"message": "Room not found"}), 404

# Available rooms
@app.route('/available', methods=['GET'])
def available_rooms():
    result = [room for room in rooms if room["available"]]
    return jsonify(result)

# Book a room
@app.route('/book', methods=['POST'])
def book_room():
    data = request.get_json()

    if not data:
        return jsonify({"message": "JSON data required"}), 400

    roomid = data.get("roomid")
    customer = data.get("customer")

    if roomid is None or not customer:
        return jsonify({"message": "Room ID and customer required"}), 400

    for room in rooms:
        if room["roomid"] == roomid:
            if room["available"]:
                room["available"] = False

                booking = {
                    "bookingid": len(bookings) + 1,
                    "roomid": roomid,
                    "customer": customer
                }

                bookings.append(booking)

                return jsonify({
                    "message": "Room booked successfully",
                    "booking": booking
                }), 201

            return jsonify({"message": "Room is not available"}), 400

    return jsonify({"message": "Room not found"}), 404

# Get all bookings
@app.route('/bookings', methods=['GET'])
def get_bookings():
    return jsonify(bookings)

# Total room count
@app.route('/roomcount', methods=['GET'])
def room_count():
    return jsonify({"total_rooms": len(rooms)})

# Most expensive room
@app.route('/expensive', methods=['GET'])
def expensive_room():
    if not rooms:
        return jsonify({"message": "No rooms available"}), 404

    expensive = max(rooms, key=lambda room: room["price"])
    return jsonify(expensive)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
