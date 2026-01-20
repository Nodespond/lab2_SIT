from django.db import models

class Country(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = "countries"

    def __str__(self):
        return self.name

class State(models.Model):
    name = models.CharField(max_length=150)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, related_name='states')

    class Meta:
        unique_together = ('name', 'country')
        verbose_name_plural = "states"

    def __str__(self):
        return f"{self.name} ({self.country.name})"

class CustomerSegment(models.Model):
    age_group = models.CharField(max_length=50)
    gender = models.CharField(max_length=1, choices=[('M', 'Male'), ('F', 'Female')])

    class Meta:
        unique_together = ('age_group', 'gender')
        verbose_name_plural = "customer_segments"

    def __str__(self):
        return f"{self.age_group} - {self.gender}"

class Product(models.Model):
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=50)
    subcategory = models.CharField(max_length=100)

    class Meta:
        unique_together = ('name', 'category', 'subcategory')
        verbose_name_plural = "products"

    def __str__(self):
        return f"{self.name} ({self.category} / {self.subcategory})"

class Sale(models.Model):
    sale_date = models.DateField()
    customer_segment = models.ForeignKey(
        CustomerSegment,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='sales'
    )
    state = models.ForeignKey(
        State,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='sales'
    )
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='sales')

    order_quantity = models.PositiveIntegerField()
    unit_cost     = models.DecimalField(max_digits=8, decimal_places=2)
    unit_price    = models.DecimalField(max_digits=8, decimal_places=2)

    cost    = models.DecimalField(max_digits=8, decimal_places=2)
    revenue = models.DecimalField(max_digits=8, decimal_places=2)
    profit  = models.DecimalField(max_digits=8, decimal_places=2)

    class Meta:
        verbose_name_plural = "sales"

    def __str__(self):
        return f"Sale {self.id} — {self.sale_date} — {self.revenue}"