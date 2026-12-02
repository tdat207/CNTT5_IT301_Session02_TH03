# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (3 cách xem) | chọn cách xem (str), số người k (str đổi ra int) | danh sách hành khách, cách 1 có thêm dòng Tổng | k <= 0 hoặc không phải số: Lỗi: Số hành khách phải là số nguyên dương |
| 2 | mã đặt chỗ (str), họ tên (str), hành lý (str) | Đã check-in MÃ ở vị trí i/n | mã sai định dạng, mã trùng, tên trống, kg ngoài 0..40 đều in Lỗi tương ứng và giữ nguyên danh sách |
| 3 (2 cách tìm) | chọn cách tìm (str), mã đặt chỗ (str) | thông tin hành khách hoặc không có MÃ kèm số lần so sánh | mã sai định dạng in Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số |
| 4 | không nhập | Tổng hành lý và số khách vượt 20 kg | danh sách rỗng thì in 0 kg và 0 hành khách |
| Menu chính, menu phụ | số lựa chọn (str) | chạy chức năng tương ứng, chọn 5 thì thoát | menu chính sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. / menu phụ sai: Lựa chọn không hợp lệ. |

## 2. Luồng chương trình

1. Khởi tạo danh sách 6 hành khách mẫu bằng make_passengers().
2. Lặp vô hạn: in menu chính, đọc lựa chọn 1 đến 5.
3. Gọi hàm xử lý từng chức năng (1 xem, 2 check-in, 3 tìm, 4 thống kê), bắt ValueError để in Lỗi mà không dừng chương trình.
4. Chọn 5 thì in câu chào và thoát vòng lặp.

## 3. Số lần so sánh của hai cách tìm

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---|---|
| DN452 | 4 | 4 |
| CA000 | 6 | 3 |
| AA000 | 6 | 1 |
| ZZ999 | 6 | 6 |

Nhận xét và Big-O:
Tìm có dừng sớm có lợi khi mã không tồn tại và nhỏ hơn các mã ở cuối (như CA000, AA000). Khi mã có trong danh sách hoặc lớn hơn mọi mã (như DN452, ZZ999) thì số bước như nhau. Trường hợp xấu nhất cả hai cách đều là O(n).

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

Check-in giữ thứ tự phải tìm vị trí chèn mất tối đa n bước và chèn vào list làm dịch các phần tử phía sau tối đa n bước, nên tổng thời gian là O(n).
Thống kê hành lý chỉ dùng 2 biến tong và vuot để cộng dồn trong 1 vòng lặp, không tạo list phụ nên bộ nhớ phụ là O(1).
