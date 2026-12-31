# Validation - HTTP method - Tra cứu lịch đặt của phòng thất bại

- 1: dùng method PATCH

## Khi dùng sai HTTP method

tags: S3, A2, tra_cuu_lich_dat_phong, validation, http_method, that_bai

Bước 1: Tra cứu lịch đặt phòng

* Tra cứu lịch đặt phòng bằng method "PATCH" với thông tin
   |key   |value|
   |------|-----|
   |roomid|1    |
* kiểm tra status bằng "405"
