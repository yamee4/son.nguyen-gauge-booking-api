# Business - Khách khác đặt trước - Đặt phòng thất bại

- 8: phòng bị khách khác đặt trước trong lúc đang nhập thông tin

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi phòng bị khách khác đặt trước trong lúc đang nhập thông tin

tags: luong_dat_phong, business, that_bai, S1, A2, P1

Bước 1: Khách A tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-09-16" đến ngày "2028-09-18"
* kiểm tra status bằng "200"
* Phòng 1 không có trong danh sách phòng đã booking

Bước 2: Khách B tạo booking

* Khách Bella tạo booking cho phòng "1" từ ngày "2028-09-16" đến ngày "2028-09-18"
* kiểm tra status bằng "201"
* Lưu mã của booking B

Bước 3: Khách A tạo booking

* Tạo booking cho phòng "1" từ ngày "2028-09-16" đến ngày "2028-09-18"
* kiểm tra status bằng "409"

Bước 4: Tra cứu lịch phòng 1

* Tra cứu lịch đặt của phòng "1"
* kiểm tra status bằng "200"
* Lịch phòng có đúng một booking từ ngày "2028-09-16" đến ngày "2028-09-18"

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
