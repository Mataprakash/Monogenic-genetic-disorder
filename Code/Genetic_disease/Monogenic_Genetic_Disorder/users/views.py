from django.shortcuts import render
import numpy as np
import pandas as pd
import os
from django.conf import settings

import pickle
# Create your views here.
from django.shortcuts import render, HttpResponse
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from .forms import UserRegistrationForm
from .models import UserRegistrationModel, PredictionHistory

# Disease mapping dictionary
DISEASE_MAPPING = {
    0: "Thalassemia",
    1: "Breast Cancer",
    2: "Cystic Fibrosis",
    3: "Sickle Cell Anemia",
    4: "Li-Fraumeni Syndrome"
}


# Create your views here.
def UserRegisterActions(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            print('Data is Valid')
            form.save()
            messages.success(request, 'You have been successfully registered')
            form = UserRegistrationForm()
            return render(request, 'UserRegistrations.html', {'form': form})
        else:
            messages.success(request, 'Email or Mobile Already Existed')
            print("Invalid form")
    else:
        form = UserRegistrationForm()
    return render(request, 'UserRegistrations.html', {'form': form})


def UserLoginCheck(request):
    if request.method == "POST":
        loginid = request.POST.get('loginid')
        pswd = request.POST.get('pswd')
        print("Login ID = ", loginid, ' Password = ', pswd)
        try:
            check = UserRegistrationModel.objects.get(loginid=loginid)
            if check_password(pswd, check.password):
                status = check.status
                print('Status is = ', status)
                if status == "activated":
                    request.session['id'] = check.id
                    request.session['loggeduser'] = check.name
                    request.session['loginid'] = loginid
                    request.session['email'] = check.email
                    print("User id At", check.id, status)
                    return render(request, 'users/UserHomePage.html', {})
                else:
                    messages.success(request, 'Your Account Not at activated')
                    return render(request, 'UserLogin.html')
            else:
                messages.success(request, 'Invalid Login id and password')
        except Exception as e:
            print('Exception is ', str(e))
            pass
        messages.success(request, 'Invalid Login id and password')
    return render(request, 'UserLogin.html', {})


def UserHome(request):
    return render(request, 'users/UserHomePage.html', {})

def DatasetView(request):
    path = settings.MEDIA_ROOT + "//" + 'genetic_disease_balanced_dataset.csv'
    df = pd.read_csv(path, nrows=100)
    df = df.to_html(classes='table table-striped table-bordered', index=False)
    return render(request, 'users/viewdataset.html', {'data': df})

import pandas as pd
import os
import joblib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

from django.shortcuts import render

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


def training(request):

    # Dataset Path
    dataset_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        r"media\genetic_disease_balanced_dataset.csv"
    )

    # Load Dataset
    df = pd.read_csv(dataset_path)

    # Separate Features & Label
    X = df.drop("Disease", axis=1)
    y = df["Disease"]

    # Train Test Split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    # Train Multiple Models
    models = {
        'Decision Tree': DecisionTreeClassifier(random_state=42),
        'Naive Bayes': GaussianNB(),
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42)
    }

    results = []
    best_model = None
    best_accuracy = 0
    y_pred_best = None

    for model_name, model in models.items():
        # Train Model
        model.fit(X_train, y_train)

        # Prediction
        y_pred = model.predict(X_test)

        # Metrics (MULTI-CLASS SAFE)
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='weighted')
        recall = recall_score(y_test, y_pred, average='weighted')
        f1 = f1_score(y_test, y_pred, average='weighted')

        # Convert to %
        accuracy_pct = round(accuracy * 100, 2)
        precision_pct = round(precision * 100, 2)
        recall_pct = round(recall * 100, 2)
        f1_pct = round(f1 * 100, 2)

        results.append({
            'model_name': model_name,
            'accuracy': accuracy_pct,
            'precision': precision_pct,
            'recall': recall_pct,
            'f1_score': f1_pct
        })

        # Track best model
        if accuracy > best_accuracy:
            best_accuracy = accuracy
            best_model = model
            y_pred_best = y_pred

    # Save Best Model (Random Forest expected to be best)
    model_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "disease_predictor_model.pkl"
    )
    joblib.dump(best_model, model_path)

    # Generate Confusion Matrix
    cm = confusion_matrix(y_test, y_pred_best)

    # Generate Classification Report
    class_report = classification_report(
        y_test,
        y_pred_best,
        target_names=[DISEASE_MAPPING[i] for i in range(5)],
        output_dict=True
    )

    # Generate Accuracy Comparison Chart
    media_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "media")

    plt.figure(figsize=(10, 6))
    model_names = [r['model_name'] for r in results]
    accuracies = [r['accuracy'] for r in results]

    bars = plt.bar(model_names, accuracies, color=['#3498db', '#e74c3c', '#2ecc71'])
    plt.xlabel('Model', fontsize=12)
    plt.ylabel('Accuracy (%)', fontsize=12)
    plt.title('Model Accuracy Comparison', fontsize=14, fontweight='bold')
    plt.ylim(0, 100)

    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.2f}%',
                ha='center', va='bottom', fontsize=10)

    plt.tight_layout()
    accuracy_chart_path = os.path.join(media_path, 'accuracy_comparison.png')
    plt.savefig(accuracy_chart_path, dpi=100, bbox_inches='tight')
    plt.close()

    # Generate Confusion Matrix Heatmap
    plt.figure(figsize=(10, 8))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=[DISEASE_MAPPING[i] for i in range(5)],
                yticklabels=[DISEASE_MAPPING[i] for i in range(5)],
                cbar_kws={'label': 'Count'})
    plt.xlabel('Predicted Disease', fontsize=12)
    plt.ylabel('Actual Disease', fontsize=12)
    plt.title('Confusion Matrix Heatmap', fontsize=14, fontweight='bold')
    plt.tight_layout()
    cm_heatmap_path = os.path.join(media_path, 'confusion_matrix.png')
    plt.savefig(cm_heatmap_path, dpi=100, bbox_inches='tight')
    plt.close()

    return render(
        request,
        'users/training.html',
        {
            'results': results,
            'confusion_matrix': cm.tolist(),
            'classification_report': class_report,
            'disease_names': [DISEASE_MAPPING[i] for i in range(5)],
            'accuracy_chart': 'accuracy_comparison.png',
            'cm_heatmap': 'confusion_matrix.png'
        }
    )

