from django.db import models

class LoanApplication(models.Model):
    app_id = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)
    amount = models.BigIntegerField()
    score = models.IntegerField()
    status = models.CharField(max_length=20, default='Pending')
    risk = models.CharField(max_length=10)
    income = models.BigIntegerField()
    occupation = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    cmnd = models.CharField(max_length=20)
    address = models.TextField()
    customer_id = models.CharField(max_length=20)
    pd = models.CharField(max_length=10)
    term = models.IntegerField()
    rate = models.FloatField()
    purpose = models.CharField(max_length=200)
    monthly_payment = models.BigIntegerField()
    dti = models.IntegerField()
    work_yrs = models.CharField(max_length=50)
    bad_debt = models.CharField(max_length=10)
    submitted_date = models.DateField()
    reject_reason = models.TextField(blank=True, null=True)
    request_info = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.app_id} - {self.name}"