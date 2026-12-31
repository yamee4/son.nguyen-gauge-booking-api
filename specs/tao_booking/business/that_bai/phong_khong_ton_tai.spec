# Business - Phòng - Tạo booking thất bại


## Khi phòng không tồn tại

tags: S2, A2, tao_booking, business, that_bai

Precondition:

* Phòng 99999 không tồn tại

Bước 1: Tạo booking

* Tạo booking cho phòng "99999" từ ngày "2027-11-28" đến ngày "2027-11-29"
* kiểm tra status bằng "400 hoặc 404"

Bước 2: Kiểm tra booking không được lưu

* Phòng "99999" không có booking nào

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
