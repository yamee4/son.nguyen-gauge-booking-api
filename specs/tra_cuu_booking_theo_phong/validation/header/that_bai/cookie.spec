# Validation - Header Cookie - Tra cứu booking theo phòng thất bại

- 2: thiếu token
- 3: token không hợp lệ


   |case|Cookie      |A.checkin |A.checkout|
   |----|------------|----------|----------|
   |2   |undefined   |2028-08-08|2028-08-09|
   |3   |token=abc123|2028-08-09|2028-08-10|

## Khi chưa đăng nhập hoặc token không hợp lệ

tags: tra_cuu_booking_theo_phong, validation, header, that_bai, S1, A3, P2

Precondition:

* Phòng "1" đã có booking A từ ngày <A.checkin> đến ngày <A.checkout>

Bước 1: Tra cứu booking theo phòng

* Tra cứu booking theo phòng "1" với headers
   |key   |value   |
   |------|--------|
   |Cookie|<Cookie>|
* kiểm tra status bằng "401 hoặc 403"
* Response không có thông tin khách

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
