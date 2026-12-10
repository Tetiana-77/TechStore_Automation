
import random
import string


def generate_random_email():
    username = "".join(
        random.choices(string.ascii_lowercase, k=8)
    )

    return f"{username}@example.com"


def generate_random_name():
    return "TestUser" + str(
        random.randint(1000, 9999)
    )
