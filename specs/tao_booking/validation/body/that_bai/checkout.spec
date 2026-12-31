# Validation - Body checkout - Tạo booking thất bại

- 85: thiếu checkout
- 86: checkout là null
- 87: checkout để trống
- 88: checkout viết dạng dd/MM/yyyy
- 89: checkout viết thiếu số 0
- 90: checkout là chữ
- 91: checkout có kèm giờ
- 92: checkout có tháng 13
- 93: checkout là ngày 30/02
- 94: checkout là 29/02 của năm không nhuận

   |case|$.bookingdates.checkin|$.bookingdates.checkout|$.fieldErrors      |
   |----|----------------------|-----------------------|-------------------|
   |85  |"2027-08-17"          |undefined              |contains "checkout"|
   |86  |"2027-08-19"          |null                   |contains "checkout"|
   |87  |"2027-08-21"          |""                     |                   |
   |88  |"2027-08-23"          |"24/08/2027"           |                   |
   |89  |"2027-08-25"          |"2027-8-26"            |                   |
   |90  |"2027-08-27"          |"abc"                  |                   |
   |91  |"2027-08-29"          |"2027-08-30T10:00:00Z" |                   |
   |92  |"2027-08-31"          |"2027-13-01"           |                   |
   |93  |"2027-02-26"          |"2027-02-30"           |                   |
   |94  |"2027-02-24"          |"2027-02-29"           |                   |

## Khi checkout không hợp lệ

tags: tao_booking, validation, body, that_bai, checkout, S2, A2, P2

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
