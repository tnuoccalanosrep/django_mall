import random

def random_str(max_length=15):
    return str(random.random() * 10 ** max_length).split('.')[0] 