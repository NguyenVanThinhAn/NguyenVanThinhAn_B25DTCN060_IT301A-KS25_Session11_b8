# Phân tích và thiết kế: công thức khuyến mãi Haravan

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giá khuyến mãi | Không có | Dòng Công thức: <công_thức> và từng dòng <mã> \| <tên> \| <giá gốc> -> <giá KM> | Không có (luôn dùng công thức hợp lệ đang lưu) |
| 2. Đổi công thức | Chuỗi công thức (String) | Đã áp dụng: <công_thức_đã_chuẩn_hóa> | Phần lạ/trống/sai cú pháp: Lỗi: Biểu thức không hợp lệ; chia 0: Lỗi: Không chia được cho 0; giá âm: Lỗi: Giá sau khuyến mãi của <mã> bị âm (giữ công thức cũ) |
| 3. Thử công thức với một giá | Chọn giải pháp 1 hoặc 2 (String), công thức (String), giá gốc (String số nguyên không âm) | Kết quả: <tiền>đ | Chọn giải pháp sai: Lựa chọn không hợp lệ.; giá gốc sai: Lỗi: Giá gốc phải là số nguyên không âm; lỗi biểu thức/chia 0 in Lỗi: <thông báo> |
| 4. Đo so sánh hai giải pháp | Không có | Bảng n \| giải pháp 1 (ms) \| giải pháp 2 (ms) với n = 1000, 2000, 4000 | Không có |
| 5. Thoát | Không có | Đã lưu công thức. Tạm biệt! | Lựa chọn menu chính ngoài 1-5 in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo shop = Shop() (3 sản phẩm mẫu, công thức ban đầu gia).
2. Vào vòng lặp while True, gọi show_menu() và đọc lựa chọn 1-5:
- 1. Xem giá khuyến mãi -> in Công thức: <shop.formula> -> duyệt promo_prices(shop) in từng sản phẩm.
- 2. Đổi công thức -> nhập chuỗi -> gọi set_formula(shop, text) trong try/except ValueError -> in Đã áp dụng: <công thức> hoặc Lỗi: <thông báo>.
- 3. Thử công thức với một giá -> chọn 1 hoặc 2 (khác in Lựa chọn không hợp lệ.) -> nhập công thức và giá gốc -> kiểm tra giá gốc là số nguyên không âm -> gọi eval_v1 hoặc eval_v2 trong try/except ValueError -> in Kết quả: <tiền> hoặc Lỗi: <thông báo>.
- 4. Đo so sánh hai giải pháp -> gọi benchmark(SIZES) -> in bảng ms theo từng n.
- 5. Thoát -> in Đã lưu công thức. Tạm biệt! -> break dừng vòng lặp.
- Lựa chọn khác 1-5 -> in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

## 3. Hai giải pháp

### Giải pháp 1
- Ý tưởng: Tách công thức bằng to_tokens(text, price); khi độ dài list tokens còn lớn hơn 1, duyệt từ trái sang phải tìm toán tử đầu tiên, tính với hai số đứng ngay trước nó bằng apply() rồi ghép thành list mới cho lượt sau.
- Chạy tay trên gia 3 + 2 * 1 - 4 / với gia = 1.000:
  - Ban đầu: [1000, 3, +, 2, *, 1, -, 4, /]
  - Bước 1: thấy + tại chỉ số 2 -> tính 1000 + 3 = 1003 -> [1003, 2, *, 1, -, 4, /]
  - Bước 2: thấy * tại chỉ số 2 -> tính 1003 * 2 = 2006 -> [2006, 1, -, 4, /]
  - Bước 3: thấy - tại chỉ số 2 -> tính 2006 - 1 = 2005 -> [2005, 4, /]
  - Bước 4: thấy / tại chỉ số 2 -> tính 2005 // 4 = 501 -> [501] -> trả về 501.
