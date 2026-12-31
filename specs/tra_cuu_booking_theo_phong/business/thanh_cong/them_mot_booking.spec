# Business - Thêm một booking - Tra cứu booking theo phòng thành công

- 11: phòng thêm một booking


   |case|$.firstname|$.lastname   |$.bookingdates.checkin|$.bookingdates.checkout|
   |----|-----------|-------------|----------------------|-----------------------|
   |11  |"Nguyễn"   |"Trần Thị Hà"|"2028-08-06"          |"2028-08-08"           |

## Khi phòng thêm một booking

tags: tra_cuu_booking_theo_phong, business, thanh_cong, S2, A3, P3

Precondition:

* Phòng "1" đã có booking A của khách <$.firstname> <$.lastname> từ ngày <$.bookingdates.checkin> đến ngày <$.bookingdates.checkout>
* Đăng nhập admin

Bước 1: Tra cứu booking theo phòng

* Tra cứu booking theo phòng "1"
* kiểm tra status bằng "200"
* Danh sách booking có booking A đúng một lần
* Booking A trong danh sách là của phòng "1", khách <$.firstname> <$.lastname>
* Booking A trong danh sách có ngày nhận phòng <$.bookingdates.checkin> và ngày trả phòng <$.bookingdates.checkout>

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
