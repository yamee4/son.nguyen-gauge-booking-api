# Business - Nhiều booking - Tra cứu lịch đặt của phòng thành công

- 10: phòng có ba booking

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi phòng có nhiều booking

tags: tra_cuu_lich_dat_phong, business, thanh_cong, S2, A2, P2

Precondition:

* Phòng "1" đã có booking A từ ngày "2028-07-14" đến ngày "2028-07-15"
* Phòng "1" đã có booking B từ ngày "2028-07-16" đến ngày "2028-07-18"
* Phòng "1" đã có booking C từ ngày "2028-07-19" đến ngày "2028-07-20"

Bước 1: Tra cứu lịch đặt phòng

* Tra cứu lịch đặt của phòng "1"
* kiểm tra status bằng "200"
* Lịch phòng có đúng một booking từ ngày "2028-07-14" đến ngày "2028-07-15"
* Lịch phòng có đúng một booking từ ngày "2028-07-16" đến ngày "2028-07-18"
* Lịch phòng có đúng một booking từ ngày "2028-07-19" đến ngày "2028-07-20"

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
