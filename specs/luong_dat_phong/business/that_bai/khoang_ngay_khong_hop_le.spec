# Business - Khoảng ngày - Đặt phòng thất bại

- 14: ngày trả trùng ngày nhận
- 15: ngày trả trước ngày nhận

   |case|checkin   |checkout  |
   |----|----------|----------|
   |14  |2028-10-04|2028-10-04|
   |15  |2028-10-06|2028-10-04|

## Khi khoảng ngày không hợp lệ ở cả bước tra cứu và bước đặt phòng

tags: luong_dat_phong, business, that_bai, S2, A2, P2

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày <checkin> đến ngày <checkout>
* kiểm tra status bằng "400"

Bước 2: Tạo booking với cùng khoảng ngày

* Tạo booking cho phòng "1" từ ngày <checkin> đến ngày <checkout>
* kiểm tra status bằng "400"

Bước 3: Kiểm tra booking không được lưu

* Tra cứu lịch đặt của phòng "1"
* kiểm tra status bằng "200"
* Lịch phòng không có booking từ ngày <checkin> đến ngày <checkout>

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
