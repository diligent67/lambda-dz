def make_rating(students):
    new_list = sorted(students, key=lambda item: (-item[1], item[0].lower()))
    return new_list
def main():
    data = [("Борис", 80), ("анна", 95), ("Вера", 80), ("Глеб", 95)]
    res = make_rating(data)
    print(res)
    print(data)
    e = []
    print(make_rating(e))
if __name__ == "__main__":
    main()
