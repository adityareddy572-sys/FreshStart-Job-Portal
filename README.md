# FreshStart – Job Portal for Freshers

## About the Project
FreshStart is a web-based job portal developed to help freshers find their first job. It allows users to explore job opportunities, search and filter jobs, apply for jobs, and track their application status.

## Features
- User Registration and Login
- Job Search and Location-Based Filtering
- View Available Job Details
- Apply for Job Opportunities
- Save Jobs and View Saved Jobs
- User Dashboard
- Edit User Profile
- Upload and Remove Resume
- Track Job Application Status
- Cancel Job Applications

## Technologies Used
- Frontend: HTML, CSS, JavaScript
- Backend: Python, Django
- Database: SQLite (confirm this matches your project configuration)

## Project Structure
- accounts – User authentication and account management
- config – Django project configuration
- jobs – Job-related functionality
- static – CSS and JavaScript files
- templates – HTML templates
- manage.py – Django management script

## How to Run the Project

1. Clone the repository:
   `git clone https://github.com/adityareddy572-sys/FreshStart-Job-Portal.git`

2. Open the project folder:
   `cd FreshStart-Job-Portal`

3. Install Django and Python dependencies:
   `pip install django python-dotenv`

4. Create a `.env` file in the project root and add your own Django secret key:
   `SECRET_KEY=your_secret_key`

5. Apply database migrations:
   `python manage.py migrate`

6. Start the development server:
   `python manage.py runserver`

7. Open `http://127.0.0.1:8000/` in your browser.

## Project Purpose
This project was developed as a major academic project to demonstrate full-stack web development skills using Python and Django.