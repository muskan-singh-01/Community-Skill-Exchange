# Community Skill Exchange Platform

A web-based platform where community members can share their skills, learn from others, request learning sessions, and exchange knowledge.

The platform connects people who want to teach with people who want to learn, encouraging collaborative learning and community growth.

## Features

### 1. User Authentication
- User Registration and Login
- Email and Phone Validation
- Password Hashing using bcrypt
- Role-Based Access Control
- Secure Password Storage

### 2. Skill Management
- Offer a Skill
- Explore Available Skills
- Find Skill Offers
- Create Learning Requests
- Manage Skill Requests
- Accept or Reject Learning Requests

### 3. Booking Management
- Book Learning Sessions
- View My Bookings
- Cancel Bookings
- Mark Sessions as Completed
- Booking Status Tracking
- Booking Validation

### 4. Review and Rating
- Submit Reviews
- Rate Learning Sessions
- View Received Reviews
- View Average Ratings
- Prevent Duplicate Reviews

### 5. Admin Panel
- User Statistics
- Registered User Management
- Search and Filter Users
- Role Management
- User Profile Management
- Reports and Analytics
- Booking Status Reports
- Monthly Booking Trends

### 6. Application Pages
- Home Page
- About Us
- User Dashboard
- Explore Skills
- Offer a Skill
- Find a Skill
- My Requests
- Teacher Requests
- Book a Session
- My Bookings
- Review and Rating
- My Reviews
- Admin Panel

## Application Screenshots

### 1. Home Page
![Home Page](screenshots/home.png)

### 2. Resident Dashboard
![Resident Dashboard](screenshots/dashboard.png)

### 3. Explore Skills
![Explore Skills](screenshots/explore-skills.png)

### 4. Admin Panel
![Admin Panel](screenshots/admin-panel.png)

### 5. My Bookings
![My Bookings](screenshots/my-bookings.png)

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core Programming Language |
| Object-Oriented Programming | Application Structure |
| MySQL | Database Management |
| Streamlit | Web Application Interface |
| Pandas | Data Handling and Analytics |
| bcrypt | Password Hashing |
| mysql-connector-python | MySQL Connectivity |
| python-dotenv | Environment Variable Management |
| pytest | Automated Testing |

## Project Architecture

The project follows a layered architecture:

- **Models:** Represent application entities and handle data validation.
- **Repositories:** Handle database operations.
- **Services:** Implement application business logic.
- **Config:** Manages database connectivity.
- **Scripts:** Contains database utility and maintenance scripts.
- **Tests:** Contains automated tests.

## Project Structure

```text
Community_Skill_Exchange/
│
├── app.py
│
├── config/
│   └── db.py
│
├── models/
│   ├── admin.py
│   ├── booking.py
│   ├── review.py
│   ├── skill.py
│   ├── skill_offer.py
│   ├── skill_request.py
│   └── user.py
│
├── repositories/
│   ├── booking_repository.py
│   ├── report_repository.py
│   ├── review_repository.py
│   ├── skill_offer_repository.py
│   ├── skill_repository.py
│   ├── skill_request_repository.py
│   └── user_repository.py
│
├── services/
│   ├── admin_service.py
│   ├── auth_service.py
│   ├── base_service.py
│   ├── booking_service.py
│   ├── matching_service.py
│   ├── report_service.py
│   ├── review_service.py
│   └── skill_service.py
│
├── database/
│   └── schema.sql
│
├── scripts/
│   ├── check_table.py
│   ├── read_users.py
│   ├── reset_password.py
│   └── update_user.py
│
├── tests/
│   ├── test_admin.py
│   ├── test_all_models.py
│   ├── test_auth_service.py
│   ├── test_booking.py
│   ├── test_connection.py
│   ├── test_matching_service.py
│   ├── test_review.py
│   ├── test_skill.py
│   ├── test_skill_offer.py
│   ├── test_skill_offer_repository.py
│   ├── test_skill_request.py
│   ├── test_skill_service.py
│   ├── test_user.py
│   ├── test_validation.py
│   ├── test_workflow.py
│   └── check_*.py
│
├── screenshots/
│   ├── home.png
│   ├── dashboard.png
│   ├── explore-skills.png
│   ├── admin-panel.png
│   └── my-bookings.png
│
├── exports/
├── pages/
├── utils/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Download or Clone the Project

Download or clone the project to your local computer.

```bash
git clone https://github.com/muskan-singh-01/Community-Skill-Exchange.git
```

### 2. Navigate to Project Directory

```bash
cd Community-Skill-Exchange
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Setup MySQL Database

1. Open MySQL Workbench.
2. Create a database named `community_skill_exchange`.
3. Open and execute `database/schema.sql` to create the required tables.
4. The database contains the following tables:

   - users
   - skills
   - skill_offers
   - skill_requests
   - bookings
   - reviews

**Note:** Execute the schema on a fresh database setup. It uses `CREATE TABLE IF NOT EXISTS` and does not delete existing tables.

### 7. Configure Environment Variables

Create a `.env` file in the project root.

Add your own MySQL credentials:

```env
DB_HOST=localhost
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=community_skill_exchange
```

A sample configuration is available in `.env.example`.

**Important:** Never upload your actual `.env` file or database password to GitHub.

### 8. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Testing

Run the automated test suite:

```bash
python -m pytest tests -v
```

### Latest Test Results

**41 tests passed successfully.**

The test suite includes:

- Model validation
- Service testing
- Repository checks
- Authentication tests
- Database connection test
- Skill and booking validation
- Review validation
- Workflow testing

Some tests use mocks or in-memory objects rather than a complete live application workflow.

The Streamlit interface was also manually checked for:

- Resident registration and login
- Resident dashboard and navigation
- Skill exploration and requests
- Booking and review pages
- Admin panel access
- User management and role management
- Reports and analytics
- Monthly booking trends

## Security and Configuration

- Passwords are stored using bcrypt hashing.
- Database credentials are managed through environment variables.
- `.env` is excluded from Git tracking through `.gitignore`.
- Role-based access control separates resident and admin functionality.
- Database operations use parameterized queries in the application.

## Future Enhancements

- Email Notifications
- Advanced Search and Filters
- User Messaging System
- Improved Analytics
- Online Learning Sessions
- Session Reminders

## Project Information

| Detail | Description |
|---|---|
| Project Name | Community Skill Exchange Platform |
| Category | Web Application |
| Backend | Python |
| Frontend | Streamlit |
| Database | MySQL |
| Architecture | OOP, Repository and Service Layers |
| Authentication | bcrypt |
| Testing | Pytest |

---

**Community Skill Exchange Platform — Share Skills, Learn Together, Grow Together.**