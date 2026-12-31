# Business - Phòng - Tra cứu booking theo phòng thất bại

- 16: phòng không tồn tại

## Khi phòng không tồn tại

tags: tra_cuu_booking_theo_phong, business, that_bai, S3, A3, P4

Precondition:

* Phòng 99999 không tồn tại
* Đăng nhập admin

Bước 1: Tra cứu booking theo phòng

* Tra cứu booking theo phòng "99999"
* kiểm tra status bằng "404 hoặc 200"

Nếu status là 200 thì danh sách booking phải rỗng

* Response không có booking nào
