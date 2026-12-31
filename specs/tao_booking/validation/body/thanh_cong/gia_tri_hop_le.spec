# Validation - Body giá trị hợp lệ - Tạo booking thành công

- 6: lastname có đúng 3 ký tự
- 7: lastname có đúng 30 ký tự
- 8: firstname có đúng 3 ký tự
- 9: firstname có đúng 18 ký tự
- 10: firstname chứa câu lệnh SQL
- 11: lastname chứa đoạn script
- 12: email có dấu + trong phần tên
- 13: email có tên miền ngắn, không có dấu chấm
- 14: phone có đúng 11 số
- 15: phone có đúng 21 số
- 16: phone có dấu + ở đầu và 11 số

   |case|$.firstname         |$.lastname                      |$.email            |$.phone                |$.booking.lastname                                                           |$.bookingdates.checkin|$.bookingdates.checkout|
   |----|--------------------|--------------------------------|-------------------|-----------------------|-----------------------------------------------------------------------------|----------------------|-----------------------|
   |6   |"John"              |"Lee"                           |"john@test.com"    |"012345678901"         |"Lee"                                                                        |"2027-04-23"          |"2027-04-24"           |
   |7   |"John"              |"Abcdefghijklmnopqrstuvwxyzabcd"|"john@test.com"    |"012345678901"         |"Abcdefghijklmnopqrstuvwxyzabcd"                                             |"2027-04-25"          |"2027-04-26"           |
   |8   |"Ann"               |"Smith"                         |"john@test.com"    |"012345678901"         |"Smith"                                                                      |"2027-05-17"          |"2027-05-18"           |
   |9   |"Abcdefghijklmnopqr"|"Smith"                         |"john@test.com"    |"012345678901"         |"Smith"                                                                      |"2027-05-19"          |"2027-05-20"           |
   |10  |"' OR '1'='1"       |"Smith"                         |"john@test.com"    |"012345678901"         |"Smith"                                                                      |"2027-05-31"          |"2027-06-01"           |
   |11  |"John"              |"<script>alert(1)</script>"     |"john@test.com"    |"012345678901"         |one of ["<script>alert(1)</script>", "&lt;script&gt;alert(1)&lt;/script&gt;"]|"2027-06-02"          |"2027-06-03"           |
   |12  |"John"              |"Smith"                         |"john+tag@test.com"|"012345678901"         |"Smith"                                                                      |"2027-06-24"          |"2027-06-25"           |
   |13  |"John"              |"Smith"                         |"a@b"              |"012345678901"         |"Smith"                                                                      |"2027-06-26"          |"2027-06-27"           |
   |14  |"John"              |"Smith"                         |"john@test.com"    |"01234567890"          |"Smith"                                                                      |"2027-07-06"          |"2027-07-07"           |
   |15  |"John"              |"Smith"                         |"john@test.com"    |"012345678901234567890"|"Smith"                                                                      |"2027-07-08"          |"2027-07-09"           |
   |16  |"John"              |"Smith"                         |"john@test.com"    |"+84912345678"         |"Smith"                                                                      |"2027-07-12"          |"2027-07-13"           |

## Khi các field có giá trị hợp lệ

tags: tao_booking, validation, body, thanh_cong, S2, A2, P2

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

Bước 1: Tạo booking

* Tạo booking với thông tin
   |path                   |value                    |
   |-----------------------|-------------------------|
   |$.roomid               |1                        |
   |$.firstname            |<$.firstname>            |
   |$.lastname             |<$.lastname>             |
   |$.depositpaid          |true                     |
   |$.email                |<$.email>                |
   |$.phone                |<$.phone>                |
   |$.bookingdates.checkin |<$.bookingdates.checkin> |
   |$.bookingdates.checkout|<$.bookingdates.checkout>|
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo
* Lưu ngày của booking vừa tạo
* kiểm tra body response thỏa các điều kiện trong bảng
   |path               |type  |expression          |
   |-------------------|------|--------------------|
   |$.booking.firstname|string|<$.firstname>       |
   |$.booking.lastname |string|<$.booking.lastname>|

Bước 2: Kiểm tra booking đã được lưu

* Phòng "1" có booking vừa tạo

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
