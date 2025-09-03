from flask import Flask, render_template, request, redirect, session, url_for, flash, g
import mysql.connector
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY')

# MySQL config
conn = mysql.connector.connect(
    host=os.getenv('MYSQL_HOST'),
    user=os.getenv('MYSQL_USER'),
    password=os.getenv('MYSQL_PASSWORD'),
    database=os.getenv('MYSQL_DB')
)
cursor = conn.cursor(dictionary=True)

# List of Indian cities (shortened for demo, can be expanded)
INDIAN_CITIES = [
    'Delhi', 'Mumbai', 'Bangalore', 'Chennai', 'Kolkata', 'Hyderabad', 'Pune', 'Ahmedabad', 'Jaipur', 'Lucknow',
    'Kanpur', 'Nagpur', 'Indore', 'Thane', 'Bhopal', 'Visakhapatnam', 'Patna', 'Vadodara', 'Ghaziabad', 'Ludhiana',
    'Agra', 'Nashik', 'Faridabad', 'Meerut', 'Rajkot', 'Kalyan-Dombivali', 'Vasai-Virar', 'Varanasi', 'Srinagar',
    'Aurangabad', 'Dhanbad', 'Amritsar', 'Navi Mumbai', 'Allahabad', 'Ranchi', 'Howrah', 'Coimbatore', 'Jabalpur',
    'Gwalior', 'Vijayawada', 'Jodhpur', 'Madurai', 'Raipur', 'Kota', 'Guwahati', 'Chandigarh', 'Solapur', 'Hubli-Dharwad',
    'Bareilly', 'Moradabad', 'Mysore', 'Gurgaon', 'Aligarh', 'Jalandhar', 'Tiruchirappalli', 'Bhubaneswar', 'Salem',
    'Warangal', 'Guntur', 'Bhiwandi', 'Saharanpur', 'Gorakhpur', 'Bikaner', 'Amravati', 'Noida', 'Jamshedpur', 'Bhilai',
    'Cuttack', 'Firozabad', 'Kochi', 'Nellore', 'Bhavnagar', 'Dehradun', 'Durgapur', 'Asansol', 'Rourkela', 'Nanded',
    'Kolhapur', 'Ajmer', 'Akola', 'Gulbarga', 'Jamnagar', 'Ujjain', 'Loni', 'Siliguri', 'Jhansi', 'Ulhasnagar', 'Nellore',
    'Jammu', 'Sangli-Miraj-Kupwad', 'Belgaum', 'Mangalore', 'Ambattur', 'Tirunelveli', 'Malegaon', 'Gaya', 'Jalgaon',
    'Udaipur', 'Maheshtala', 'Davanagere', 'Kozhikode', 'Kurnool', 'Rajpur Sonarpur', 'Bokaro', 'South Dumdum'
]

SEAT_PRICE = 200  # You can change this price per seat

@app.before_request
def before_request():
    g.cities = INDIAN_CITIES

@app.context_processor
def inject_cities():
    return dict(cities=INDIAN_CITIES)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        city = request.form['city']
        cursor.execute('SELECT * FROM users WHERE username=%s', (username,))
        if cursor.fetchone():
            flash('Username already exists!')
            return render_template('register.html')
        cursor.execute('INSERT INTO users (username, password, city) VALUES (%s, %s, %s)', (username, password, city))
        conn.commit()
        flash('Registration successful! Please login.')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        cursor.execute('SELECT * FROM users WHERE username=%s AND password=%s', (username, password))
        user = cursor.fetchone()
        if user:
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['city'] = user['city']
            return redirect(url_for('home'))
        else:
            flash('Invalid credentials!')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home') )

@app.route('/select_city', methods=['GET', 'POST'])
def select_city():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    if request.method == 'POST':
        city = request.form['city']
        cursor.execute('SELECT * FROM movies WHERE city=%s', (city,))
        movies = cursor.fetchall()
        return render_template('show_movies.html', movies=movies, city=city)
    return render_template('select_city.html')

@app.route('/show_movies')
def show_movies():
    city = request.args.get('city') or session.get('city')
    if not city:
        return redirect(url_for('select_city'))
    cursor.execute('SELECT * FROM movies WHERE city=%s', (city,))
    movies = cursor.fetchall()
    return render_template('show_movies.html', movies=movies, city=city)

