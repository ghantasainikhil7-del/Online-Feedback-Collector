import csv
import io
import sqlite3
from datetime import datetime
from functools import wraps
from flask import (
    Flask, render_template, request, redirect, url_for,
    flash, jsonify, session, Response
)

app = Flask(__name__)
app.secret_key = 'super_secret_key_feedback_collector_2026'

DB_FILE = 'database.db'

# Simple admin credentials (can be configured)
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'adminpassword'


def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            rating INTEGER NOT NULL CHECK(rating >= 1 AND rating <= 5),
            comments TEXT,
            date_submitted TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()


# Initialize database table on application start
init_db()


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('admin_logged_in'):
            flash('Please log in to access the Admin Dashboard.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    is_json = request.is_json or request.headers.get('X-Requested-With') == 'XMLHttpRequest'

    if request.is_json:
        data = request.get_json()
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        rating = data.get('rating')
        comments = data.get('comments', '').strip()
    else:
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        rating = request.form.get('rating')
        comments = request.form.get('comments', '').strip()

    # Validation
    errors = []
    if not name:
        errors.append('Name is required.')
    if not email or '@' not in email:
        errors.append('A valid email address is required.')
    
    try:
        rating = int(rating)
        if rating < 1 or rating > 5:
            errors.append('Rating must be between 1 and 5.')
    except (ValueError, TypeError):
        errors.append('Please select a valid rating between 1 and 5.')

    if errors:
        if is_json:
            return jsonify({'status': 'error', 'errors': errors}), 400
        for err in errors:
            flash(err, 'danger')
        return redirect(url_for('home'))

    # Store in database
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO Feedback (name, email, rating, comments, date_submitted) VALUES (?, ?, ?, ?, ?)',
        (name, email, rating, comments, datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
    )
    conn.commit()
    conn.close()

    if is_json:
        return jsonify({
            'status': 'success',
            'message': 'Thank you! Your feedback has been submitted successfully.'
        })

    flash('Thank you! Your feedback has been submitted successfully.', 'success')
    return redirect(url_for('home'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if session.get('admin_logged_in'):
        return redirect(url_for('admin_dashboard'))

    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['admin_logged_in'] = True
            session['admin_username'] = username
            flash('Successfully logged in as Admin.', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid username or password.', 'danger')

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))


@app.route('/admin-dashboard')
@app.route('/admin')
@login_required
def admin_dashboard():
    conn = get_db_connection()
    cursor = conn.cursor()

    # Get all feedback items
    feedback_list = cursor.execute(
        'SELECT * FROM Feedback ORDER BY date_submitted DESC'
    ).fetchall()

    # Summary metrics
    total_count = len(feedback_list)

    avg_rating_row = cursor.execute(
        'SELECT AVG(rating) as avg_rating FROM Feedback'
    ).fetchone()
    avg_rating = round(avg_rating_row['avg_rating'], 2) if avg_rating_row['avg_rating'] else 0.0

    # Rating Breakdown (Counts for ratings 1 through 5)
    rating_counts = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    counts_query = cursor.execute(
        'SELECT rating, COUNT(*) as count FROM Feedback GROUP BY rating'
    ).fetchall()
    for row in counts_query:
        if row['rating'] in rating_counts:
            rating_counts[row['rating']] = row['count']

    conn.close()

    return render_template(
        'admin.html',
        feedback_list=feedback_list,
        total_count=total_count,
        avg_rating=avg_rating,
        rating_counts=rating_counts
    )


@app.route('/admin/export-csv')
@login_required
def export_csv():
    conn = get_db_connection()
    cursor = conn.cursor()
    feedback_list = cursor.execute('SELECT * FROM Feedback ORDER BY date_submitted DESC').fetchall()
    conn.close()

    output = io.StringIO()
    writer = csv.writer(output)

    # Write Header
    writer.writerow(['ID', 'Name', 'Email', 'Rating', 'Comments', 'Date Submitted'])

    # Write Data Rows
    for item in feedback_list:
        writer.writerow([
            item['id'],
            item['name'],
            item['email'],
            item['rating'],
            item['comments'],
            item['date_submitted']
        ])

    csv_data = output.getvalue()
    output.close()

    return Response(
        csv_data,
        mimetype="text/csv",
        headers={"Content-disposition": "attachment; filename=feedback_data.csv"}
    )


# REST API Endpoint (Bonus Feature)
@app.route('/api/feedback', methods=['GET'])
def api_feedback():
    conn = get_db_connection()
    cursor = conn.cursor()
    feedback_list = cursor.execute('SELECT * FROM Feedback ORDER BY date_submitted DESC').fetchall()
    conn.close()

    data = [
        {
            'id': item['id'],
            'name': item['name'],
            'email': item['email'],
            'rating': item['rating'],
            'comments': item['comments'],
            'date_submitted': item['date_submitted']
        }
        for item in feedback_list
    ]

    return jsonify({
        'status': 'success',
        'total': len(data),
        'data': data
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)
