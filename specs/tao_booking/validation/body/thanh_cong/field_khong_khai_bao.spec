# Validation - Body field không khai báo - Tạo booking thành công

tags: tao_booking, validation, body, thanh_cong, S3, A2, P3

## Khi body có thêm field không khai báo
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
   |$.bookingdates.checkin |"2027-03-22"   |
   |$.bookingdates.checkout|"2027-03-23"   |
   |$.vip                  |true           |
   |$.price                |0              |
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo
* Lưu ngày của booking vừa tạo
* kiểm tra body response thỏa các điều kiện trong bảng
   |path           |type  |expression|
   |---------------|------|----------|
   |$.booking.vip  |bool  |not exist |
   |$.booking.price|number|not exist |

Bước 2: Kiểm tra booking đã được lưu

* Phòng "1" có booking vừa tạo

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
