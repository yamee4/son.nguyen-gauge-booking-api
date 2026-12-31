# Business - Chưa đặt cọc - Tra cứu chi tiết booking thành công

- 11: booking chưa đặt cọc

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi booking chưa đặt cọc

tags: tra_cuu_chi_tiet_booking, business, thanh_cong, S2, A3, P3

Precondition:

* Phòng "1" đã có booking A chưa đặt cọc từ ngày "2028-08-02" đến ngày "2028-08-03"
* Đăng nhập admin

Bước 1: Tra cứu chi tiết booking

* Tra cứu chi tiết booking A
* kiểm tra status bằng "200"
* Chi tiết booking cho thấy khách chưa đặt cọc

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
