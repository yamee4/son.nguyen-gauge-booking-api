# Business - Phòng - Tạo booking thành công


## Khi phòng còn trống và thông tin hợp lệ

tags: tao_booking, business, thanh_cong, S1, A2, P1

Bước 1: Tạo booking

* Tạo booking cho phòng "1" từ ngày "2027-09-09" đến ngày "2027-09-11"
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo
* Lưu ngày của booking vừa tạo
* Lưu phòng của booking vừa tạo
* Booking vừa tạo có mã booking

Bước 2: Kiểm tra booking đã được lưu

* Phòng "1" có booking vừa tạo

Bước 3: Tra cứu lại phòng không khả dụng

* Phòng vừa đặt không khả dụng từ ngày "2027-09-09" đến ngày "2027-09-11"

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
