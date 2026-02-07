from django.db import models

# Create your models here.
class Product(models.Model):
    name=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    quantity=models.IntegerField()
    category=models.CharField(max_length=50)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Sale(models.Model):
    created_at=models.DateTimeField(auto_now_add=True)
    total_amount=models.DecimalField(max_digits=10,decimal_places=2)

    def __str__(self):
        return f"Sale #{self.id}"

class SaleItem(models.Model):
    sale = models.ForeignKey(Sale, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def save(self, *args, **kwargs):
        if self.product.quantity >= self.quantity:
            self.product.quantity -= self.quantity
            self.product.save()
            super().save(*args, **kwargs)

            total = 0
            items = SaleItem.objects.filter(sale=self.sale)
            for item in items:
                total += item.price * item.quantity

            self.sale.total_amount = total
            self.sale.save()
            
        else:
            raise ValueError("Not enough stock available")

    def __str__(self):
        return f"{self.product.name} - {self.quantity}"