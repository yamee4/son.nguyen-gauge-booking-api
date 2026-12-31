# Validation - Body checkin - Tạo booking thất bại

- 75: thiếu checkin
- 76: checkin là null
- 77: checkin để trống
- 78: checkin viết dạng dd/MM/yyyy
- 79: checkin viết thiếu số 0
- 80: checkin là chữ
- 81: checkin có kèm giờ
- 82: checkin có tháng 13
- 83: checkin là ngày 30/02
- 84: checkin là 29/02 của năm không nhuận

   |case|$.bookingdates.checkin|$.bookingdates.checkout|$.fieldErrors     |
   |----|----------------------|-----------------------|------------------|
   |75  |undefined             |"2027-08-04"           |contains "checkin"|
   |76  |null                  |"2027-08-06"           |contains "checkin"|
   |77  |""                    |"2027-08-08"           |                  |
   |78  |"09/08/2027"          |"2027-08-10"           |                  |
   |79  |"2027-8-11"           |"2027-08-12"           |                  |
   |80  |"abc"                 |"2027-08-14"           |                  |
   |81  |"2027-08-15T10:00:00Z"|"2027-08-16"           |                  |
   |82  |"2027-13-01"          |"2028-01-15"           |                  |
   |83  |"2027-02-30"          |"2027-03-03"           |                  |
   |84  |"2027-02-29"          |"2027-03-05"           |                  |

## Khi checkin không hợp lệ

tags: tao_booking, validation, body, that_bai, checkin, S2, A2, P2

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
