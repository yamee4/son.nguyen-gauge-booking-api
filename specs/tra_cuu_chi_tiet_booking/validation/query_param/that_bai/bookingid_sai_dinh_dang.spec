# Validation - Query param bookingid sai định dạng - Tra cứu chi tiết booking thất bại

- 4: mã booking là chữ
- 5: mã booking là số thập phân
- 6: mã booking vượt quá giới hạn số nguyên

   |case|bookingid  |status      |
   |----|-----------|------------|
   |4   |"abc"      |400         |
   |5   |1.5        |400         |
   |6   |99999999999|400 hoặc 404|

## Khi mã booking sai định dạng

tags: tra_cuu_chi_tiet_booking, validation, query_param, that_bai, bookingid, S3, A3, P4

Precondition:

* Đăng nhập admin

Bước 1: Tra cứu chi tiết booking

* Tra cứu chi tiết booking có mã <bookingid>
* kiểm tra status bằng <status>
* kiểm tra body response thỏa các điều kiện trong bảng
   |path |type  |expression              |
   |-----|------|------------------------|
   |$text|string|not contains "Exception"|
   |$text|string|not contains "java."    |
   |$text|string|not contains "org."     |
   |$text|string|not contains "com."     |
