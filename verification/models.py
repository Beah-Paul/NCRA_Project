from django.db import models
from django.contrib.auth.models import User

class Citizen(models.Model):
    """
    This model represents the official NCRA Identity Database.
    """
    nin = models.CharField(
        max_length=15, 
        unique=True, 
        verbose_name="National ID Number"
    )
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    dob = models.DateField(verbose_name="Date of Birth")
    photo = models.ImageField(upload_to='citizen_photos/', null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        # This adds the custom permission for the Superadmin to grant to Banks/Telecoms
        permissions = [
            ("can_verify_nin", "Can use NIN Verification Portal"),
        ]
        verbose_name = "Citizen Record"
        verbose_name_plural = "Citizen Records"

    def __str__(self):
        return f"{self.nin} - {self.first_name} {self.last_name}"


class VerificationLog(models.Model):
    """
    This model handles Audit Logging for legal compliance.
    Every time a NIN is queried, it is recorded here.
    """
    verifier = models.ForeignKey(User, on_delete=models.CASCADE)
    nin_queried = models.CharField(max_length=15)
    timestamp = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True)

    class Meta:
        verbose_name = "Audit Log"
        verbose_name_plural = "Audit Logs"
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.verifier.username} verified {self.nin_queried} at {self.timestamp}"