def sort_sentence_alphabetic(sentence : str ) -> str:
    """
    این تابع یک جمله را ورودی می گیرد و کلمات ان را به ترتیب حروف الفبا مرتب می کند
    """
    # حروف جمله را جدا می کنیم
    words = sentence.split()
    # حروف جداشده را به ترتیب الفبا مرتب می کنیم
    sorted_words = sorted(words)
    # کلمات مرتب شده را کنار هم میذاریم تا جمله حاصل شود
    sorted_sentence = " ".join(sorted_words)
    return sorted_sentence
# اطمینان از اینکه تابع مستقیم داخل فایل اجرا شود
if __name__ == "__main__":
    example = "machine learning is fun"
    print(sort_sentence_alphabetic(example))