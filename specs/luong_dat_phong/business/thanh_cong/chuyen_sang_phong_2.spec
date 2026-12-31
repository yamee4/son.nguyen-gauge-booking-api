# Business - Chuyển sang phòng khác - Đặt phòng thành công

- 3: phòng 1 đã booking và khách chuyển sang phòng 2

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi phòng 1 đã booking và khách chuyển sang phòng 2

tags: luong_dat_phong, business, thanh_cong, S1, A2, P1

Precondition: phòng 1 và phòng 2 chưa có booking từ 2028-08-24 đến 2028-08-26

Bước 1: Tạo booking phòng 1

* Tạo booking cho phòng "1" từ ngày "2028-08-24" đến ngày "2028-08-26"
* kiểm tra status bằng "201"
* Lưu mã của booking A

Bước 2: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-08-24" đến ngày "2028-08-26"
* kiểm tra status bằng "200"
* Phòng 1 có trong danh sách phòng đã booking
* Phòng 2 không có trong danh sách phòng đã booking

Bước 3: Tạo booking phòng 2

* Tạo booking cho phòng "2" từ ngày "2028-08-24" đến ngày "2028-08-26"
* kiểm tra status bằng "201"
* Lưu mã của booking B

Bước 4: Tra cứu lại phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-08-24" đến ngày "2028-08-26"
* kiểm tra status bằng "200"
* Phòng 1 có trong danh sách phòng đã booking
* Phòng 2 có trong danh sách phòng đã booking

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
