# Validation - Query param roomid - Tra cứu booking theo phòng thành công

- 4: không gửi roomid

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi không gửi roomid

tags: tra_cuu_booking_theo_phong, validation, query_param, thanh_cong, roomid, S3, A3, P4

Precondition:

* Phòng "1" đã có booking A từ ngày "2028-08-10" đến ngày "2028-08-11"
* Phòng "2" đã có booking B từ ngày "2028-08-10" đến ngày "2028-08-11"
* Đăng nhập admin

Bước 1: Tra cứu booking theo phòng

* Tra cứu booking theo phòng với thông tin
   |key   |value    |
   |------|---------|
   |roomid|undefined|
* kiểm tra status bằng "200"
* kiểm tra body response thỏa các điều kiện trong bảng
   |path                |type |expression|
   |--------------------|-----|----------|
   |$.bookings[*].roomid|array|contains 1|
   |$.bookings[*].roomid|array|contains 2|

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