- Mã giả:
  tokens = to_tokens(text, price)
  khi len(tokens) > 1:
    tìm chỉ số op_index của toán tử đầu tiên; nếu không thấy hoặc op_index < 2 thì báo ValueError(INVALID)
    val = apply(tokens[op_index], tokens[op_index - 2], tokens[op_index - 1])
    tokens = tokens[:op_index - 2] + [val] + tokens[op_index + 1:]
  nếu tokens[0] là toán tử thì báo ValueError(INVALID), ngược lại trả về tokens[0]
- Số phần tử bị duyệt, chép theo số phần n của công thức: Mỗi lượt rút gọn bớt 2 phần tử nhưng phải tạo lại và chép khoảng n, n-2, n-4, ... phần tử -> tổng số phần tử bị duyệt/chép khoảng n^2 / 4, độ phức tạp O(n^2).

### Giải pháp 2
- Ý tưởng: Tách công thức bằng to_tokens(text, price) và dùng một ngăn xếp (stack = []). Duyệt mỗi phần tử đúng một lần từ trái sang phải: gặp số thì push vào stack, gặp toán tử thì pop hai số trên đỉnh stack (số thứ hai pop trước, số thứ nhất pop sau) để tính bằng apply() rồi push kết quả lại vào stack; cuối cùng stack phải còn đúng 1 phần tử.
- Chạy tay trên gia 3 + 2 * 1 - 4 / với gia = 1.000:
  - 1000 -> stack = [1000]
  - 3 -> stack = [1000, 3]
  - + -> pop 3 và 1000, push 1003 -> stack = [1003]
  - 2 -> stack = [1003, 2]
  - * -> pop 2 và 1003, push 2006 -> stack = [2006]
  - 1 -> stack = [2006, 1]
  - - -> pop 1 và 2006, push 2005 -> stack = [2005]
  - 4 -> stack = [2005, 4]
  - / -> pop 4 và 2005, push 501 -> stack = [501] -> trả về 501.
- Mã giả:
  tokens = to_tokens(text, price); stack = []
  với mỗi token trong tokens:
    nếu token trong OPS:
      nếu len(stack) < 2 thì báo ValueError(INVALID)
      second_num = stack.pop(); first_num = stack.pop()
      stack.append(apply(token, first_num, second_num))
    ngược lại: stack.append(token)
  nếu len(stack) != 1 thì báo ValueError(INVALID); trả về stack[0]
- Số phần tử bị duyệt, chép theo số phần n của công thức: Mỗi phần tử chỉ bị duyệt 1 lần, đẩy vào stack tối đa 1 lần và lấy ra tối đa 1 lần -> tổng thao tác tỉ lệ thuận với n, độ phức tạp O(n).

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n^2) (54.53 ms ở n = 4.000) | O(n) (1.93 ms ở n = 4.000) |
| Bộ nhớ phụ | O(n) (tạo nhiều list trung gian khi cắt ghép) | O(n) (1 list tokens và 1 stack) |
| Độ dễ đọc | Dễ hình dung kiểu rút gọn biểu thức từng bước | Rất gọn gàng, chuẩn thuật toán dùng stack |
| Dễ bảo trì | Phải quản lý chỉ số cắt ghép dễ sai khi sửa | Tách rõ từng token, kiểm tra lỗi thiếu/thừa toán hạng đơn giản |
| Phù hợp công thức dài | Không phù hợp (tăng bậc hai khi n gấp đôi: 4.40 -> 14.62 -> 54.53 ms) | Rất phù hợp (tính 200.001 phần dưới 1 giây) |

Phiên bản Python, máy đo: Python 3.14.5, macOS (Darwin x86_64).

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 4.40 | 0.48 |
| 2.000 | 14.62 | 0.97 |
| 4.000 | 54.53 | 1.93 |

Lựa chọn và lý do: Chọn Giải pháp 2 (stack) vì đạt độ phức tạp thời gian O(n), thời gian chạy tăng tuyến tính khi n gấp đôi (0.48 -> 0.97 -> 1.93 ms), nhanh hơn gần 30 lần ở n = 4.000 và đáp ứng yêu cầu tính công thức 200.001 phần trong vòng 1 giây mà vẫn cho kết quả và thông báo lỗi giống hệt Giải pháp 1.
