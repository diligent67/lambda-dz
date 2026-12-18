def select_orders(codes):
    valid_codes = list(filter(lambda x: x.strip().upper().startswith("ORD-") and len(x.strip()) == 8 and x.strip()[4:].isdigit(), codes))
    result = []
    for code in valid_codes:
        clean_code = code.strip().upper()
        result.append(clean_code)   
    return result
def main():
    orders = [" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"]
    print(select_orders(orders))
    print(select_orders([]))
if __name__ == "__main__":
    main()
