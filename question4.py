def majmo_ghotre_asli(matrix : list) -> int:
    """
    این تابع مجموع درایه های قطر اصلی را بر می گرداند
    """
    # ابعاد ماتریس را ذخیره می کنیم
    matrix_size = len(matrix)
    # مجموع درایه ها
    sum = 0
    # درایه های قطر اصلی رو جمع میزنیم
    for i_index in range(matrix_size):
        sum += matrix[i_index][i_index]
    return sum
# اطمینان از اینکه تابع مستقیم داخل فایل اجرا شود
if __name__ == "__main__":
    example = [[9,8,7],[6,5,4],[3,2,1]]
    print(majmo_ghotre_asli(example))