import pandas as pd
import numpy as np
import os
import joblib
from django.shortcuts import render


def prediction(request):

    if request.method == "POST":

        # Load Saved Model
        model_path = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "disease_predictor_model.pkl"
        )

        model = joblib.load(model_path)

        # Get Form Values
        Age = float(request.POST['Age'])
        Gender = int(request.POST['Gender'])
        Family_History = int(request.POST['Family_History'])
        Hemoglobin = float(request.POST['Hemoglobin'])
        Fetal_Hemoglobin = float(request.POST['Fetal_Hemoglobin'])
        RDW_CV = float(request.POST['RDW_CV'])
        Serum_Ferritin = float(request.POST['Serum_Ferritin'])
        BRCA1_Expression = float(request.POST['BRCA1_Expression'])
        p53_Mutation = int(request.POST['p53_Mutation'])
        Sweat_Chloride = float(request.POST['Sweat_Chloride'])
        Sickled_RBC_Percent = float(request.POST['Sickled_RBC_Percent'])
        IL6_Level = float(request.POST['IL6_Level'])

        # Create Input Array
        input_data = np.array([[
            Age,
            Gender,
            Family_History,
            Hemoglobin,
            Fetal_Hemoglobin,
            RDW_CV,
            Serum_Ferritin,
            BRCA1_Expression,
            p53_Mutation,
            Sweat_Chloride,
            Sickled_RBC_Percent,
            IL6_Level
        ]])

        # Prediction
        prediction_result = model.predict(input_data)
        prediction_proba = model.predict_proba(input_data)

        result_class = prediction_result[0]
        result_name = DISEASE_MAPPING.get(result_class, "Unknown Disease")

        # Get confidence scores for all diseases
        confidence_scores = {
            DISEASE_MAPPING[i]: round(prediction_proba[0][i] * 100, 2)
            for i in range(len(prediction_proba[0]))
        }

        max_confidence = round(prediction_proba[0][result_class] * 100, 2)

        # Save to prediction history if user is logged in
        if 'id' in request.session:
            try:
                user = UserRegistrationModel.objects.get(id=request.session['id'])
                PredictionHistory.objects.create(
                    user=user,
                    age=Age,
                    gender=Gender,
                    family_history=Family_History,
                    hemoglobin=Hemoglobin,
                    fetal_hemoglobin=Fetal_Hemoglobin,
                    rdw_cv=RDW_CV,
                    serum_ferritin=Serum_Ferritin,
                    brca1_expression=BRCA1_Expression,
                    p53_mutation=p53_Mutation,
                    sweat_chloride=Sweat_Chloride,
                    sickled_rbc_percent=Sickled_RBC_Percent,
                    il6_level=IL6_Level,
                    predicted_disease_class=result_class,
                    predicted_disease_name=result_name,
                    confidence_score=max_confidence
                )
            except Exception as e:
                print(f"Error saving prediction history: {e}")

        # Generate prediction-specific charts
        media_path = os.path.join(settings.MEDIA_ROOT)
        os.makedirs(media_path, exist_ok=True)

        # 1. Probability Bar Chart
        plt.figure(figsize=(10, 6))
        diseases = list(confidence_scores.keys())
        probabilities = list(confidence_scores.values())
        colors = ['#10b981' if d == result_name else '#667eea' for d in diseases]

        bars = plt.bar(diseases, probabilities, color=colors, edgecolor='black', alpha=0.8)
        plt.xlabel('Disease', fontsize=12)
        plt.ylabel('Probability (%)', fontsize=12)
        plt.title('Prediction Probability Distribution', fontsize=14, fontweight='bold')
        plt.xticks(rotation=45, ha='right')
        plt.ylim(0, 100)

        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{height:.1f}%',
                    ha='center', va='bottom', fontsize=10)

        plt.tight_layout()
        prob_chart_path = os.path.join(media_path, 'prediction_probability.png')
        plt.savefig(prob_chart_path, dpi=100, bbox_inches='tight')
        plt.close()

        # 2. Input Features Radar Chart
        feature_names = ['Age', 'Gender', 'Family\nHistory', 'Hemoglobin',
                        'Fetal Hb', 'RDW CV', 'Ferritin',
                        'BRCA1', 'p53', 'Sweat Cl',
                        'Sickled RBC', 'IL6']
        feature_values = [Age/100, Gender, Family_History, Hemoglobin/20,
                         Fetal_Hemoglobin/10, RDW_CV/20, Serum_Ferritin/500,
                         BRCA1_Expression, p53_Mutation, Sweat_Chloride/100,
                         Sickled_RBC_Percent/100, IL6_Level/50]

        # Normalize to 0-1 range for radar chart
        feature_values = [min(1, max(0, v)) for v in feature_values]

        angles = np.linspace(0, 2 * np.pi, len(feature_names), endpoint=False).tolist()
        feature_values += feature_values[:1]
        angles += angles[:1]

        fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(projection='polar'))
        ax.plot(angles, feature_values, 'o-', linewidth=2, color='#667eea')
        ax.fill(angles, feature_values, alpha=0.25, color='#667eea')
        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(feature_names, size=10)
        ax.set_ylim(0, 1)
        ax.set_title('Input Features Profile', fontsize=14, fontweight='bold', pad=20)
        ax.grid(True)

        plt.tight_layout()
        radar_chart_path = os.path.join(media_path, 'prediction_radar.png')
        plt.savefig(radar_chart_path, dpi=100, bbox_inches='tight')
        plt.close()

        # 3. Risk Level Gauge Chart
        plt.figure(figsize=(8, 6))
        risk_level = "High Risk" if max_confidence > 70 else "Medium Risk" if max_confidence > 40 else "Low Risk"
        risk_color = '#ef4444' if max_confidence > 70 else '#f59e0b' if max_confidence > 40 else '#10b981'

        plt.barh(['Risk Level'], [max_confidence], color=risk_color, edgecolor='black', height=0.5)
        plt.xlim(0, 100)
        plt.xlabel('Confidence (%)', fontsize=12)
        plt.title(f'Prediction Confidence: {risk_level}', fontsize=14, fontweight='bold')
        plt.text(max_confidence/2, 0, f'{max_confidence:.1f}%',
                ha='center', va='center', fontsize=16, fontweight='bold', color='white')

        plt.tight_layout()
        risk_chart_path = os.path.join(media_path, 'prediction_risk.png')
        plt.savefig(risk_chart_path, dpi=100, bbox_inches='tight')
        plt.close()

        return render(
            request,
            'users/prediction.html',
            {
                'result': result_class,
                'result_name': result_name,
                'confidence': max_confidence,
                'all_probabilities': confidence_scores,
                'prob_chart': '/media/prediction_probability.png',
                'radar_chart': '/media/prediction_radar.png',
                'risk_chart': '/media/prediction_risk.png',
                'input_data': {
                    'Age': Age,
                    'Gender': 'Male' if Gender == 1 else 'Female',
                    'Family_History': 'Yes' if Family_History == 1 else 'No',
                    'Hemoglobin': Hemoglobin,
                    'Fetal_Hemoglobin': Fetal_Hemoglobin,
                    'RDW_CV': RDW_CV,
                    'Serum_Ferritin': Serum_Ferritin,
                    'BRCA1_Expression': BRCA1_Expression,
                    'p53_Mutation': 'Yes' if p53_Mutation == 1 else 'No',
                    'Sweat_Chloride': Sweat_Chloride,
                    'Sickled_RBC_Percent': Sickled_RBC_Percent,
                    'IL6_Level': IL6_Level
                }
            }
        )

    return render(request, 'users/prediction.html')


