# Business - Hai khách đặt cùng lúc - Đặt phòng thất bại

- 9: hai khách bấm đặt cùng phòng cùng lúc

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

Nếu API nhận cả hai booking thì case này báo lỗi, teardown vẫn xoá cả hai booking đó.

## Khi hai khách bấm đặt cùng phòng cùng lúc

tags: luong_dat_phong, business, that_bai, S1, A2, P1

Bước 1: Hai khách cùng lúc tạo booking

* Khách John và khách Bella cùng lúc tạo booking cho phòng "1" từ ngày "2028-09-19" đến ngày "2028-09-21"
* Một khách đặt được phòng
* Lưu mã của booking vừa tạo
* Một khách bị từ chối vì phòng đã được đặt

Bước 2: Tra cứu lịch phòng 1

* Tra cứu lịch đặt của phòng "1"
* kiểm tra status bằng "200"
* Lịch phòng có đúng một booking từ ngày "2028-09-19" đến ngày "2028-09-21"

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
