import re

def validate_email(email):
    """
    Validates an email address using a simple regex.
    """
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    if re.match(pattern, email):
        return True
    return False

def login(username, password, email=None):
    """
    Simulates a login process.
    """
    if email and not validate_email(email):
        return {"status": "failure", "message": "Invalid email"}
    
    if username == "admin" and password == "password123":
        return {"status": "success", "user": username}
    return {"status": "failure", "message": "Invalid credentials"}

def logout():
    """
    Simulates a logout process.
    """
    print("User logged out.")
