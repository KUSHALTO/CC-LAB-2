from database import get_db

def checkout_logic():
    total = 0
    for e in events:
        total += e[0]
    return total
