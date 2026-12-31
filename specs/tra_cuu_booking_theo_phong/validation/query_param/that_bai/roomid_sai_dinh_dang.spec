# Validation - Query param roomid sai định dạng - Tra cứu booking theo phòng thất bại

- 5: roomid để trống
- 6: roomid là chữ
- 7: roomid là số thập phân

   |case|roomid|
   |----|------|
   |5   |      |
   |6   |abc   |
   |7   |1.5   |

## Khi roomid sai định dạng

tags: tra_cuu_booking_theo_phong, validation, query_param, that_bai, roomid, S3, A3, P4

Precondition:

* Đăng nhập admin

Bước 1: Tra cứu booking theo phòng

* Tra cứu booking theo phòng với thông tin
   |key   |value   |
   |------|--------|
   |roomid|<roomid>|
* kiểm tra status bằng "400"
* kiểm tra body response thỏa các điều kiện trong bảng
   |path |type  |expression              |
   |-----|------|------------------------|
   |$text|string|not contains "Exception"|
   |$text|string|not contains "java."    |
   |$text|string|not contains "org."     |
   |$text|string|not contains "com."     |
