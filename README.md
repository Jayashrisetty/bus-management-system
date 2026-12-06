# 🚌 Bus Management System

A web-based Bus Management System developed using **Python and Django** to organize and manage essential bus transportation operations.

## 📌 Project Overview

The Bus Management System is designed to provide a centralized platform for managing bus routes, schedules, passenger bookings, and payment-related operations.

The project follows a modular Django architecture, with separate applications for different functionalities.

## 🛠️ Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS
- **Database:** SQLite
- **Package Management:** pip

## 📂 Project Structure

```text
bus_system/
│
├── bookings/          # Booking management
├── bus_system/        # Main Django project configuration
├── core/              # Core application
├── payments/          # Payment management
├── routes/            # Bus route management
├── schedules/         # Bus schedule management
│
├── manage.py          # Django management utility
├── requirements.txt   # Project dependencies
└── README.md          # Project documentation
```

## ✨ Key Modules

### 1. Booking Management
- Handles bus booking-related operations.
- Includes booking forms and booking success pages.
- Provides booking list functionality.

### 2. Route Management
- Organizes bus route information.
- Provides route-related views and management.

### 3. Schedule Management
- Manages bus schedule information.
- Includes schedule-related operations.

### 4. Payment Management
- Handles payment-related operations.
- Provides payment views and management.

### 5. Core Module
- Contains the core application functionality.
- Includes the main application templates.

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.x
- pip
- Git

### Step 1: Clone the repository

```bash
git clone https://github.com/Jayashrisetty/bus-management-system.git
```

### Step 2: Navigate to the project directory

```bash
cd bus-management-system
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Apply database migrations

```bash
python manage.py migrate
```

### Step 7: Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## 🚀 Future Enhancements

- Online payment gateway integration
- User authentication and authorization
- Real-time seat availability
- Improved booking management
- Responsive user interface
- Admin dashboard enhancements

## 👩‍💻 Developer

**Jayashri Setty**

GitHub: https://github.com/Jayashrisetty
