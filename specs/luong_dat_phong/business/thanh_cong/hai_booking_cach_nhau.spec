# Business - Hai booking cách nhau vài ngày - Đặt phòng thành công

- 4: phòng có hai booking cách nhau vài ngày

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi phòng có hai booking cách nhau vài ngày

tags: luong_dat_phong, business, thanh_cong, S2, A2, P2

Bước 1: Tạo booking A

* Tạo booking cho phòng "1" từ ngày "2028-08-27" đến ngày "2028-08-29"
* kiểm tra status bằng "201"
* Lưu mã của booking A

Bước 2: Tạo booking B

* Tạo booking cho phòng "1" từ ngày "2028-09-01" đến ngày "2028-09-03"
* kiểm tra status bằng "201"
* Lưu mã của booking B

Bước 3: Tra cứu lịch phòng 1

* Tra cứu lịch đặt của phòng "1"
* kiểm tra status bằng "200"
* Lịch phòng có booking từ ngày "2028-08-27" đến ngày "2028-08-29"
* Lịch phòng có booking từ ngày "2028-09-01" đến ngày "2028-09-03"

Bước 4: Tra cứu phòng đã booking trong khoảng ngày của booking A

* Tra cứu phòng đã booking từ ngày "2028-08-27" đến ngày "2028-08-29"
* kiểm tra status bằng "200"
* Phòng 1 có trong danh sách phòng đã booking

Bước 5: Tra cứu phòng đã booking trong khoảng trống ở giữa

* Tra cứu phòng đã booking từ ngày "2028-08-29" đến ngày "2028-09-01"
* kiểm tra status bằng "200"
* Phòng 1 không có trong danh sách phòng đã booking

Bước 6: Tra cứu phòng đã booking trong khoảng ngày của booking B

* Tra cứu phòng đã booking từ ngày "2028-09-01" đến ngày "2028-09-03"
* kiểm tra status bằng "200"
* Phòng 1 có trong danh sách phòng đã booking

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
