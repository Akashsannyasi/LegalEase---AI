#from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models

Class User(AbstractUser):
    # AbstractUser mein pehle se hai:
    # ✅ username, email, password
    # ✅ first_name, last_name
    # ✅ is_active, is_staff, date_joined

    # Humne extra fields add kiye:
    middle_name = models.CharField(
        max_length=50,
        blank=True,      # Optional field
        null=True
    )
    mobile = models.CharField(
        max_length=15,
        blank=True,
        null=True
    )
    is_verified = models.BooleanField(
        default=False    # Mobile verify hua ya nahi
    )
    docs_used = models.IntegerField(
        default=0        # Kitne docs analyze kiye
    )
    docs_limit = models.IntegerField(
        default=3        # Free plan = 3 docs/month
    )
    otp = models.CharField(
        max_length=6,
        blank=True,
        null=True        # OTP store karne ke liye
    )

    # Yeh function check karta hai limit
    def can_analyze(self):
        return self.docs_used < self.docs_limit

    def __str__(self):
        return self.email