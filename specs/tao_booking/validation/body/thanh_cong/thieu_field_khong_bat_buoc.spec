# Validation - Body thiếu field không bắt buộc - Tạo booking thành công

- 49: thiếu email
- 59: thiếu phone

Theo doc Postman của CreateBooking, `email` và `phone` là không bắt buộc. `undefined` là không gửi field đó.

   |case|$.email        |$.phone       |$.bookingdates.checkin|$.bookingdates.checkout|
   |----|---------------|--------------|----------------------|-----------------------|
   |49  |undefined      |"012345678901"|"2027-06-04"          |"2027-06-05"           |
   |59  |"john@test.com"|undefined     |"2027-06-28"          |"2027-06-29"           |

## Khi thiếu field không bắt buộc

tags: tao_booking, validation, body, thanh_cong, S2, A2, P2

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

Bước 1: Tạo booking

* Tạo booking với thông tin
   |path                   |value                    |
   |-----------------------|-------------------------|
   |$.roomid               |1                        |
   |$.firstname            |"John"                   |
   |$.lastname             |"Smith"                  |
   |$.depositpaid          |true                     |
   |$.email                |<$.email>                |
   |$.phone                |<$.phone>                |
   |$.bookingdates.checkin |<$.bookingdates.checkin> |
   |$.bookingdates.checkout|<$.bookingdates.checkout>|
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo
* Lưu ngày của booking vừa tạo
* kiểm tra body response thỏa các điều kiện trong bảng
   |path               |type  |expression|
   |-------------------|------|----------|
   |$.booking.firstname|string|"John"    |
   |$.booking.lastname |string|"Smith"   |

Bước 2: Kiểm tra booking đã được lưu

* Phòng "1" có booking vừa tạo

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
