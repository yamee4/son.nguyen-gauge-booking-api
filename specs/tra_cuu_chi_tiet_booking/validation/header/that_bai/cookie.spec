# Validation - Header Cookie - Tra cứu chi tiết booking thất bại

- 2: thiếu token
- 3: token không hợp lệ

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

   |case|Cookie      |A.checkin |A.checkout|
   |----|------------|----------|----------|
   |2   |undefined   |2028-07-22|2028-07-23|
   |3   |token=abc123|2028-07-23|2028-07-24|

## Khi chưa đăng nhập hoặc token không hợp lệ

tags: tra_cuu_chi_tiet_booking, validation, header, that_bai, S1, A3, P2

Precondition:

* Phòng "1" đã có booking A từ ngày <A.checkin> đến ngày <A.checkout>

Bước 1: Tra cứu chi tiết booking

* Tra cứu chi tiết booking A với headers
   |key   |value   |
   |------|--------|
   |Cookie|<Cookie>|
* kiểm tra status bằng "401 hoặc 403"
* Response không có thông tin khách

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
