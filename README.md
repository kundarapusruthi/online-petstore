# Online Pet Store with Veterinary Doctor Consultation System

A comprehensive Django-based web application that combines an e-commerce pet store with veterinary consultation services.

## Features

### User Module
- User registration and login system
- Profile management
- Pet registration and management
- Secure authentication

### Pet Store Module
- Product browsing and search
- Category-based filtering
- Shopping cart functionality
- Wishlist management
- Product reviews and ratings
- Order tracking

### Veterinary Consultation Module
- Doctor profiles and availability
- Appointment booking system
- Medical records management
- Online consultation chat
- Vaccination tracking
- Prescription management

### Admin Dashboard
- User management
- Product management
- Order management
- Appointment management
- Reports and analytics
- System settings
- Notifications

## Technology Stack

- **Backend**: Django 6.0.2
- **Database**: SQLite (development), MySQL/PostgreSQL (production)
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Authentication**: Django's built-in authentication system

## Project Structure

```
petstore_vet/
├── petstore_vet/          # Main project settings
├── users/                 # User management app
├── store/                 # Pet store e-commerce app
├── veterinary/            # Veterinary consultation app
├── admin_dashboard/       # Admin dashboard app
├── templates/             # HTML templates
├── static/               # CSS, JavaScript, images
├── media/                # User uploaded files
└── manage_sample_data.py  # Sample data script
```

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install django
   ```

4. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```

6. Load sample data (optional):
   ```bash
   python manage_sample_data.py
   ```

7. Run the development server:
   ```bash
   python manage.py runserver
   ```

## Access Points

- **Main Application**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Admin Dashboard**: http://127.0.0.1:8000/admin-dashboard/

## Default Users

- **Admin**: Username: `admin`, Password: (set during superuser creation)
- **Sample Customer**: Username: `john_doe`, Password: `password123`
- **Sample Doctor**: Username: `dr_wilson`, Password: `password123`

## Key Models

### Users App
- `User`: Extended user model with customer/doctor roles
- `UserProfile`: Additional user information
- `Pet`: Pet registration and management

### Store App
- `Category`: Product categories
- `Product`: Pet products with inventory
- `Cart`/`CartItem`: Shopping cart system
- `Order`/`OrderItem`: Order management
- `ProductReview`: Product ratings and reviews
- `Wishlist`: User wishlists

### Veterinary App
- `VeterinaryDoctor`: Doctor profiles
- `DoctorAvailability`: Schedule management
- `Appointment`: Appointment booking
- `MedicalRecord`: Pet medical history
- `Prescription`: Medication prescriptions
- `ConsultationChat`/`ChatMessage`: Online consultations

### Admin Dashboard App
- `SystemReport`: Generated reports
- `SystemSettings`: Configuration settings
- `Notification`: User notifications
- `ActivityLog`: System activity tracking
- `FAQ`: Frequently asked questions
- `Testimonial`: Customer testimonials

## Features Overview

### Shopping Experience
- Browse products by category
- Search and filter products
- Add items to cart
- Manage wishlist
- View product details and reviews
- Secure checkout process

### Veterinary Services
- Browse available doctors
- Book appointments online
- View doctor availability
- Manage pet medical records
- Access vaccination history
- Online consultation via chat

### Admin Management
- Comprehensive dashboard with statistics
- User and role management
- Product inventory management
- Order processing and tracking
- Appointment scheduling
- Report generation
- System configuration

## Security Features
- Secure user authentication
- Role-based access control
- CSRF protection
- SQL injection prevention
- XSS protection

## Future Enhancements
- Payment gateway integration (Stripe/PayPal)
- Email notifications
- SMS alerts for appointments
- Mobile app development
- Advanced search and recommendations
- Multi-language support
- Real-time chat notifications

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational purposes. Feel free to use and modify as needed.
