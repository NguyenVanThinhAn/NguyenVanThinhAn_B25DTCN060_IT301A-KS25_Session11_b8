"""Chương trình menu dòng lệnh công thức khuyến mãi Haravan. Chạy: python main.py"""
from cong_thuc import Shop, money, eval_v1, eval_v2, set_formula, promo_prices, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shop = Shop()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            print(f"Công thức: {shop.formula}")
            for code, name, orig_price, sale_price in promo_prices(shop):
                print(f"{code} | {name} | {money(orig_price)} -> {money(sale_price)}")
        elif choice == "2":
            text = input("Công thức: ")
            try:
                applied = set_formula(shop, text)
                print(f"Đã áp dụng: {applied}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            print("1. Giải pháp 1  2. Giải pháp 2")
            method = input("Chọn giải pháp: ").strip()
            if method not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue
            text = input("Công thức: ")
            raw_price = input("Giá gốc (đồng): ").strip()
            if not raw_price.isdigit():
                print("Lỗi: Giá gốc phải là số nguyên không âm")
                continue
            price = int(raw_price)
            try:
                result = eval_v1(text, price) if method == "1" else eval_v2(text, price)
                print(f"Kết quả: {money(result)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms_1, ms_2 in benchmark(SIZES):
                print(f"{n} | {ms_1:.1f} | {ms_2:.1f}")
        elif choice == "5":
            print("Đã lưu công thức. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
