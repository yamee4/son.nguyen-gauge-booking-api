# Validation - HTTP method - Tạo booking thất bại

tags: tao_booking, validation, http_method, that_bai, S3, A2, P3

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"


## Khi dùng sai HTTP method
Bước 1: Tạo booking

* Tạo booking bằng method "PATCH" với thông tin
   |path                   |value          |
   |-----------------------|---------------|
   |$.roomid               |1              |
   |$.firstname            |"John"         |
   |$.lastname             |"Smith"        |
   |$.depositpaid          |true           |
   |$.email                |"john@test.com"|
   |$.phone                |"012345678901" |
   |$.bookingdates.checkin |"2027-03-10"   |
   |$.bookingdates.checkout|"2027-03-11"   |
* kiểm tra status bằng "405"

Bước 2: Kiểm tra booking không được lưu

* Danh sách booking của phòng "1" không thay đổi

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
