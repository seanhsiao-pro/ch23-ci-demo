def discount_price(price, is_student):
    if is_student:
        return round(price * 0.8)
    return price
