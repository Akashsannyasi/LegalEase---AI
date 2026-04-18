from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    middle_name = models.CharField(max_length=50, blank=True, null=True)
    mobile = models.CharField(max_length=15, blank=True, null=True)
    is_verified = models.BooleanField(default=False)
    docs_used = models.IntegerField(default=0)
    docs_limit = models.IntegerField(default=3)
    otp = models.CharField(max_length=6, blank=True, null=True)

    # Yeh 2 lines zaroori hain — clash fix
    groups = models.ManyToManyField(
        "auth.Group",
        blank=True,
        related_name="accounts_user_set",
        related_query_name="accounts_user",
    )
    user_permissions = models.ManyToManyField(
        "auth.Permission",
        blank=True,
        related_name="accounts_user_set",
        related_query_name="accounts_user",
    )

    def can_analyze(self):
        return self.docs_used < self.docs_limit

    def __str__(self):
        return self.email