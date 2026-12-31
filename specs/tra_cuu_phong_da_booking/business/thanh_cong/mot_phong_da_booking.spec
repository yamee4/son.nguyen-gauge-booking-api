# Business - Một phòng đã booking - Tra cứu phòng không khả dụng thành công

- 31: phòng 1 đã booking và phòng 2 còn trống

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi phòng 1 đã booking và phòng 2 còn trống

tags: tra_cuu_phong_da_booking, business, thanh_cong, S2, A2, P2

Precondition: phòng 2 chưa có booking từ 2028-07-03 đến 2028-07-05

* Phòng "1" đã có booking A từ ngày "2028-07-03" đến ngày "2028-07-05"

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-07-03" đến ngày "2028-07-05"
* kiểm tra status bằng "200"
* Phòng 1 có trong danh sách phòng đã booking
* Phòng 2 không có trong danh sách phòng đã booking

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
