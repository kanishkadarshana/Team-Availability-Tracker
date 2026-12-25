
# 👥 Team Availability Tracker

A responsive web-based dashboard that helps teams manage and monitor employee availability in real time.

Team members can update their availability using toggle switches. The changes are saved in an SQLite database and reflected on the dashboard after server confirmation.

## ✨ Features

- Displays 6 team members with their names and roles.
- Green cards indicate available members.
- Grey cards indicate unavailable members.
- Interactive availability toggle switches.
- Saves availability changes permanently in SQLite.
- Displays the total number of available members.
- Automatically updates the availability count.
- Restores the previous toggle state if an update fails.
- Responsive design for desktop and mobile devices.

## 🛠️ Technologies Used

- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript
- REST API (GET and PATCH)

## 📁 Project Structure

```text
Team-Availability-Tracker/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── script.js
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/kanishkadarshana/Team-Availability-Tracker.git
```

### 2. Navigate to the project folder

```bash
cd Team-Availability-Tracker
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open in your browser

```text
http://127.0.0.1:5000
```

## 🔗 API Endpoints

### GET /members

Fetches all team members and their availability status.

### PATCH /members/<id>

Updates the availability of a particular team member.

Example JSON request:

```json
{
  "available": true
}
```

## 🗄️ Database

SQLite is used to store team member information.

**Members Table:**

| Column | Description |
|---|---|
| id | Unique member ID |
| name | Team member name |
| role | Member's job role |
| available | Availability status (True/False) |


## 🧪 Testing

- Verified that all team members load successfully.
- Tested availability ON/OFF functionality.
- Verified that changes remain saved after refreshing.
- Tested GET and PATCH API endpoints.
- Checked responsive layout on mobile screens.
- Verified error handling for failed update requests.

## 👩‍💻 Developed By

**Kanishka Darshana**

Team Availability Tracker – Internship Assignment.
