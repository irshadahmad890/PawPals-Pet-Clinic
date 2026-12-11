# PawPals Pet Clinic

A Django-based pet clinic management project
developed as part of the Ezitech Python Development
internship.


## Technologies

- Python
- Django
- SQLite
- python-decouple

## Project Setup

### 1. Clone the repository
git clone https://github.com/irshadahmad890/PawPals-Pet-Clinic.git 

cd PawPals-Pet-Clinic

### 2. Create virtual environment
python -m venv venv

### 3. Activate environment (Windows)
venv\Scripts\activate

### 4. Install dependencies
pip install -r requirements.txt

### 5. Configure environment variables
Create a .env file in the root directory.

Add your SECRET_KEY, DEBUG, and ALLOWED_HOSTS.

### 6. Run migrations
python manage.py migrate

### 7. Create superuser
python manage.py createsuperuser

### 8. Run development server
python manage.py runserver

Open http://127.0.0.1:8000/admin/

## Database Models

### Owner
- name
- phone
- email

### Pet
- name
- species
- owner (ForeignKey)

### Appointment
- date
- time
- pet (ForeignKey)
- reason


## Screenshots
### Django Admin Dashboard

<p align="center"><img src="assets/admin.png" alt="PawPals Django Admin Dashboard" width="750"></p>

### Database Management

<table>
  <tr>
    <td align="center"><strong>Owners</strong></td>
    <td align="center"><strong>Pets</strong></td>
    <td align="center"><strong>Appointments</strong></td>
  </tr>
  <tr>
    <td><img src="assets/owners.png" alt="Owners list" width="250"></td>
    <td><img src="assets/pets.png" alt="Pets list" width="250"></td>
    <td><img src="assets/appointments.png" alt="Appointments list" width="250"></td>
  </tr>
</table>

