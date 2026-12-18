def parse_item(line):
    code, s1, rest = line.partition("|")
    name, s2, count_text = rest.partition("|")
    if s1 == "" or s2 == "" or "|" in count_text:
        return None
    code = code.strip()
    name = name.strip()
    count_text = count_text.strip()
    if code == "" or name == "" or count_text == "":
        return None
    if count_text.isdigit() == False:
        return None
    count = int(count_text)
    if count <= 0:
        return None
    code = code.upper()
    return (code, name, count)
def main():
    tests = [" bk-12 | Тетрадь | 4 "," pen-1|Ручка|0", "a-3|Ластик|два", "x-2|Папка" ]
    for item in tests:
        res = parse_item(item)
        print(item, "-", res)
if __name__ == "__main__":
    main()
