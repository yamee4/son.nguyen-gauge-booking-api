# Business - Trùng một đêm - Đặt phòng thất bại

- 11: khoảng ngày trùng 1 đêm với booking đã có

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi khoảng ngày trùng 1 đêm với booking đã có

tags: luong_dat_phong, business, that_bai, S1, A2, P1

Bước 1: Khách trước tạo booking

* Tạo booking cho phòng "1" từ ngày "2028-09-25" đến ngày "2028-09-27"
* kiểm tra status bằng "201"
* Lưu mã của booking A

Bước 2: Khách sau tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-09-26" đến ngày "2028-09-28"
* kiểm tra status bằng "200"
* Phòng 1 có trong danh sách phòng đã booking

Bước 3: Khách sau tạo booking

* Khách Bella tạo booking cho phòng "1" từ ngày "2028-09-26" đến ngày "2028-09-28"
* kiểm tra status bằng "409"

Bước 4: Tra cứu lịch phòng 1

* Tra cứu lịch đặt của phòng "1"
* kiểm tra status bằng "200"
* Lịch phòng có booking từ ngày "2028-09-25" đến ngày "2028-09-27"
* Lịch phòng không có booking từ ngày "2028-09-26" đến ngày "2028-09-28"

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
