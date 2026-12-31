# Validation - Body depositpaid - Tạo booking thất bại

Giá trị trong bảng viết đúng như trong JSON. `undefined` là không gửi field đó. Ô `$.fieldErrors` để trống là tài liệu không yêu cầu kiểm tra message.

- 68: thiếu depositpaid
- 69: depositpaid là null
- 70: depositpaid là chữ
- 71: depositpaid là số

   |case|$.depositpaid|$.fieldErrors                             |$.bookingdates.checkin|$.bookingdates.checkout|
   |----|-------------|------------------------------------------|----------------------|-----------------------|
   |68  |undefined    |contains "Deposit paid should not be null"|"2027-07-22"          |"2027-07-23"           |
   |69  |null         |contains "Deposit paid should not be null"|"2027-07-24"          |"2027-07-25"           |
   |70  |"true"       |                                          |"2027-07-26"          |"2027-07-27"           |
   |71  |1            |                                          |"2027-07-28"          |"2027-07-29"           |
## Khi depositpaid không hợp lệ

tags: tao_booking, validation, body, that_bai, depositpaid, S3, A2, P3

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

Bước 1: Tạo booking

* Tạo booking với thông tin
   |path                   |value                    |
   |-----------------------|-------------------------|
   |$.roomid               |1                        |
   |$.firstname            |"John"                   |
   |$.lastname             |"Smith"                  |
   |$.depositpaid          |<$.depositpaid>          |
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
