def most_frequent_number(user_input : list) -> int:
    """
    این تابع پرتکرارترین عدد داخل لیست را بر می گرداند
    در صورت برابر بودن تکرار ها اولین عدد از لیست بازگردانده میشود
    """
    # تعداد تکرار ها را در داخل دیکشنری ذخیره میکنیم
    counts = {}
    # در این حلقه اگر تعداد تکرار عدد در دیکشنری موجود باشه یه دونه افزایش میده اگه نباشه مقدارشرو 1 میذاره
    for number in user_input:
        try:
            counts[number] += 1
        except:
            counts[number] = 1
    # ماکسیمم تکرار را داخل متغیر بایستی ذخیره کنیم
    max_counts = 0
    # می گردیم ببینیم کدوم عدد بیشترین تکرار را دارد
    for count in counts.values():
        max_counts = max(max_counts,count)
    # حال می گردیم ببینیم بیشترین تکرار متعلق به کدام عدد است
    for number,count in counts.items():
        if count == max_counts:
            return number
# اطمینان از اینکه تابع مستقیم داخل فایل اجرا شود
if __name__ == "__main__":
    example = [1,2,2,3,3,3,4]
    print(most_frequent_number(example))