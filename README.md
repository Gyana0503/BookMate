# Online Movie Booking System

## Features
- User registration and login
- Select city
- Show available movies
- Show seat availability
- Book a ticket (mark seat as booked)
- Cancel booking (free up a seat)
- User profile with booking history
- Data stored in MySQL
- Environment variables via `.env`

## Setup Instructions
1. Install Python and MySQL.
2. Clone this repo and navigate to the project folder.
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Set up the database:
   - Create a database and tables using `db_schema.sql`.
   - Add sample data if needed.
5. Configure `.env` with your MySQL credentials and secret key.
6. Run the app:
   ```
   python app.py
   ```
7. Open `http://localhost:5000` in your browser.

## Extra Features
- User profile page to view and cancel bookings.
- Clean navigation and flash messages for feedback.

## Sample Data
You can add movies and seats manually in MySQL for testing.
