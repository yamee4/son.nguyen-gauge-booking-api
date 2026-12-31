# Business - Thêm một booking - Tra cứu lịch đặt của phòng thành công

- 9: phòng có thêm một booking

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi phòng có thêm một booking

tags: tra_cuu_lich_dat_phong, business, thanh_cong, S2, A2, P2

Precondition:

* Phòng "1" đã có booking A từ ngày "2028-07-11" đến ngày "2028-07-13"

Bước 1: Tra cứu lịch đặt phòng

* Tra cứu lịch đặt của phòng "1"
* kiểm tra status bằng "200"
* Lịch phòng có đúng một booking từ ngày "2028-07-11" đến ngày "2028-07-13"

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
