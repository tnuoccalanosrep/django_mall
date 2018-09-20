import random

def random_str(max_length=15):
    return str(random.random()).split('.')[1][:6]