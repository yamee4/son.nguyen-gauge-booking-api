# Validation - Body lastname - Tạo booking thất bại

- 31: thiếu lastname
- 32: lastname là null
- 33: lastname để trống
- 34: lastname chỉ có 3 dấu cách
- 35: lastname có 2 ký tự
- 36: lastname có 31 ký tự
- 37: lastname là số
- 38: lastname là boolean

   |case|$.lastname                       |$.fieldErrors                           |$.bookingdates.checkin|$.bookingdates.checkout|
   |----|---------------------------------|----------------------------------------|----------------------|-----------------------|
   |31  |undefined                        |contains "Lastname should not be blank" |"2027-04-13"          |"2027-04-14"           |
   |32  |null                             |contains "Lastname should not be blank" |"2027-04-15"          |"2027-04-16"           |
   |33  |""                               |contains "Lastname should not be blank" |"2027-04-17"          |"2027-04-18"           |
   |34  |"   "                            |contains "Lastname should not be blank" |"2027-04-19"          |"2027-04-20"           |
   |35  |"Le"                             |contains "size must be between 3 and 30"|"2027-04-21"          |"2027-04-22"           |
   |36  |"Abcdefghijklmnopqrstuvwxyzabcde"|contains "size must be between 3 and 30"|"2027-04-27"          |"2027-04-28"           |
   |37  |12345                            |                                        |"2027-05-03"          |"2027-05-04"           |
   |38  |true                             |                                        |"2027-05-05"          |"2027-05-06"           |

## Khi lastname không hợp lệ

tags: tao_booking, validation, body, that_bai, lastname, S3, A2, P3

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

Bước 1: Tạo booking

* Tạo booking với thông tin
   |path                   |value                    |
   |-----------------------|-------------------------|
   |$.roomid               |1                        |
   |$.firstname            |"John"                   |
   |$.lastname             |<$.lastname>             |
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
