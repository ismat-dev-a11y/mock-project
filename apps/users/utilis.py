import random
from django.utils import timezone

def generate_otp(user):
    otp = str(random.randint(100000, 999999))
    user.otp_code = otp
    user.otp_created_at = timezone.now()
    user.save(update_fields=['otp_code', 'otp_created_at'])
    return otp

def otp_is_valid(user, expiry_seconds=10000):
    if not user.otp_created_at:
        return False
    return (timezone.now() - user.otp_created_at).total_seconds() < expiry_seconds
