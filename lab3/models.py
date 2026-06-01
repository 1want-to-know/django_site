from django.db import models


class Category(models.Model):
    categ = models.CharField(max_length=100)

    def __str__(self):
        return self.categ
class Laptop(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='laptops')
    descriptLaptop = models.TextField()
    characterLaptop = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class People(models.Model):
    nickname = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    descriptUser = models.TextField(default="No description")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nickname
    
class Delivery(models.Model):
    laptop = models.ForeignKey(Laptop, on_delete=models.CASCADE)
    people = models.ForeignKey(People, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.people} > {self.laptop}"


class Rating(models.Model):
    laptop = models.ForeignKey(Laptop, on_delete=models.CASCADE, related_name='ratings')
    score = models.PositiveSmallIntegerField()
    session_key = models.CharField(max_length=40)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['laptop', 'session_key']

    def __str__(self):
        return f"{self.laptop.name}: {self.score}"


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email