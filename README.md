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

Tommorrow Implement the models and test these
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

## Screenshot
** Setup the Project and check Runnig state**

![PawPals Django Admin](asset/run.png)

