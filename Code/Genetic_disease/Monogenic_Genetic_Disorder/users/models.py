from django.db import models
from django.contrib.auth.hashers import make_password

# Create your models here.
class UserRegistrationModel(models.Model):
    name = models.CharField(max_length=100)
    loginid = models.CharField(unique=True, max_length=100)
    password = models.CharField(max_length=255)
    mobile = models.CharField(unique=True, max_length=100)
    email = models.CharField(unique=True, max_length=100)
    locality = models.CharField(max_length=100)
    address = models.CharField(max_length=1000)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    status = models.CharField(max_length=100)

    def save(self, *args, **kwargs):
        # Hash password before saving if it's not already hashed
        if not self.password.startswith('pbkdf2_'):
            self.password = make_password(self.password)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.loginid

    class Meta:
        db_table = 'UserRegistrations'


class PredictionHistory(models.Model):
    user = models.ForeignKey(UserRegistrationModel, on_delete=models.CASCADE)
    age = models.FloatField()
    gender = models.IntegerField()
    family_history = models.IntegerField()
    hemoglobin = models.FloatField()
    fetal_hemoglobin = models.FloatField()
    rdw_cv = models.FloatField()
    serum_ferritin = models.FloatField()
    brca1_expression = models.FloatField()
    p53_mutation = models.IntegerField()
    sweat_chloride = models.FloatField()
    sickled_rbc_percent = models.FloatField()
    il6_level = models.FloatField()
    predicted_disease_class = models.IntegerField()
    predicted_disease_name = models.CharField(max_length=100)
    confidence_score = models.FloatField()
    prediction_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.loginid} - {self.predicted_disease_name} ({self.prediction_date})"

    class Meta:
        db_table = 'PredictionHistory'
        ordering = ['-prediction_date']