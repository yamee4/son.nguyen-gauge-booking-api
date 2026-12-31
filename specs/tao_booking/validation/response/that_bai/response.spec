# Validation - Response - Tạo booking thất bại

tags: tao_booking, validation, response, that_bai, S3, A2, P3

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"


## Khi firstname để trống thì response có đủ cấu trúc lỗi 
Bước 1: Tạo booking

* Tạo booking với thông tin
   |path                   |value          |
   |-----------------------|---------------|
   |$.roomid               |1              |
   |$.firstname            |""             |
   |$.lastname             |"Smith"        |
   |$.depositpaid          |true           |
   |$.email                |"john@test.com"|
   |$.phone                |"012345678901" |
   |$.bookingdates.checkin |"2027-09-07"   |
   |$.bookingdates.checkout|"2027-09-08"   |
* kiểm tra status bằng "400"
* kiểm tra header "content-type" chứa "application/json"
* kiểm tra body response thỏa các điều kiện trong bảng
   |path         |type  |expression              |
   |-------------|------|------------------------|
   |$.errorCode  |number|400                     |
   |$.error      |string|"BAD_REQUEST"           |
   |$.fieldErrors|array |not empty               |
   |$text        |string|not contains "Exception"|
   |$text        |string|not contains "java."    |
   |$text        |string|not contains "org."     |
   |$text        |string|not contains "com."     |

Bước 2: Kiểm tra booking không được lưu

* Danh sách booking của phòng "1" không thay đổi

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
