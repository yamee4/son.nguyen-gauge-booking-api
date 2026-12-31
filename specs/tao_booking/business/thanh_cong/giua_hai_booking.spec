# Business - Lịch trống giữa hai booking - Tạo booking thành công

Trước khi chạy lại, đổi ngày sang khoảng còn trống. Ngày cũ đã có booking nên API sẽ trả 409.

## Khi đặt vào lịch trống giữa hai booking

tags: tao_booking, business, thanh_cong, S2, A2, P2

Precondition:

* Phòng "1" đã có booking A từ ngày "2027-10-12" đến ngày "2027-10-14"
* Phòng "1" đã có booking B từ ngày "2027-10-16" đến ngày "2027-10-18"

Bước 1: Tạo booking

* Tạo booking cho phòng "1" từ ngày "2027-10-14" đến ngày "2027-10-16"
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo
* Lưu ngày của booking vừa tạo

Bước 2: Kiểm tra lại lịch phòng 1

* Phòng "1" có booking vừa tạo
* Phòng "1" vẫn còn booking A
* Phòng "1" vẫn còn booking B

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
