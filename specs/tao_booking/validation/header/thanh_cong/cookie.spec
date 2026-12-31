# Validation - Header Cookie - Tạo booking thành công


## Khi gửi token không hợp lệ

tags: tao_booking, validation, header, thanh_cong, S2, A2, P2

API không yêu cầu đăng nhập nên token sai vẫn tạo được booking.

Bước 1: Tạo booking

* Tạo booking bằng token đăng nhập "token=abc123" với thông tin
   |path                   |value          |
   |-----------------------|---------------|
   |$.roomid               |1              |
   |$.firstname            |"John"         |
   |$.lastname             |"Smith"        |
   |$.depositpaid          |true           |
   |$.email                |"john@test.com"|
   |$.phone                |"012345678901" |
   |$.bookingdates.checkin |"2027-03-16"   |
   |$.bookingdates.checkout|"2027-03-17"   |
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo
* Lưu ngày của booking vừa tạo

Bước 2: Kiểm tra booking đã được lưu

* Phòng "1" có booking vừa tạo

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
