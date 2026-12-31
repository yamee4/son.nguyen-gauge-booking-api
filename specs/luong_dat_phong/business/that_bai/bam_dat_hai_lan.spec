# Business - Bấm đặt hai lần - Đặt phòng thất bại

- 10: một khách bấm đặt hai lần liên tiếp

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi một khách bấm đặt hai lần liên tiếp

tags: luong_dat_phong, business, that_bai, S2, A2, P2

Bước 1: Tạo booking

* Tạo booking cho phòng "1" từ ngày "2028-09-22" đến ngày "2028-09-24"
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo

Bước 2: Gửi lại đúng request đó

* Tạo booking cho phòng "1" từ ngày "2028-09-22" đến ngày "2028-09-24"
* kiểm tra status bằng "409"

Bước 3: Tra cứu lịch phòng 1

* Tra cứu lịch đặt của phòng "1"
* kiểm tra status bằng "200"
* Lịch phòng có đúng một booking từ ngày "2028-09-22" đến ngày "2028-09-24"

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
