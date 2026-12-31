# Business - Phòng chưa có booking - Tra cứu booking theo phòng thành công

- 13: phòng chưa có booking nào

## Khi phòng chưa có booking nào

tags: tra_cuu_booking_theo_phong, business, thanh_cong, S3, A3, P4

Precondition: phòng 3 chưa có booking nào. Nếu phòng 3 đã có booking thì đổi sang phòng khác còn trống lịch.

* Phòng 3 tồn tại
* Phòng "3" không có booking nào
* Đăng nhập admin

Bước 1: Tra cứu booking theo phòng

* Tra cứu booking theo phòng "3"
* kiểm tra status bằng "200"
* Danh sách booking là danh sách rỗng