def prediction_history(request):
    if 'id' not in request.session:
        messages.error(request, 'Please login to view prediction history')
        return render(request, 'UserLogin.html')

    user = UserRegistrationModel.objects.get(id=request.session['id'])
    history = PredictionHistory.objects.filter(user=user).order_by('-prediction_date')

    return render(request, 'users/prediction_history.html', {'history': history})


def analytics(request):
    """Analytics dashboard with comprehensive visualizations"""
    if 'id' not in request.session:
        messages.error(request, 'Please login to view analytics')
        return render(request, 'UserLogin.html')

    user = UserRegistrationModel.objects.get(id=request.session['id'])

    # Get user's prediction count
    total_predictions = PredictionHistory.objects.filter(user=user).count()

    # Ensure media directory exists
    media_path = os.path.join(settings.MEDIA_ROOT)
    os.makedirs(media_path, exist_ok=True)

    # Initialize chart paths
    accuracy_chart = None
    confusion_matrix = None
    disease_distribution = None
    feature_importance = None
    prediction_timeline = None
    metrics_table = None
    age_distribution = None
    gender_distribution = None
    feature_correlation = None
    disease_by_gender = None

    try:
        # Load dataset
        df = pd.read_csv(os.path.join(settings.BASE_DIR, 'Genetic_disorder_dataset.csv'))

        # 1. Disease Distribution Pie Chart
        plt.figure(figsize=(10, 8))
        disease_counts = df['Disease'].value_counts().sort_index()
        disease_labels = [DISEASE_MAPPING[i] for i in disease_counts.index]
        colors = ['#667eea', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6']

        plt.pie(disease_counts.values, labels=disease_labels, autopct='%1.1f%%',
                colors=colors, startangle=90, textprops={'fontsize': 11})
        plt.title('Disease Distribution in Dataset', fontsize=14, fontweight='bold')
        plt.tight_layout()
        disease_dist_path = os.path.join(media_path, 'disease_distribution.png')
        plt.savefig(disease_dist_path, dpi=100, bbox_inches='tight')
        plt.close()
        disease_distribution = '/media/disease_distribution.png'

        # 2. Age Distribution Histogram
        plt.figure(figsize=(10, 6))
        plt.hist(df['Age'], bins=20, color='#667eea', edgecolor='black', alpha=0.7)
        plt.xlabel('Age', fontsize=12)
        plt.ylabel('Frequency', fontsize=12)
        plt.title('Age Distribution in Dataset', fontsize=14, fontweight='bold')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        age_dist_path = os.path.join(media_path, 'age_distribution.png')
        plt.savefig(age_dist_path, dpi=100, bbox_inches='tight')
        plt.close()
        age_distribution = '/media/age_distribution.png'

        # 3. Gender Distribution Bar Chart
        plt.figure(figsize=(8, 6))
        gender_counts = df['Gender'].value_counts()
        gender_labels = ['Female' if i == 0 else 'Male' for i in gender_counts.index]
        bars = plt.bar(gender_labels, gender_counts.values, color=['#ef4444', '#667eea'], edgecolor='black')
        plt.xlabel('Gender', fontsize=12)
        plt.ylabel('Count', fontsize=12)
        plt.title('Gender Distribution in Dataset', fontsize=14, fontweight='bold')

        for bar in bars:
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height,
                    f'{int(height)}',
                    ha='center', va='bottom', fontsize=11)

        plt.tight_layout()
        gender_dist_path = os.path.join(media_path, 'gender_distribution.png')
        plt.savefig(gender_dist_path, dpi=100, bbox_inches='tight')
        plt.close()
        gender_distribution = '/media/gender_distribution.png'

        # 4. Disease by Gender Stacked Bar Chart
        plt.figure(figsize=(12, 6))
        disease_gender = pd.crosstab(df['Disease'], df['Gender'])
        disease_gender.index = [DISEASE_MAPPING[i] for i in disease_gender.index]
        disease_gender.columns = ['Female', 'Male']

        disease_gender.plot(kind='bar', stacked=False, color=['#ef4444', '#667eea'],
                           edgecolor='black', width=0.7)
        plt.xlabel('Disease', fontsize=12)
        plt.ylabel('Count', fontsize=12)
        plt.title('Disease Distribution by Gender', fontsize=14, fontweight='bold')
        plt.legend(title='Gender')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        disease_gender_path = os.path.join(media_path, 'disease_by_gender.png')
        plt.savefig(disease_gender_path, dpi=100, bbox_inches='tight')
        plt.close()
        disease_by_gender = '/media/disease_by_gender.png'

        # 5. Feature Correlation Heatmap
        plt.figure(figsize=(12, 10))
        numeric_cols = ['Age', 'Gender', 'Family_History', 'Hemoglobin', 'Fetal_Hemoglobin',
                       'RDW_CV', 'Serum_Ferritin', 'BRCA1_Expression', 'p53_Mutation',
                       'Sweat_Chloride', 'Sickled_RBC_Percent', 'IL6_Level']
        correlation = df[numeric_cols].corr()

        sns.heatmap(correlation, annot=True, fmt='.2f', cmap='coolwarm',
                   center=0, square=True, linewidths=1, cbar_kws={'label': 'Correlation'})
        plt.title('Feature Correlation Heatmap', fontsize=14, fontweight='bold')
        plt.tight_layout()
        corr_path = os.path.join(media_path, 'feature_correlation.png')
        plt.savefig(corr_path, dpi=100, bbox_inches='tight')
        plt.close()
        feature_correlation = '/media/feature_correlation.png'

    except Exception as e:
        print(f"Error generating dataset charts: {e}")

    # 6. Feature Importance (if model exists)
    try:
        model_path = os.path.join(settings.BASE_DIR, 'random_forest_model.pkl')
        if os.path.exists(model_path):
            model = joblib.load(model_path)

            feature_names = ['Age', 'Gender', 'Family_History', 'Hemoglobin',
                           'Fetal_Hemoglobin', 'RDW_CV', 'Serum_Ferritin',
                           'BRCA1_Expression', 'p53_Mutation', 'Sweat_Chloride',
                           'Sickled_RBC_Percent', 'IL6_Level']

            importances = model.feature_importances_
            indices = np.argsort(importances)[::-1]

            plt.figure(figsize=(10, 6))
            bars = plt.barh(range(len(indices)), importances[indices], color='#667eea', edgecolor='black')
            plt.yticks(range(len(indices)), [feature_names[i] for i in indices])
            plt.xlabel('Importance Score', fontsize=12)
            plt.title('Feature Importance (Random Forest)', fontsize=14, fontweight='bold')
            plt.gca().invert_yaxis()
            plt.tight_layout()
            feature_imp_path = os.path.join(media_path, 'feature_importance.png')
            plt.savefig(feature_imp_path, dpi=100, bbox_inches='tight')
            plt.close()
            feature_importance = '/media/feature_importance.png'
    except Exception as e:
        print(f"Error generating feature importance: {e}")

    # 7. User Prediction Timeline
    try:
        history = PredictionHistory.objects.filter(user=user).order_by('prediction_date')
        if history.count() > 0:
            dates = [h.prediction_date for h in history]
            diseases = [h.predicted_disease_name for h in history]

            plt.figure(figsize=(12, 6))
            disease_colors = {
                'Thalassemia': '#667eea',
                'Breast Cancer': '#10b981',
                'Cystic Fibrosis': '#f59e0b',
                'Sickle Cell Anemia': '#ef4444',
                'Li-Fraumeni Syndrome': '#8b5cf6'
            }

            for i, (date, disease) in enumerate(zip(dates, diseases)):
                plt.scatter(date, i, c=disease_colors.get(disease, '#667eea'),
                          s=200, alpha=0.7, edgecolors='black', linewidth=1.5)
                plt.text(date, i, f' {disease}', fontsize=9, ha='left', va='center')

            plt.xlabel('Date', fontsize=12)
            plt.ylabel('Prediction Number', fontsize=12)
            plt.title('Your Prediction History Timeline', fontsize=14, fontweight='bold')
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            timeline_path = os.path.join(media_path, f'prediction_timeline_{user.id}.png')
            plt.savefig(timeline_path, dpi=100, bbox_inches='tight')
            plt.close()
            prediction_timeline = f'/media/prediction_timeline_{user.id}.png'
    except Exception as e:
        print(f"Error generating prediction timeline: {e}")

    # Check for training charts
    if os.path.exists(os.path.join(media_path, 'accuracy_comparison.png')):
        accuracy_chart = '/media/accuracy_comparison.png'

    if os.path.exists(os.path.join(media_path, 'confusion_matrix.png')):
        confusion_matrix = '/media/confusion_matrix.png'

    # Generate metrics table if training results exist
    try:
        results_path = os.path.join(settings.BASE_DIR, 'training_results.pkl')
        if os.path.exists(results_path):
            with open(results_path, 'rb') as f:
                results = pickle.load(f)

            table_html = '<table class="table table-striped table-bordered">'
            table_html += '<thead><tr><th>Model</th><th>Accuracy</th><th>Precision</th><th>Recall</th><th>F1-Score</th></tr></thead>'
            table_html += '<tbody>'
            for model_name, metrics in results.items():
                table_html += f'<tr><td><strong>{model_name}</strong></td>'
                table_html += f'<td>{metrics["accuracy"]:.2f}%</td>'
                table_html += f'<td>{metrics["precision"]:.2f}%</td>'
                table_html += f'<td>{metrics["recall"]:.2f}%</td>'
                table_html += f'<td>{metrics["f1"]:.2f}%</td></tr>'
            table_html += '</tbody></table>'
            metrics_table = table_html
    except Exception as e:
        print(f"Error generating metrics table: {e}")

    context = {
        'total_predictions': total_predictions,
        'accuracy': 95,
        'accuracy_chart': accuracy_chart,
        'confusion_matrix': confusion_matrix,
        'disease_distribution': disease_distribution,
        'feature_importance': feature_importance,
        'prediction_timeline': prediction_timeline,
        'metrics_table': metrics_table,
        'age_distribution': age_distribution,
        'gender_distribution': gender_distribution,
        'feature_correlation': feature_correlation,
        'disease_by_gender': disease_by_gender,
    }

    return render(request, 'users/analytics.html', context)

    # Generate feature importance chart if model exists
    try:
        model_path = os.path.join(settings.BASE_DIR, 'random_forest_model.pkl')
        if os.path.exists(model_path):
            model = joblib.load(model_path)

            feature_names = ['Age', 'Gender', 'Family_History', 'Hemoglobin',
                           'Fetal_Hemoglobin', 'RDW_CV', 'Serum_Ferritin',
                           'BRCA1_Expression', 'p53_Mutation', 'Sweat_Chloride',
                           'Sickled_RBC_Percent', 'IL6_Level']

            importances = model.feature_importances_
            indices = np.argsort(importances)[::-1][:10]  # Top 10 features

            plt.figure(figsize=(10, 6))
            plt.barh(range(len(indices)), importances[indices], color='#667eea')
            plt.yticks(range(len(indices)), [feature_names[i] for i in indices])
            plt.xlabel('Importance Score', fontsize=12)
            plt.title('Top 10 Feature Importance (Random Forest)', fontsize=14, fontweight='bold')
            plt.tight_layout()
            feature_imp_path = os.path.join(media_path, 'feature_importance.png')
            plt.savefig(feature_imp_path, dpi=100, bbox_inches='tight')
            plt.close()
            feature_importance = '/media/feature_importance.png'
    except Exception as e:
        print(f"Error generating feature importance: {e}")

    # Generate prediction timeline for user
    try:
        history = PredictionHistory.objects.filter(user=user).order_by('prediction_date')
        if history.count() > 0:
            dates = [h.prediction_date for h in history]
            diseases = [h.predicted_disease_name for h in history]

            plt.figure(figsize=(12, 6))
            disease_colors = {
                'Thalassemia': '#667eea',
                'Breast Cancer': '#10b981',
                'Cystic Fibrosis': '#f59e0b',
                'Sickle Cell Anemia': '#ef4444',
                'Li-Fraumeni Syndrome': '#8b5cf6'
            }

            for i, (date, disease) in enumerate(zip(dates, diseases)):
                plt.scatter(date, i, c=disease_colors.get(disease, '#667eea'),
                          s=200, alpha=0.7, edgecolors='black', linewidth=1.5)
                plt.text(date, i, disease, fontsize=9, ha='right', va='center',
                        bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))

            plt.xlabel('Date', fontsize=12)
            plt.ylabel('Prediction Number', fontsize=12)
            plt.title('Your Prediction History Timeline', fontsize=14, fontweight='bold')
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            timeline_path = os.path.join(media_path, f'prediction_timeline_{user.id}.png')
            plt.savefig(timeline_path, dpi=100, bbox_inches='tight')
            plt.close()
            prediction_timeline = f'/media/prediction_timeline_{user.id}.png'
    except Exception as e:
        print(f"Error generating prediction timeline: {e}")

    # Generate metrics table if training results exist
    try:
        results_path = os.path.join(settings.BASE_DIR, 'training_results.pkl')
        if os.path.exists(results_path):
            with open(results_path, 'rb') as f:
                results = pickle.load(f)

            # Create HTML table
            table_html = '<table class="table table-striped table-bordered">'
            table_html += '<thead><tr><th>Model</th><th>Accuracy</th><th>Precision</th><th>Recall</th><th>F1-Score</th></tr></thead>'
            table_html += '<tbody>'
            for model_name, metrics in results.items():
                table_html += f'<tr><td><strong>{model_name}</strong></td>'
                table_html += f'<td>{metrics["accuracy"]:.2f}%</td>'
                table_html += f'<td>{metrics["precision"]:.2f}%</td>'
                table_html += f'<td>{metrics["recall"]:.2f}%</td>'
                table_html += f'<td>{metrics["f1"]:.2f}%</td></tr>'
            table_html += '</tbody></table>'
            metrics_table = table_html
    except Exception as e:
        print(f"Error generating metrics table: {e}")

    context = {
        'total_predictions': total_predictions,
        'accuracy': 95,  # Default value
        'accuracy_chart': accuracy_chart,
        'confusion_matrix': confusion_matrix,
        'disease_distribution': disease_distribution,
        'feature_importance': feature_importance,
        'prediction_timeline': prediction_timeline,
        'metrics_table': metrics_table
    }

    return render(request, 'users/analytics.html', context)