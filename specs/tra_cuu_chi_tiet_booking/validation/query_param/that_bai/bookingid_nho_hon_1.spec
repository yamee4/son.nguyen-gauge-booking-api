# Validation - Query param bookingid nhỏ hơn 1 - Tra cứu chi tiết booking thất bại

- 7: mã booking bằng 0
- 8: mã booking là số âm

   |case|bookingid|status      |
   |----|---------|------------|
   |7   |0        |400 hoặc 404|
   |8   |-1       |400 hoặc 404|

## Khi mã booking nhỏ hơn 1

tags: tra_cuu_chi_tiet_booking, validation, query_param, that_bai, bookingid, S3, A3, P4

Precondition:

* Đăng nhập admin

Bước 1: Tra cứu chi tiết booking

* Tra cứu chi tiết booking có mã <bookingid>
* kiểm tra status bằng <status>
