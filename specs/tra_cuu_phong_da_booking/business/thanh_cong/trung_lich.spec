# Business - Trùng lịch - Tra cứu phòng không khả dụng thành công

- 22: trùng hoàn toàn
- 23: chồng lên phần đầu
- 24: chồng lên phần cuối
- 25: nằm trong booking đã có
- 26: bao trùm booking đã có

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

   |case|A.checkin |A.checkout|checkin   |checkout  |
   |----|----------|----------|----------|----------|
   |22  |2028-04-13|2028-04-16|2028-04-13|2028-04-16|
   |23  |2028-04-23|2028-04-26|2028-04-22|2028-04-24|
   |24  |2028-05-03|2028-05-06|2028-05-05|2028-05-07|
   |25  |2028-05-13|2028-05-16|2028-05-14|2028-05-15|
   |26  |2028-05-23|2028-05-26|2028-05-22|2028-05-27|

## Khi khoảng ngày trùng với booking đã có

tags: tra_cuu_phong_da_booking, business, thanh_cong, S2, A2, P2

Precondition:

* Phòng "1" đã có booking A từ ngày <A.checkin> đến ngày <A.checkout>

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày <checkin> đến ngày <checkout>
* kiểm tra status bằng "200"
* Phòng 1 có trong danh sách phòng đã booking

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
