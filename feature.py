FLAGS = {"new_checkout": False}          # 功能旗標：預設關閉


def checkout(cart):
    if FLAGS["new_checkout"]:
        return new_checkout(cart)        # 新寫法：還在開發中
    return old_checkout(cart)            # 舊寫法：目前所有使用者都走這條


def old_checkout(cart):
    return sum(cart)


def new_checkout(cart):
    total = sum(cart)
    return total - 10 if total >= 500 else total   # 新功能：滿 500 折 10 元
