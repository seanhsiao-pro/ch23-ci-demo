def refund(order, reason):
    if order["paid"] <= 0:
        return 0
    if reason == "damaged":
        return order["paid"]
    # 很少走到這裡的錯誤處理路徑
    print("unknown reason: " + reason)   # 打錯字：reasn
    return 0