@app.route('/show_seats/<int:movie_id>')
def show_seats(movie_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    cursor.execute('SELECT * FROM seats WHERE movie_id=%s', (movie_id,))
    seats = cursor.fetchall()
    cursor.execute('SELECT name FROM movies WHERE id=%s', (movie_id,))
    movie = cursor.fetchone()
    return render_template('show_seats.html', seats=seats, movie=movie, movie_id=movie_id)

@app.route('/book_seat/<int:movie_id>/<int:seat_id>', methods=['POST'])
def book_seat(movie_id, seat_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    cursor.execute('UPDATE seats SET is_booked=TRUE, booked_by=%s WHERE id=%s AND is_booked=FALSE', (session['user_id'], seat_id))
    conn.commit()
    flash('Seat booked successfully!')
    return redirect(url_for('show_seats', movie_id=movie_id))

@app.route('/cancel_seat/<int:movie_id>/<int:seat_id>', methods=['POST'])
def cancel_seat(movie_id, seat_id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    cursor.execute('UPDATE seats SET is_booked=FALSE, booked_by=NULL WHERE id=%s AND booked_by=%s', (seat_id, session['user_id']))
    conn.commit()
    flash('Booking cancelled!')
    return redirect(url_for('show_seats', movie_id=movie_id))

@app.route('/profile')
def profile():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    cursor.execute('''SELECT seats.id, seats.seat_number, seats.movie_id, movies.name as movie_name FROM seats 
                      JOIN movies ON seats.movie_id = movies.id 
                      WHERE seats.booked_by=%s AND seats.is_booked=TRUE''', (session['user_id'],))
    booked_seats = cursor.fetchall()
    return render_template('profile.html', booked_seats=booked_seats)

@app.route('/set_city', methods=['POST'])
def set_city():
    city = request.form.get('city')
    session['city'] = city
    return redirect(url_for('home'))

@app.route('/payment/<int:movie_id>', methods=['POST', 'GET'])
def payment(movie_id):
    if 'user_id' not in session:
        flash('Please login or register to book tickets.')
        return redirect(url_for('login'))
    if request.method == 'POST':
        selected_seats = request.form.getlist('selected_seats')
    else:
        selected_seats = request.form.getlist('selected_seats')
    if not selected_seats:
        flash('Please select at least one seat.')
        return redirect(url_for('show_seats', movie_id=movie_id))
    cursor.execute('SELECT * FROM movies WHERE id=%s', (movie_id,))
    movie = cursor.fetchone()
    total_price = SEAT_PRICE * len(selected_seats)
    return render_template('payment.html', movie=movie, selected_seats=selected_seats, total_price=total_price)

@app.route('/ticket/<int:movie_id>', methods=['POST'])
def ticket(movie_id):
    if 'user_id' not in session:
        flash('Please login or register to book tickets.')
        return redirect(url_for('login'))
    name = request.form['name']
    mobile = request.form['mobile']
    email = request.form['email']
    payment_method = request.form['payment_method']
    selected_seats = request.form['selected_seats'].split(',')
    total_price = SEAT_PRICE * len(selected_seats)
    booking_date = datetime.now().strftime('%d-%b-%Y %I:%M %p')
    # Book seats in DB
    for seat_id in selected_seats:
        cursor.execute('UPDATE seats SET is_booked=TRUE, booked_by=%s WHERE id=%s AND is_booked=FALSE', (session['user_id'], seat_id))
    conn.commit()
    cursor.execute('SELECT * FROM movies WHERE id=%s', (movie_id,))
    movie = cursor.fetchone()
    cursor.execute('SELECT seat_number FROM seats WHERE id IN (%s)' % ','.join(selected_seats))
    seat_numbers = [row['seat_number'] for row in cursor.fetchall()]
    # Show ticket with all details
    return render_template('ticket.html', name=name, mobile=mobile, email=email, payment_method=payment_method, movie=movie, seat_numbers=seat_numbers, total_price=total_price, booking_date=booking_date)

if __name__ == '__main__':
    app.run(debug=True)
