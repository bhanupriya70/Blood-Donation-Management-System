# Blood Donation Management System

## Project Overview

The Blood Donation Management System is a web-based application developed using Python, Flask, and MySQL. It helps users register as blood donors, search for available donors, request blood during emergencies, and allows administrators to manage donor records efficiently.

---

## Features

- User Registration
- Secure Login with Password Hashing
- User Dashboard
- Blood Donor Registration
- Search Donors by Blood Group and City
- Blood Request Form
- Admin Dashboard
- Edit Donor Details
- Delete Donor Records
- MySQL Database Integration
- Flash Messages for User Feedback

---

## Technologies Used

- Python
- Flask
- MySQL
- HTML5
- CSS3
- JavaScript
- Jinja2
- Werkzeug

---

## Project Structure

```
BloodDonationManagement/
│
├── app.py
├── requirements.txt
├── README.md
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── images/
│
├── templates/
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── donor.html
│   ├── search.html
│   ├── request.html
│   ├── admin.html
│   └── edit_donor.html
│
└── venv/
```

---

## Installation

1. Clone or download the project.

2. Create and activate a virtual environment.

3. Install the required packages:

```
pip install -r requirements.txt
```

4. Create a MySQL database named:

```
blood_donation
```

5. Import the required tables.

6. Run the application:

```
python app.py
```

7. Open your browser and visit:

```
http://127.0.0.1:5000/
```

---


## Future Enhancements

- Email notifications
- Blood donation history
- Appointment scheduling
- Location-based donor search
- Mobile responsive design
- Admin authentication and role management

---

##  Developed By

**Bhanu Priya M I**

B.Tech – Computer Science and Engineering (Internet of Things)

Presidency University, Bengaluru