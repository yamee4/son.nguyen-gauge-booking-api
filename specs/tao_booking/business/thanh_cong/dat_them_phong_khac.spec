# Business - Đặt thêm phòng khác - Tạo booking thành công

## Khi một khách đặt thêm phòng khác cùng khoảng ngày

tags: tao_booking, business, thanh_cong, S2, A2, P2

Precondition:

* Phòng "1" đã có booking A từ ngày "2027-10-22" đến ngày "2027-10-24"

Bước 1: Tạo booking

* Tạo booking cho phòng "2" từ ngày "2027-10-22" đến ngày "2027-10-24"
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo
* Lưu ngày của booking vừa tạo

Bước 2: Kiểm tra booking phòng 2 đã được lưu

* Phòng "2" có booking vừa tạo

Bước 3: Kiểm tra booking phòng 1 vẫn còn

* Phòng "1" vẫn còn booking A

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
