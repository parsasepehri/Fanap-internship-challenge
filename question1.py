def makos_reshte(user_input : str) -> str:
    """
    این تابع معکوس رشته دریافتی را باز می گرداند
    """
    # رشته ورودی گرفته شده را با slicing معکوس میکنیم
    reversed_input = user_input[::-1]
    # رشته معکوس شده را چاپ میکنیم
    return reversed_input
# اطمینان از اینکه تابع مستقیم داخل فایل اجرا شود
if __name__ == "__main__":
    example = "hello"
    print(makos_reshte(example))