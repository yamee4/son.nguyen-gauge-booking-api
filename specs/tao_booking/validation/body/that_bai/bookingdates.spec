# Validation - Body bookingdates - Tạo booking thất bại

- 73: thiếu bookingdates
- 74: bookingdates là chuỗi thay cho object

   |case|$.bookingdates|$.fieldErrors          |
   |----|--------------|-----------------------|
   |73  |undefined     |contains "bookingdates"|
   |74  |"2027-08-01"  |                       |


tags: tao_booking, validation, body, that_bai, bookingdates, S2, A2, P2

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

## Khi bookingdates không hợp lệ
Bước 1: Tạo booking

* Tạo booking với thông tin
   |path          |value           |
   |--------------|----------------|
   |$.roomid      |1               |
   |$.firstname   |"John"          |
   |$.lastname    |"Smith"         |
   |$.depositpaid |true            |
   |$.email       |"john@test.com" |
   |$.phone       |"012345678901"  |
   |$.bookingdates|<$.bookingdates>|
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
