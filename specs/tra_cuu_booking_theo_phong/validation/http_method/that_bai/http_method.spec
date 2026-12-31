# Validation - HTTP method - Tra cứu booking theo phòng thất bại

- 1: dùng method PATCH

## Khi dùng sai HTTP method

tags: S3, A3, tra_cuu_booking_theo_phong, validation, http_method, that_bai

Precondition:

* Đăng nhập admin

Bước 1: Tra cứu booking theo phòng

* Tra cứu booking theo phòng bằng method "PATCH" với thông tin
   |key   |value|
   |------|-----|
   |roomid|1    |
* kiểm tra status bằng "405"
