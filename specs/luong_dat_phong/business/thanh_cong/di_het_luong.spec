# Business - Luồng đầy đủ - Đặt phòng thành công

- 1: đi hết luồng từ tra cứu phòng đến tra cứu lại booking

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi đi hết luồng từ tra cứu phòng đến tra cứu lại booking

tags: luong_dat_phong, business, thanh_cong, S1, A1, P0

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-08-16" đến ngày "2028-08-18"
* kiểm tra status bằng "200"
* Phòng 1 không có trong danh sách phòng đã booking

Bước 2: Tra cứu lịch phòng 1

* Tra cứu lịch đặt của phòng "1"
* kiểm tra status bằng "200"
* Lịch phòng không có booking từ ngày "2028-08-16" đến ngày "2028-08-18"

Bước 3: Tạo booking

* Tạo booking cho phòng "1" từ ngày "2028-08-16" đến ngày "2028-08-18"
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo
* Booking vừa tạo có mã booking

Bước 4: Admin tra cứu chi tiết booking

* Đăng nhập admin
* Tra cứu chi tiết booking vừa tạo
* kiểm tra status bằng "200"
* Chi tiết booking là của phòng 1, khách John Smith
* Chi tiết booking có ngày nhận phòng "2028-08-16" và ngày trả phòng "2028-08-18"

Bước 5: Tra cứu lại phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-08-16" đến ngày "2028-08-18"
* kiểm tra status bằng "200"
* Phòng 1 có trong danh sách phòng đã booking

Bước 6: Tra cứu lại lịch phòng 1

* Tra cứu lịch đặt của phòng "1"
* kiểm tra status bằng "200"
* Lịch phòng có booking từ ngày "2028-08-16" đến ngày "2028-08-18"

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
