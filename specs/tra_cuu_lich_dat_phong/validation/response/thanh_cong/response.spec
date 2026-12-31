# Validation - Response - Tra cứu lịch đặt của phòng thành công

- 8: phòng có booking thì response đúng cấu trúc

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi phòng có booking thì response đúng cấu trúc

tags: tra_cuu_lich_dat_phong, validation, response, thanh_cong, S1, A2, P1

Precondition:

* Phòng "1" đã có booking A từ ngày "2028-07-09" đến ngày "2028-07-10"

Bước 1: Tra cứu lịch đặt phòng

* Tra cứu lịch đặt của phòng "1"
* kiểm tra status bằng "200"
* kiểm tra header "content-type" chứa "application/json"

Hai dòng cuối trong bảng tìm phần tử có ngày không đúng dạng yyyy-MM-dd, kết quả phải rỗng

* kiểm tra body response thỏa các điều kiện trong bảng
   |path                                                                     |type |expression|
   |-------------------------------------------------------------------------|-----|----------|
   |$.bookings                                                               |array|not empty |
   |$.bookings[?(!(@.bookingDates.checkin =~ /[0-9]{4}-[0-9]{2}-[0-9]{2}/))] |array|empty     |
   |$.bookings[?(!(@.bookingDates.checkout =~ /[0-9]{4}-[0-9]{2}-[0-9]{2}/))]|array|empty     |
* Response không có thông tin khách
* Lịch phòng có booking từ ngày "2028-07-09" đến ngày "2028-07-10"

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
