# Validation - HTTP method - Tra cứu phòng không khả dụng thất bại

- 1: dùng method PATCH

## Khi dùng sai HTTP method

tags: tra_cuu_phong_da_booking, validation, http_method, that_bai, S3, A2, P3

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking bằng method "PATCH" với thông tin
   |key     |value     |
   |--------|----------|
   |checkin |2028-04-01|
   |checkout|2028-04-03|
* kiểm tra status bằng "405"
