# Business - Liền kề một booking đã có - Tra cứu phòng không khả dụng thành công

- 27: ngày nhận trùng với ngày khách trước trả phòng
- 28: ngày trả trùng với ngày khách sau nhận phòng

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

   |case|A.checkin |A.checkout|checkin   |checkout  |
   |----|----------|----------|----------|----------|
   |27  |2028-06-02|2028-06-05|2028-06-05|2028-06-07|
   |28  |2028-06-12|2028-06-15|2028-06-10|2028-06-12|

## Khi khoảng ngày liền kề booking đã có

tags: tra_cuu_phong_da_booking, business, thanh_cong, S2, A2, P2

Precondition:

* Phòng "1" đã có booking A từ ngày <A.checkin> đến ngày <A.checkout>

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày <checkin> đến ngày <checkout>
* kiểm tra status bằng "200"
* Phòng 1 không có trong danh sách phòng đã booking

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
