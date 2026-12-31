# Validation - Response - Tạo booking thành công

Trước khi chạy lại, đổi ngày sang khoảng còn trống. Ngày cũ đã có booking nên API sẽ trả 409.

## Khi thông tin hợp lệ thì response trả đủ thông tin

tags: tao_booking, validation, response, thanh_cong, S2, A2, P2

Bước 1: Tạo booking

* Tạo booking với thông tin
   |path                   |value          |
   |-----------------------|---------------|
   |$.roomid               |1              |
   |$.firstname            |"John"         |
   |$.lastname             |"Smith"        |
   |$.depositpaid          |true           |
   |$.email                |"john@test.com"|
   |$.phone                |"012345678901" |
   |$.bookingdates.checkin |"2027-09-02"   |
   |$.bookingdates.checkout|"2027-09-04"   |
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo
* kiểm tra header "content-type" chứa "application/json"
* kiểm tra body response thỏa các điều kiện trong bảng
   |path                           |type  |expression     |
   |-------------------------------|------|---------------|
   |$.bookingid                    |number|> 0            |
   |$.booking.roomid               |number|1              |
   |$.booking.firstname            |string|"John"         |
   |$.booking.lastname             |string|"Smith"        |
   |$.booking.depositpaid          |bool  |true           |
   |$.booking.bookingdates.checkin |string|"2027-09-02"   |
   |$.booking.bookingdates.checkout|string|"2027-09-04"   |
   |$.booking.email                |string|"john@test.com"|
   |$.booking.phone                |string|"012345678901" |

## Khi depositpaid là false thì response giữ đúng giá trị

tags: tao_booking, validation, response, thanh_cong, S2, A2, P2

Bước 1: Tạo booking

* Tạo booking với thông tin
   |path                   |value          |
   |-----------------------|---------------|
   |$.roomid               |1              |
   |$.firstname            |"John"         |
   |$.lastname             |"Smith"        |
   |$.depositpaid          |false          |
   |$.email                |"john@test.com"|
   |$.phone                |"012345678901" |
   |$.bookingdates.checkin |"2027-09-05"   |
   |$.bookingdates.checkout|"2027-09-06"   |
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo
* Lưu ngày của booking vừa tạo
* kiểm tra body response thỏa các điều kiện trong bảng
   |path                 |type|expression|
   |---------------------|----|----------|
   |$.booking.depositpaid|bool|false     |

Bước 2: Kiểm tra booking đã được lưu

* Phòng "1" có booking vừa tạo

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
