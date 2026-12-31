# Validation - Query param roomid nhỏ hơn 1 - Tra cứu booking theo phòng thất bại

- 8: roomid bằng 0
- 9: roomid là số âm

   |case|roomid|
   |----|------|
   |8   |0     |
   |9   |-1    |

## Khi roomid nhỏ hơn 1

tags: tra_cuu_booking_theo_phong, validation, query_param, that_bai, roomid, S3, A3, P4

Precondition:

* Đăng nhập admin

Bước 1: Tra cứu booking theo phòng

* Tra cứu booking theo phòng với thông tin
   |key   |value   |
   |------|--------|
   |roomid|<roomid>|
* kiểm tra status bằng "400 hoặc 200"

Nếu status là 200 thì danh sách booking phải rỗng

* Response không có booking nào
