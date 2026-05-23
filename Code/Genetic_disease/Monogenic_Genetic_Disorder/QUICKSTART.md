# Quick Start Guide

## Getting Started in 5 Minutes

### 1. Start the Server
```bash
cd C:\Users\Prakash\Desktop\Genetic_disease\Monogenic_Genetic_Disorder
python manage.py runserver
```

### 2. Access the Application
Open your browser and go to: **http://127.0.0.1:8000**

### 3. Login Credentials

**Admin Login** (http://127.0.0.1:8000/AdminLogin/)
- Username: `admin`
- Password: `admin123`

**User Login** (http://127.0.0.1:8000/UserLogin/)
- First, register a new user at http://127.0.0.1:8000/UserRegister/
- Then login as admin to activate the user
- Finally, login with your user credentials

## Quick Workflow

### For Users:
1. **Register** → Wait for admin activation → **Login**
2. **View Dataset** → See the genetic disease data
3. **Train Model** → Train and compare 3 ML models
4. **Make Prediction** → Enter clinical features and get disease prediction
5. **View History** → Check your past predictions

### For Admins:
1. **Login** → Access admin dashboard
2. **View Users** → See all registered users
3. **Activate Users** → Approve pending registrations

## Features Overview

### Disease Predictions
The system predicts 5 genetic disorders:
- **Thalassemia** (Class 0)
- **Breast Cancer** (Class 1)
- **Cystic Fibrosis** (Class 2)
- **Sickle Cell Anemia** (Class 3)
- **Li-Fraumeni Syndrome** (Class 4)

### ML Models
- Decision Tree Classifier
- Naive Bayes Classifier
- Random Forest Classifier (Best Model)

### Input Features (12 Clinical Parameters)
1. Age
2. Gender (Male/Female)
3. Family History (Yes/No)
4. Hemoglobin level
5. Fetal Hemoglobin
6. RDW CV
7. Serum Ferritin
8. BRCA1 Expression
9. p53 Mutation (Yes/No)
10. Sweat Chloride
11. Sickled RBC Percent
12. IL6 Level

## What's New in This Version

✅ **Security Enhancements**
- Password hashing (PBKDF2)
- Secure admin authentication
- Session management

✅ **Multi-Model Training**
- Compare 3 ML algorithms
- Automatic best model selection
- Detailed metrics for each model

✅ **Enhanced Predictions**
- Disease names instead of numeric classes
- Confidence scores
- Probability distribution for all diseases
- Prediction history tracking

✅ **Visualizations**
- Accuracy comparison bar chart
- Confusion matrix heatmap
- Classification report with per-disease metrics

✅ **User Experience**
- Input tooltips with feature descriptions
- Enhanced result display
- Prediction history page
- Better UI/UX

## Sample Prediction Values

Try these sample values for testing:

**Example 1: Thalassemia**
- Age: 33, Gender: Female, Family History: No
- Hemoglobin: 8.7, Fetal Hemoglobin: 16.8
- RDW_CV: 17.92, Serum Ferritin: 38.49
- BRCA1: 0.24, p53: No
- Sweat Chloride: 35.84, Sickled RBC: 1.56, IL6: 7.36

**Example 2: Breast Cancer**
- Age: 45, Gender: Female, Family History: Yes
- Hemoglobin: 12.5, Fetal Hemoglobin: 2.5
- RDW_CV: 14.5, Serum Ferritin: 65.0
- BRCA1: 0.85, p53: Yes
- Sweat Chloride: 25.0, Sickled RBC: 0.5, IL6: 8.5

## Troubleshooting

**Server won't start?**
```bash
python manage.py migrate
python manage.py runserver
```

**Can't login as admin?**
```bash
python create_admin.py
```

**Charts not showing?**
- Train the model first at `/training/`
- Charts are generated automatically

**Forgot to activate user?**
- Login as admin
- Go to "User Details"
- Click "Activate" button

## Next Steps

1. Train the model first before making predictions
2. Register multiple users to test the system
3. Make predictions and check the history
4. Review the model comparison and metrics

## Support

For issues or questions, check the main README.md file for detailed documentation.

---
**System Status**: ✓ Ready to use
**Database**: ✓ Migrated
**Admin User**: ✓ Created
**Dependencies**: ✓ Listed in requirements.txt
