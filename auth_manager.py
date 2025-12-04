#   Verifying user credentials

USERS = {
    "student": "pass123",
    "tutor": "banana"
}


def verify_credentials(username, password):
    if username in USERS and USERS[username] == password:
        return True
    return False
