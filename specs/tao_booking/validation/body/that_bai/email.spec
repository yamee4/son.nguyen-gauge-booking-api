# Validation - Body email - Tạo booking thất bại

- 50: email là null
- 51: email để trống
- 52: email thiếu ký tự @
- 53: email thiếu phần tên trước @
- 54: email thiếu tên miền sau @
- 55: email có hai ký tự @
- 56: email có dấu cách
- 57: email dài hơn 10.000 ký tự
- 58: email là số

   |case|$.email                |$.fieldErrors                                 |$.bookingdates.checkin|$.bookingdates.checkout|
   |----|-----------------------|----------------------------------------------|----------------------|-----------------------|
   |50  |null                   |contains "email"                              |"2027-06-06"          |"2027-06-07"           |
   |51  |""                     |contains "email"                              |"2027-06-08"          |"2027-06-09"           |
   |52  |"john.test.com"        |contains "must be a well-formed email address"|"2027-06-10"          |"2027-06-11"           |
   |53  |"@test.com"            |contains "must be a well-formed email address"|"2027-06-12"          |"2027-06-13"           |
   |54  |"john@"                |contains "must be a well-formed email address"|"2027-06-14"          |"2027-06-15"           |
   |55  |"john@@test.com"       |contains "must be a well-formed email address"|"2027-06-16"          |"2027-06-17"           |
   |56  |"john test@test.com"   |contains "must be a well-formed email address"|"2027-06-18"          |"2027-06-19"           |
   |57  |"{{longText}}@test.com"|contains "must be a well-formed email address"|"2027-06-20"          |"2027-06-21"           |
   |58  |123                    |                                              |"2027-06-22"          |"2027-06-23"           |

## Khi email không hợp lệ

tags: tao_booking, validation, body, that_bai, email, S3, A2, P3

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
   |$.phone                |"012345678901"           |
   |$.bookingdates.checkin |<$.bookingdates.checkin> |
   |$.bookingdates.checkout|<$.bookingdates.checkout>|
* kiểm tra status bằng "400"
* kiểm tra body response thỏa các điều kiện trong bảng
   |path         |type |expression     |
   |-------------|-----|---------------|
   |$.fieldErrors|array|<$.fieldErrors>|

Bước 2: Kiểm tra booking không được lưu

* Danh sách booking của phòng "1" không thay đổi

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
