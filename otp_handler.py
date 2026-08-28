import random
import time

otp_storage = {}

def generate_otp(email):
    """Generates a 6-digit OTP and stores it temporarily."""
    otp = str(random.randint(100000, 999999))
    otp_storage[email] = {"otp": otp, "timestamp": time.time()}
    return otp

def verify_otp(email, user_otp):
    """Verifies the OTP within a 5-minute window."""
    if email not in otp_storage:
        return "OTP not requested"

    stored_otp_data = otp_storage[email]
    if time.time() - stored_otp_data["timestamp"] > 300:
        return "OTP expired"

    if stored_otp_data["otp"] == user_otp:
        del otp_storage[email]
        return "OTP verified"
    
    return "Invalid OTP"