# Business - Booking của khách khác - Tra cứu chi tiết booking thất bại

- 13: chọn booking của khách khác, tạo sẵn booking A, B, C thay cho booking 1, 2, 3 trong tài liệu

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi chọn booking của khách khác mà chưa đăng nhập

tags: tra_cuu_chi_tiet_booking, business, that_bai, S1, A3, P2

Precondition:

* Phòng "1" đã có booking A từ ngày "2028-07-24" đến ngày "2028-07-25"
* Phòng "2" đã có booking B từ ngày "2028-07-24" đến ngày "2028-07-25"
* Phòng "1" đã có booking C từ ngày "2028-07-25" đến ngày "2028-07-26"

Bước 1: Tra cứu booking A

* Khách chưa đăng nhập tra cứu chi tiết booking A
* kiểm tra status bằng "401 hoặc 403"
* Response không có thông tin khách

Bước 2: Tra cứu booking B

* Khách chưa đăng nhập tra cứu chi tiết booking B
* kiểm tra status bằng "401 hoặc 403"
* Response không có thông tin khách

Bước 3: Tra cứu booking C

* Khách chưa đăng nhập tra cứu chi tiết booking C
* kiểm tra status bằng "401 hoặc 403"
* Response không có thông tin khách

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
