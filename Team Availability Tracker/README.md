
# Team Availability Tracker

A responsive web application that helps teams manage employee availability using Flask, SQLite, HTML, CSS and JavaScript.

## Features

- Displays team members with their names and roles.
- Green cards indicate available members.
- Grey cards indicate unavailable members.
- Toggle switches to update availability.
- Saves availability changes in SQLite.
- Displays the total number of available members.
- Updates the dashboard only after server confirmation.
- Restores the previous state if an update fails.
- Responsive design for desktop and mobile devices.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Project Structure

Team Availability Tracker/
- app.py
- requirements.txt
- README.md
- templates/
  - index.html
- static/
  - style.css
  - script.js

## Installation

1. Clone the repository.

2. Install the dependencies:

   pip install -r requirements.txt

3. Run the application:

   python app.py

4. Open your browser:

   http://127.0.0.1:5000

## API Endpoints

GET /members

Fetches all team members.

PATCH /members/<id>

Updates the availability of a team member.

Example request:

{
  "available": true
}

## Database

SQLite stores the team member details:

- id
- name
- role
- available

## Screenshots

### Desktop View

Add your desktop screenshot here.

### Mobile View

Add your mobile screenshot here.

## Author

Kanishka Darshana
