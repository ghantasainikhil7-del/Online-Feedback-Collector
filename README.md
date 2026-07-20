# Online Feedback Collector with Admin Dashboard

A full-stack web application built with **Python (Flask)**, **SQLite**, and **HTML/CSS/JavaScript** to collect user feedback, store responses in a database, and summarize analytics in an Admin Dashboard.

---

## 🚀 Key Features

1. **User Feedback Form**:
   - Collects Name, Email, Star Rating (1 to 5), and Comments.
   - Client-side validation and responsive UI.
   - Interactive Star Selector with live visual feedback.
   - Seamless **AJAX submission** via JavaScript Fetch API without page reload.

2. **SQLite Database Storage**:
   - Automatic table initialization on startup (`Feedback` table).
   - Stores `id`, `name`, `email`, `rating`, `comments`, and `date_submitted`.

3. **Admin Dashboard**:
   - **Authentication**: Protected access with login (`admin` / `adminpassword`).
   - **Metrics Cards**: Displays Total Feedback Count, Average Rating, 5-Star Counts, and Low Ratings.
   - **Interactive Charts**: Powered by **Chart.js** (Rating Distribution Bar Chart & Satisfaction Share Doughnut Chart).
   - **Searchable Table**: Real-time client-side filter by user name, email, or comment.
   - **Export Data (CSV)**: One-click download of all feedback records as a `.csv` spreadsheet.

4. **REST API Endpoint**:
   - Access `/api/feedback` to retrieve all feedback data in JSON format.

---

## 📁 Project Directory Structure

```
OnlineFeedbackCollector/
├── app.py                # Flask backend routes, DB handlers, and admin auth logic
├── requirements.txt      # Required Python packages (Flask)
├── database.db           # SQLite database file (created automatically)
├── static/
│   ├── css/
│   │   └── style.css     # Custom modern styling & CSS design tokens
│   └── js/
│       └── script.js     # Star rating logic, form validation, AJAX POST & table search
├── templates/
│   ├── layout.html       # Base HTML template with Bootstrap 5 and navigation
│   ├── index.html        # Home page featuring the feedback submission form
│   ├── admin.html        # Protected Admin Dashboard with charts, table, and CSV export
│   └── login.html        # Admin login page
└── README.md             # Project documentation and setup guide
```

---

## 🛠️ Setup and Installation Instructions

### Prerequisites
- Python 3.8+ installed on your system.

### Steps to Run Locally

1. **Clone or Navigate to Project Directory**:
   ```bash
   cd "c:/Users/Nikhil/Downloads/Online feedback"
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Flask Application**:
   ```bash
   python app.py
   ```

4. **Open in Browser**:
   - **Feedback Form (Home)**: [http://127.0.0.1:5000/](http://127.0.0.1:5000/)
   - **Admin Dashboard**: [http://127.0.0.1:5000/admin-dashboard](http://127.0.0.1:5000/admin-dashboard)
   - **REST API Endpoint**: [http://127.0.0.1:5000/api/feedback](http://127.0.0.1:5000/api/feedback)

---

## 🔑 Admin Credentials
- **Username**: `admin`
- **Password**: `adminpassword`
