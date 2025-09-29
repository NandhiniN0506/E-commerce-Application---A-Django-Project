from django.db import models

class Collection(models.Model):
    title = models.CharField(max_length = 100)
    feature_product = models.ForeignKey('Product',on_delete = models.SET_NULL,null=True,blank=True, related_name = '+')

class Promotion(models.Model):
    description = models.CharField(max_length=200)
    discount = models.DecimalField(max_digits=10, decimal_places=2)


# Create your models here.
class Product(models.Model):
    MEMBERSHIP_CATEGORIES = [
        ('B','BRONZE') , 
        ('S','SILVER'),
        ('G','GOLD'),
        ('P','PLATINUM')
    ]
    title = models.CharField(max_length=100)
    slug = models.SlugField()
    description = models.TextField()
    unit_price  = models.DecimalField(max_digits=10, decimal_places=2)
    inventory = models.IntegerField()
    last_updated = models.DateTimeField(auto_now=True)
    membership = models.CharField(max_length=1, choices=MEMBERSHIP_CATEGORIES , default = 'B')
    collection = models.ForeignKey(Collection, on_delete=models.PROTECT)
    promotions = models.ManyToManyField(Promotion)
    
    def __str__(self):
        return f"{self.title}"
class Order(models.Model):
    PENDING_STATUS = [
        ('P','Pending'),
        ('O','On Hold'),
        ('F','Failed')
    ]

    placed_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=1, choices=PENDING_STATUS, default='P')
    customer = models.ForeignKey('Customer', on_delete=models.PROTECT , related_name='+')

    
class Customer(models.Model):
    MEMBERSHIP_CATEGORIES = [
        ('B', 'BRONZE'),
        ('S', 'SILVER'),
        ('G', 'GOLD')
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, null=True, blank=True)  # <-- changed here
    birth_date = models.DateField(null=True, blank=True)  # blank=True lets Django forms accept empty values
    membership = models.CharField(max_length=1, choices=MEMBERSHIP_CATEGORIES, default='B')

    class Meta():
        db_table = 'store_customers'

class Address(models.Model):
    street = models.CharField(max_length = 100)
    city = models.CharField(max_length = 50)
    zip = models.PositiveBigIntegerField(null=True)
    customer = models.OneToOneField(Customer , on_delete=models.CASCADE , primary_key=True)


class Cart(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

class OrderItem(models.Model):
    orders = models.ForeignKey(Order, on_delete=models.PROTECT)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

