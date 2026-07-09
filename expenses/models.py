from django.db import models

# Create your models here.

class User_Info(models.Model):
    username = models.CharField(max_length=20)
    password = models.CharField(max_length=20)
    email = models.CharField(max_length=50)
    mobile_no = models.CharField(max_length=20)
    
    class Meta:
        db_table = 'user_info'
        
class Category(models.Model):
    user = models.ForeignKey(User_Info, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    icon = models.CharField(max_length=50, blank=True)
    
    class Meta:
        db_table = 'category'
        
class Transaction(models.Model):
    TYPE = (
        ('Income', 'income'),
        ('Expense', 'expense')
    )
    
    user = models.ForeignKey(User_Info, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    transaction_type = models.CharField(max_length=50, choices=TYPE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'transaction'
        
