# MessMap 🗺️

**MessMap** is a location-based mess finder application that helps students discover and explore nearby mess/canteen options with real-time menu information.

## 🌟 Features

### For Students (Consumers):
- 📍 Find nearby messes based on location
- 🔍 Search for specific food items ("I'm craving Biryani")
- 🥗 Filter by diet type (Veg/Non-Veg/Vegan/Jain)
- 📋 View today's menu in real-time
- ⭐ Read and write reviews
- 📞 Direct contact with mess owners

### For Mess Owners:
- 🏪 Create and manage mess profile
- 📝 Add/Edit/Delete menu items
- 🍽️ Update today's menu for each meal type
- 🔄 Real-time menu status updates
- 📊 Track reviews and ratings

## 🛠️ Tech Stack

- **Backend:** Django 4.2.7
- **Frontend:** HTML5, Bootstrap 5, JavaScript
- **Database:** SQLite (Development) / PostgreSQL (Production)
- **Authentication:** Django Auth with Custom User Model
- **Maps:** Haversine formula for distance calculation

## 📦 Installation

### Prerequisites
- Python 3.8+
- pip
- virtualenv

### Setup Instructions

1. **Clone the repository**
git clone https://github.com/Siddhesh-repo/MessMap.git
cd MessMap

2. **Create virtual environment**
python -m venv venv

Activate virtual environment
Windows:
venv\Scripts\activate

Mac/Linux:
source venv/bin/activate


3. **Install dependencies**
pip install -r requirements.txt


4. **Set up environment variables**
Create a `.env` file in the project root:
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1


5. **Run migrations**
python manage.py makemigrations
python manage.py migrate


6. **Create superuser**
python manage.py createsuperuser


7. **Run development server**
python manage.py runserver


8. **Access the application**
- Main app: http://127.0.0.1:8000
- Admin panel: http://127.0.0.1:8000/admin

## 📱 Usage

### As a Student:
1. Register as a "Consumer"
2. Login to view nearby messes
3. Use the search feature to find specific dishes
4. Click on a mess to view full details and today's menu
5. Leave reviews for messes you've visited

### As a Mess Owner:
1. Register as a "Mess Owner"
2. Login and create your mess via admin panel
3. Add menu items through the dashboard
4. Update today's menu for breakfast/lunch/dinner
5. Toggle "Serving Now" status in real-time

## 📁 Project Structure

MessMap/
├── messmap/ # Project settings
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
├── core/ # Main application
│ ├── models.py # Database models
│ ├── views.py # View functions
│ ├── admin.py # Admin configuration
│ └── urls.py # URL routing
├── templates/ # HTML templates
│ ├── base.html
│ ├── login.html
│ ├── register.html
│ ├── consumer/
│ └── mess_owner/
├── static/ # Static files (CSS, JS, Images)
├── media/ # User uploads
├── requirements.txt # Python dependencies
├── .env # Environment variables
└── manage.py # Django management script


## 🚀 Deployment

Coming soon! Will be deployed on Railway/Render.

## 🤝 Contributing

This is a student project. Feedback and suggestions are welcome!

## 📄 License

This project is for educational purposes.

## 👨‍💻 Developer

**Your Name**
- GitHub: [@Siddhesh-repo](https://github.com/Siddhesh-repo)
- Email: potesiddhesh20@gmail.com

**Note:** This project is being developed as a major project to help students find affordable and quality mess options near their colleges.