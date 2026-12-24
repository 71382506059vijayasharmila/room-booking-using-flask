
The Room Booking REST API is developed using Python Flask. This project helps hotels manage room details, check room availability, and handle customer bookings through REST API endpoints.
- Python
- Flask
- REST API
- JSON
- Postman
- Git & GitHub
- View all rooms
- View room details by Room ID
- Check available rooms
- Book a room
- View all customer bookings
- Get total room count
- Find the most expensive room
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/rooms` | Get all rooms |
| GET | `/rooms/<roomid>` | Get room by ID |
| GET | `/available` | Get available rooms |
| POST | `/book` | Book a room |
| GET | `/bookings` | Get all bookings |
| GET | `/roomcount` | Get total room count |
| GET | `/expensive` | Get the most expensive room |
```bash
git clone https://github.com/71382506059vijayasharmila/room-booking-using-flask.git
```
```bash
cd room-booking-using-flask
```
```bash
pip install flask
```
```bash
python app.py
```
```text
http://127.0.0.1:5000/
`

**Method:** POST

**URL:** `/book`

**JSON Body:**
```json
{
    "roomid": 101,
    "customer": "Arun"
}
```
```json
{
    "roomid": 101,
    "type": "single",
    "price": 1500,
    "available": true
}
```
All API endpoints can be tested using:
- Postman
- Web Browser (GET requests)
**Project Name:** Room Booking Using Flask

**Domain:** Python Web Development
This project provides a simple REST API for managing hotel rooms and customer bookings. It demonstrates the basic concepts of Flask, HTTP methods, JSON data handling, and REST API development.
