# Genetic Disorder Prediction System

A Machine Learning-Based Genetic Disorder Prediction System using Django and Python that predicts genetic disorders using clinical features.

## Features

### Core Functionality
- **Multi-Model Training**: Trains and compares Decision Tree, Naive Bayes, and Random Forest classifiers
- **Disease Prediction**: Predicts 5 genetic disorders:
  - Thalassemia
  - Breast Cancer
  - Cystic Fibrosis
  - Sickle Cell Anemia
  - Li-Fraumeni Syndrome
- **Prediction History**: Stores and displays user prediction history
- **Dataset Visualization**: View and analyze the genetic disease dataset
- **Model Evaluation**: Confusion matrix, classification report, and accuracy comparison charts

### Security Features
- Password hashing using Django's built-in hashers
- Secure admin authentication
- Session management
- CSRF protection

### User Management
- User registration with validation
- Admin approval workflow
- Separate admin and user dashboards

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Steps

1. **Navigate to project directory**
```bash
cd C:\Users\Prakash\Desktop\Genetic_disease\Monogenic_Genetic_Disorder
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Apply database migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

4. **Create admin user**
```bash
python create_admin.py
```

Default admin credentials:
- Username: `admin`
- Password: `admin123`
- Email: `admin@geneticdisorder.com`

5. **Run the development server**
```bash
python manage.py runserver
```

6. **Access the application**
- Open browser and go to: `http://127.0.0.1:8000`

## Usage

### For Users

1. **Register**: Create a new account at `/UserRegister/`
2. **Wait for Activation**: Admin must activate your account
3. **Login**: Login at `/UserLogin/`
4. **View Dataset**: Explore the genetic disease dataset
5. **Train Model**: Train ML models and view comparison metrics
6. **Make Predictions**: Enter clinical features to predict disease
7. **View History**: Check your past predictions

### For Admins

1. **Login**: Login at `/AdminLogin/` with admin credentials
2. **View Users**: See all registered users
3. **Activate Users**: Approve user registrations

## Project Structure

```
Monogenic_Genetic_Disorder/
├── admins/                     # Admin app
│   ├── models.py              # AdminModel
│   └── views.py               # Admin views
├── users/                      # User app
│   ├── models.py              # UserRegistrationModel, PredictionHistory
│   ├── views.py               # ML training, prediction, history
│   ├── forms.py               # User registration form
│   └── templatetags/          # Custom template filters
├── assets/
│   ├── templates/             # HTML templates
│   └── static/                # CSS, JS, images
├── media/                      # Dataset and generated charts
├── Monogenic_Genetic_Disorder/ # Main project settings
├── db.sqlite3                 # SQLite database
├── manage.py                  # Django management script
├── create_admin.py            # Admin creation script
└── requirements.txt           # Python dependencies
```

## Dataset

The system uses a balanced dataset with 980 records containing 12 clinical features:
- Age
- Gender
- Family History
- Hemoglobin
- Fetal Hemoglobin
- RDW CV (Red Cell Distribution Width)
- Serum Ferritin
- BRCA1 Expression
- p53 Mutation
- Sweat Chloride
- Sickled RBC Percent
- IL6 Level

## Machine Learning Models

### Models Trained
1. **Decision Tree Classifier**
2. **Gaussian Naive Bayes**
3. **Random Forest Classifier** (Best performing model)

### Evaluation Metrics
- Accuracy
- Precision (weighted)
- Recall (weighted)
- F1-Score (weighted)
- Confusion Matrix
- Classification Report

### Model Saving
The best performing model is automatically saved as `disease_predictor_model.pkl` and used for predictions.

## Visualizations

The system generates:
- **Accuracy Comparison Chart**: Bar chart comparing model accuracies
- **Confusion Matrix Heatmap**: Visual representation of prediction accuracy per disease
- **Classification Report**: Detailed per-class metrics

## API Endpoints

### Main Routes
- `/` - Home page
- `/UserRegister/` - User registration
- `/UserLogin/` - User login
- `/AdminLogin/` - Admin login

### User Routes (Requires Login)
- `/UserHome/` - User dashboard
- `/DatasetView/` - View dataset
- `/training/` - Train models
- `/prediction/` - Make predictions
- `/prediction_history/` - View prediction history

### Admin Routes (Requires Admin Login)
- `/AdminHome/` - Admin dashboard
- `/RegisterUsersView/` - View all users
- `/ActivaUsers/` - Activate user accounts

## Technologies Used

- **Backend**: Django 4.2.28
- **Database**: SQLite
- **Machine Learning**: scikit-learn 1.3.0
- **Data Processing**: pandas 2.0.3, numpy 1.24.3
- **Visualization**: matplotlib 3.7.2, seaborn 0.12.2
- **Model Persistence**: joblib 1.3.2
- **Frontend**: Bootstrap 4, HTML5, CSS3

## Security Notes

- Passwords are hashed using PBKDF2 algorithm
- CSRF protection enabled on all forms
- Session-based authentication
- Admin approval required for new users

## Future Enhancements

Potential improvements:
- Real clinical dataset integration
- Deep learning models (ANN, DNN)
- Explainable AI (SHAP, LIME)
- REST API for predictions
- Mobile application
- Multi-language support
- Data export functionality (CSV, PDF)

## Troubleshooting

### Common Issues

**Issue**: Charts not displaying
- **Solution**: Ensure media files are being served correctly. Check that `/media/` URL is accessible.

**Issue**: Admin login fails
- **Solution**: Run `python create_admin.py` to create/reset admin account.

**Issue**: Database errors
- **Solution**: Delete `db.sqlite3` and run migrations again:
  ```bash
  python manage.py makemigrations
  python manage.py migrate
  ```

**Issue**: Module not found errors
- **Solution**: Install all dependencies:
  ```bash
  pip install -r requirements.txt
  ```

## License

© 2026 Alex Corporation. All Rights Reserved.

## Contact

For issues or questions, please contact the development team.
