# برای تعامل بهتر با داده از کتابخانه پانداس استفاده میکنیم
import pandas as pd
def analyzing_sales(file : str):
    # اطلاعات فروش را می خوانیم
    sales_data = pd.read_csv(file)
    # کل قیمت فروش رفته
    total_amount = sales_data["price"].sum()
    # میانگین قیمت فروش
    average_sales_amount = sales_data["price"].mean()
    # بیشترین فروش روزانه
    daily_sales = sales_data.groupby("date")["price"].sum()
    max_price = 0
    for price in daily_sales:
        max_price = max(max_price,price)
    print(f"Total amount:  {total_amount}")
    print(f"Average price: {average_sales_amount}")
    print(f"Max price per day: {max_price}")
analyzing_sales("internship\sales.csv")