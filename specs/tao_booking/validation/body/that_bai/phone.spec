# Validation - Body phone - Tạo booking thất bại

- 60: phone là null
- 61: phone để trống
- 62: phone có 10 số
- 63: phone có 22 số
- 64: phone có 10 số và hai dấu gạch ngang
- 65: phone toàn chữ cái
- 66: phone là số, không có dấu ngoặc kép
- 67: phone là boolean

   |case|$.phone                 |$.fieldErrors                            |$.bookingdates.checkin|$.bookingdates.checkout|
   |----|------------------------|-----------------------------------------|----------------------|-----------------------|
   |60  |null                    |contains "phone"                         |"2027-06-30"          |"2027-07-01"           |
   |61  |""                      |contains "phone"                         |"2027-07-02"          |"2027-07-03"           |
   |62  |"0912345678"            |contains "size must be between 11 and 21"|"2027-07-04"          |"2027-07-05"           |
   |63  |"0123456789012345678901"|contains "size must be between 11 and 21"|"2027-07-10"          |"2027-07-11"           |
   |64  |"0912-345-678"          |                                         |"2027-07-14"          |"2027-07-15"           |
   |65  |"abcdefghijk"           |                                         |"2027-07-16"          |"2027-07-17"           |
   |66  |12345678901             |                                         |"2027-07-18"          |"2027-07-19"           |
   |67  |true                    |                                         |"2027-07-20"          |"2027-07-21"           |

## Khi phone không hợp lệ

tags: tao_booking, validation, body, that_bai, phone, S3, A2, P3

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
   |$.email                |"john@test.com"          |
   |$.phone                |<$.phone>                |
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
