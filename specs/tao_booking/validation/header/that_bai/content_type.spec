# Validation - Header Content-Type - Tạo booking thất bại



## Khi gửi sai định dạng dữ liệu

tags: tao_booking, validation, header, that_bai, S3, A2, P3

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

Bước 1: Tạo booking

* Tạo booking bằng định dạng dữ liệu "text/plain" với thông tin
   |path                   |value          |
   |-----------------------|---------------|
   |$.roomid               |1              |
   |$.firstname            |"John"         |
   |$.lastname             |"Smith"        |
   |$.depositpaid          |true           |
   |$.email                |"john@test.com"|
   |$.phone                |"012345678901" |
   |$.bookingdates.checkin |"2027-03-12"   |
   |$.bookingdates.checkout|"2027-03-13"   |
* kiểm tra status bằng "415"

Bước 2: Kiểm tra booking không được lưu

* Danh sách booking của phòng "1" không thay đổi

## Khi không khai báo định dạng dữ liệu

tags: tao_booking, validation, header, that_bai, S3, A2, P3

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

Bước 1: Tạo booking

* Tạo booking không khai báo định dạng dữ liệu với thông tin
   |path                   |value          |
   |-----------------------|---------------|
   |$.roomid               |1              |
   |$.firstname            |"John"         |
   |$.lastname             |"Smith"        |
   |$.depositpaid          |true           |
   |$.email                |"john@test.com"|
   |$.phone                |"012345678901" |
   |$.bookingdates.checkin |"2027-03-14"   |
   |$.bookingdates.checkout|"2027-03-15"   |
* kiểm tra status bằng "415"

Bước 2: Kiểm tra booking không được lưu

* Danh sách booking của phòng "1" không thay đổi

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
