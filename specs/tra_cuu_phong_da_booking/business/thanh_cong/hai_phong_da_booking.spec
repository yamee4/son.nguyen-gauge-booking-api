# Business - Hai phòng đã booking - Tra cứu phòng không khả dụng thành công

- 32: phòng 1 và phòng 2 đều đã booking

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi phòng 1 và phòng 2 đều đã booking

tags: tra_cuu_phong_da_booking, business, thanh_cong, S2, A2, P2

Precondition:

* Phòng "1" đã có booking A từ ngày "2028-07-06" đến ngày "2028-07-08"
* Phòng "2" đã có booking B từ ngày "2028-07-06" đến ngày "2028-07-08"

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-07-06" đến ngày "2028-07-08"
* kiểm tra status bằng "200"
* Phòng 1 có trong danh sách phòng đã booking
* Phòng 2 có trong danh sách phòng đã booking

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
