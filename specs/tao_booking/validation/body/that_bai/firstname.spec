# Validation - Body firstname - Tạo booking thất bại


- 39: thiếu firstname
- 40: firstname là null
- 41: firstname để trống
- 42: firstname chỉ có 3 dấu cách
- 43: firstname có 2 ký tự
- 44: firstname có 19 ký tự
- 45: firstname là số
- 46: firstname là boolean
- 47: firstname có 2 chữ cái và dấu cách ở hai đầu
- 48: firstname dài 10.000 ký tự

   |case|$.firstname          |$.fieldErrors                           |$.bookingdates.checkin|$.bookingdates.checkout|
   |----|---------------------|----------------------------------------|----------------------|-----------------------|
   |39  |undefined            |contains "Firstname should not be blank"|"2027-05-07"          |"2027-05-08"           |
   |40  |null                 |contains "Firstname should not be blank"|"2027-05-09"          |"2027-05-10"           |
   |41  |""                   |contains "Firstname should not be blank"|"2027-05-11"          |"2027-05-12"           |
   |42  |"   "                |contains "Firstname should not be blank"|"2027-05-13"          |"2027-05-14"           |
   |43  |"An"                 |contains "size must be between 3 and 18"|"2027-05-15"          |"2027-05-16"           |
   |44  |"Abcdefghijklmnopqrs"|contains "size must be between 3 and 18"|"2027-05-21"          |"2027-05-22"           |
   |45  |12345                |                                        |"2027-05-23"          |"2027-05-24"           |
   |46  |true                 |                                        |"2027-05-25"          |"2027-05-26"           |
   |47  |" Jo "               |contains "size must be between 3 and 18"|"2027-05-27"          |"2027-05-28"           |
   |48  |"{{longText}}"       |contains "size must be between 3 and 18"|"2027-05-29"          |"2027-05-30"           |

## Khi firstname không hợp lệ

tags: tao_booking, validation, body, that_bai, firstname, S3, A2, P3

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

Bước 1: Tạo booking

* Tạo booking với thông tin
   |path                   |value                    |
   |-----------------------|-------------------------|
   |$.roomid               |1                        |
   |$.firstname            |<$.firstname>            |
   |$.lastname             |"Smith"                  |
   |$.depositpaid          |true                     |
   |$.email                |"john@test.com"          |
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
