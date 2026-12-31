# Business - Ngày nhận đã qua - Đặt phòng thất bại

- 📅 16: ngày nhận đã qua (nhận hôm qua, trả ngày mai, ngày tự lấy theo máy tính lúc chạy)

   |case |checkin    |checkout    |
   |-----|-----------|------------|
   |📅 16|${:hom_qua}|${:ngay_mai}|

## Khi ngày nhận đã qua ở cả bước tra cứu và bước đặt phòng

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
