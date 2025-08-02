def is_prime(given_number : int) -> bool:
    """
    این تابع تعیین می کند ایا عدد داده شده اول است یا نه
    """
    # تعداد شمارنده ها را در یک متغیر ذخیره می کنیم
    counters = 0
    # تعداد شمارنده ها را حساب میکنیم
    for number in range(1,given_number + 1):
        if given_number % number == 0:
            counters += 1
    # اگر تعداد شمارنده ها برابر 2 بود عدد اول است در غیر این صورت نیست
    if counters == 2:
        return True
    return False
# اطمینان از اینکه تابع مستقیم داخل فایل اجرا شود
if __name__ == "__main__":
    example = 7
    print(is_prime(example))