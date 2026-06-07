from django.db import models


class Plan(models.Model):
    plan_name = models.CharField(max_length=100)
    duration_months = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.plan_name


class Member(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    join_date = models.DateField(auto_now_add=True)
    plan = models.ForeignKey(
        Plan,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.name


class Payment(models.Model):
    member = models.ForeignKey(
        Member,
        on_delete=models.CASCADE
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_date = models.DateField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=20,
        choices=[
            ('Paid', 'Paid'),
            ('Pending', 'Pending')
        ]
    )

    def __str__(self):
        return f"{self.member.name}"