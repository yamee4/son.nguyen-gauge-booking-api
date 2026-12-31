# Business - Chưa đặt cọc - Tra cứu booking theo phòng thành công

- 14: booking chưa đặt cọc

## Khi booking chưa đặt cọc

tags: tra_cuu_booking_theo_phong, business, thanh_cong, S2, A3, P3

Precondition:

* Phòng "1" đã có booking A chưa đặt cọc từ ngày "2028-08-12" đến ngày "2028-08-13"
* Đăng nhập admin

Bước 1: Tra cứu booking theo phòng

* Tra cứu booking theo phòng "1"
* kiểm tra status bằng "200"
* Booking A trong danh sách chưa đặt cọc

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
