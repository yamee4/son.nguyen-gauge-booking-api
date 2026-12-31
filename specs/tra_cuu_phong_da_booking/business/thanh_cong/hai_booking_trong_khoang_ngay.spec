# Business - Hai booking trong khoảng ngày - Tra cứu phòng không khả dụng thành công

- 29: phòng 1 có hai booking trong khoảng ngày

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi phòng 1 có hai booking trong khoảng ngày

tags: tra_cuu_phong_da_booking, business, thanh_cong, S3, A2, P3

Precondition:

* Phòng "1" đã có booking A từ ngày "2028-06-19" đến ngày "2028-06-21"
* Phòng "1" đã có booking B từ ngày "2028-06-23" đến ngày "2028-06-25"

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-06-19" đến ngày "2028-06-25"
* kiểm tra status bằng "200"
* Phòng 1 chỉ xuất hiện một lần trong danh sách phòng đã booking

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
