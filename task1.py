def clean_names(text):
    text = text.strip()
    if text == "":
        return ""
    words = text.split()
    new_words = (map(lambda x: x.title(), words))
    r = ", ".join(new_words)
    return r
def main():
    test1 = "   аННА   иВАН   МАРИЯ  "
    test2 = "  пЕТР  "
    test3 = ""
    print(clean_names(test1))
    print(clean_names(test2))
    print(clean_names(test3))
if __name__ == "__main__":
        main()
