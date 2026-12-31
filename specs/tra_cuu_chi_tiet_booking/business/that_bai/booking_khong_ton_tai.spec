# Business - Booking không tồn tại - Tra cứu chi tiết booking thất bại

- 12: booking không tồn tại

## Khi booking không tồn tại

tags: tra_cuu_chi_tiet_booking, business, that_bai, S3, A3, P4

Precondition:

* Đăng nhập admin
* Phòng "1" không có booking mã 99999
* Phòng "2" không có booking mã 99999
* Phòng "3" không có booking mã 99999

Bước 1: Tra cứu chi tiết booking

* Tra cứu chi tiết booking có mã "99999"
* kiểm tra status bằng "404"
