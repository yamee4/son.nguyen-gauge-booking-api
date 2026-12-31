# Business - Booking vừa tạo - Tra cứu chi tiết booking thành công

- 10: xem booking vừa tạo

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

   |case|$.firstname|$.lastname|$.bookingdates.checkin|$.bookingdates.checkout|
   |----|-----------|----------|----------------------|-----------------------|
   |10  |"Van Anh"  |"Nguyen"  |"2028-07-30"          |"2028-08-01"           |

## Khi tra cứu booking vừa tạo

tags: tra_cuu_chi_tiet_booking, business, thanh_cong, S2, A3, P3

Precondition:

* Phòng "1" đã có booking A của khách <$.firstname> <$.lastname> từ ngày <$.bookingdates.checkin> đến ngày <$.bookingdates.checkout>
* Đăng nhập admin

Bước 1: Tra cứu chi tiết booking

* Tra cứu chi tiết booking A
* kiểm tra status bằng "200"
* Chi tiết booking có firstname <$.firstname> và lastname <$.lastname>
* Chi tiết booking có ngày nhận phòng <$.bookingdates.checkin> và ngày trả phòng <$.bookingdates.checkout>

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
