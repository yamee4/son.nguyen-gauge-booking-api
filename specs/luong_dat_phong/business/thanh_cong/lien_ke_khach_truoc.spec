# Business - Liền kề khách trước - Đặt phòng thành công

- 2: khách sau nhận phòng đúng ngày khách trước trả phòng

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi khách sau nhận phòng đúng ngày khách trước trả phòng

tags: luong_dat_phong, business, thanh_cong, S2, A2, P2

Bước 1: Khách trước tạo booking

* Tạo booking cho phòng "1" từ ngày "2028-08-19" đến ngày "2028-08-21"
* kiểm tra status bằng "201"
* Lưu mã của booking A

Bước 2: Khách sau tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-08-21" đến ngày "2028-08-23"
* kiểm tra status bằng "200"
* Phòng 1 không có trong danh sách phòng đã booking

Bước 3: Khách sau tạo booking

* Khách Bella tạo booking cho phòng "1" từ ngày "2028-08-21" đến ngày "2028-08-23"
* kiểm tra status bằng "201"
* Lưu mã của booking B

Bước 4: Tra cứu lịch phòng 1

* Tra cứu lịch đặt của phòng "1"
* kiểm tra status bằng "200"
* Lịch phòng có booking từ ngày "2028-08-19" đến ngày "2028-08-21"
* Lịch phòng có booking từ ngày "2028-08-21" đến ngày "2028-08-23"

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
