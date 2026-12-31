# Business - Lịch trống giữa hai booking - Tra cứu phòng không khả dụng thành công

- 30: lịch phòng 1 trống giữa hai booking

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi lịch phòng trống giữa hai booking

tags: tra_cuu_phong_da_booking, business, thanh_cong, S2, A2, P2

Precondition:

* Phòng "1" đã có booking A từ ngày "2028-06-26" đến ngày "2028-06-28"
* Phòng "1" đã có booking B từ ngày "2028-06-30" đến ngày "2028-07-02"

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-06-28" đến ngày "2028-06-30"
* kiểm tra status bằng "200"
* Phòng 1 không có trong danh sách phòng đã booking

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
