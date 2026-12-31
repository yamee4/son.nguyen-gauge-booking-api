# Validation - Cấu trúc body - Tạo booking thất bại

## Khi không gửi body

tags: tao_booking, validation, body, that_bai, S3, A2, P3

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

Bước 1: Tạo booking

* khởi tạo request với timeout bằng "30" giây
* với headers
   |key         |value           |
   |------------|----------------|
   |Content-Type|application/json|
* gửi request "POST" đến "https://automationintesting.online/api/booking/"
* kiểm tra status bằng "400"

Bước 2: Kiểm tra booking không được lưu

* Danh sách booking của phòng "1" không thay đổi

## Khi body là object rỗng

tags: tao_booking, validation, body, that_bai, S3, A2, P3

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

Bước 1: Tạo booking

* Tạo booking với thông tin "{}"
* kiểm tra status bằng "400"
* kiểm tra body response thỏa các điều kiện trong bảng
   |path         |type |expression|
   |-------------|-----|----------|
   |$.fieldErrors|array|not empty |

Bước 2: Kiểm tra booking không được lưu

* Danh sách booking của phòng "1" không thay đổi

## Khi body là JSON hỏng, thiếu dấu ngoặc đóng

tags: tao_booking, validation, body, that_bai, S3, A2, P3

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

Bước 1: Tạo booking

* Tạo booking với thông tin <file:data/tao_booking_json_hong.txt>
* kiểm tra status bằng "400"
* kiểm tra body response thỏa các điều kiện trong bảng
   |path |type  |expression              |
   |-----|------|------------------------|
   |$text|string|not contains "Exception"|
   |$text|string|not contains "java."    |
   |$text|string|not contains "org."     |
   |$text|string|not contains "com."     |

Bước 2: Kiểm tra booking không được lưu

* Danh sách booking của phòng "1" không thay đổi

## Khi body là một danh sách

tags: tao_booking, validation, body, that_bai, S3, A2, P3

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

Bước 1: Tạo booking

* Tạo booking với thông tin <file:data/tao_booking_danh_sach.json>
* kiểm tra status bằng "400"

Bước 2: Kiểm tra booking không được lưu

* Danh sách booking của phòng "1" không thay đổi

## Khi body nặng khoảng 1 MB

tags: tao_booking, validation, body, that_bai, S3, A2, P3

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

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
   |$.bookingdates.checkin |"2027-03-24"   |
   |$.bookingdates.checkout|"2027-03-25"   |
   |$.note                 |"{{bigText}}"  |
* kiểm tra status bằng "413 hoặc 400"

Bước 2: Kiểm tra booking không được lưu

* Danh sách booking của phòng "1" không thay đổi

Bước 3: Tạo booking bình thường ngay sau đó

* Tạo booking với thông tin
   |path                   |value          |
   |-----------------------|---------------|
   |$.roomid               |1              |
   |$.firstname            |"John"         |
   |$.lastname             |"Smith"        |
   |$.depositpaid          |true           |
   |$.email                |"john@test.com"|
   |$.phone                |"012345678901" |
   |$.bookingdates.checkin |"2027-12-01"   |
   |$.bookingdates.checkout|"2027-12-02"   |
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo

## Khi firstname, email và phone cùng sai

tags: tao_booking, validation, body, that_bai, S3, A2, P3

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

Bước 1: Tạo booking

* Tạo booking với thông tin
   |path                   |value       |
   |-----------------------|------------|
   |$.roomid               |1           |
   |$.firstname            |"Jo"        |
   |$.lastname             |"Smith"     |
   |$.depositpaid          |true        |
   |$.email                |"abc"       |
   |$.phone                |"123"       |
   |$.bookingdates.checkin |"2027-03-26"|
   |$.bookingdates.checkout|"2027-03-27"|
* kiểm tra status bằng "400"
* kiểm tra body response thỏa các điều kiện trong bảng
   |path         |type |expression                                    |
   |-------------|-----|----------------------------------------------|
   |$.fieldErrors|array|contains "size must be between 3 and 18"      |
   |$.fieldErrors|array|contains "must be a well-formed email address"|
   |$.fieldErrors|array|contains "size must be between 11 and 21"     |

Bước 2: Kiểm tra booking không được lưu

* Danh sách booking của phòng "1" không thay đổi

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
