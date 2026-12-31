# Validation - Response - Tra cứu chi tiết booking thành công

- 9: booking tồn tại thì response trả đủ thông tin

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi booking tồn tại thì response trả đủ thông tin

tags: tra_cuu_chi_tiet_booking, validation, response, thanh_cong, S2, A3, P3

Precondition:

* Phòng "1" đã có booking A từ ngày "2028-07-27" đến ngày "2028-07-29"
* Đăng nhập admin

Bước 1: Tra cứu chi tiết booking

* Tra cứu chi tiết booking A
* kiểm tra status bằng "200"
* kiểm tra header "content-type" chứa "application/json"
* kiểm tra body response thỏa các điều kiện trong bảng
   |path                   |type  |expression        |
   |-----------------------|------|------------------|
   |$.bookingid            |number|${:SC_bookingid_A}|
   |$.roomid               |number|1                 |
   |$.firstname            |string|"John"            |
   |$.lastname             |string|"Smith"           |
   |$.depositpaid          |bool  |true              |
   |$.bookingdates.checkin |string|"2028-07-27"      |
   |$.bookingdates.checkout|string|"2028-07-29"      |
   |$.email                |string|"john@test.com"   |
   |$.phone                |string|"012345678901"    |

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
