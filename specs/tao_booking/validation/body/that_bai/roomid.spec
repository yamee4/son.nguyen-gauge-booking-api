# Validation - Body roomid - Tạo booking thất bại

- 23: thiếu roomid
- 24: roomid là null
- 25: roomid để trống
- 26: roomid là chữ
- 27: roomid là số thập phân
- 28: roomid là chuỗi string
- 29: roomid bằng 0
- 30: roomid là số âm

   |case|$.roomid |$.fieldErrors                                |$.bookingdates.checkin|$.bookingdates.checkout|query.roomid|
   |----|---------|---------------------------------------------|----------------------|-----------------------|------------|
   |23  |undefined|contains "roomid"                            |"2027-03-28"          |"2027-03-29"           |0           |
   |24  |null     |contains "roomid"                            |"2027-03-30"          |"2027-03-31"           |0           |
   |25  |""       |                                             |"2027-04-01"          |"2027-04-02"           |0           |
   |26  |"abc"    |                                             |"2027-04-03"          |"2027-04-04"           |1           |
   |27  |1.5      |                                             |"2027-04-05"          |"2027-04-06"           |1           |
   |28  |"1"      |                                             |"2027-04-07"          |"2027-04-08"           |1           |
   |29  |0        |contains "must be greater than or equal to 1"|"2027-04-09"          |"2027-04-10"           |0           |
   |30  |-1       |contains "must be greater than or equal to 1"|"2027-04-11"          |"2027-04-12"           |-1          |

## Khi roomid không hợp lệ

tags: tao_booking, validation, body, that_bai, roomid, S2, A2, P2

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

Precondition: ghi lại bookings hiện có của phòng cần xem lại

* khởi tạo request với timeout bằng "30" giây
* với query params
   |key   |value         |
   |------|--------------|
   |roomid|<query.roomid>|
* gửi request "GET" đến "https://automationintesting.online/api/booking/summary"
* lưu giá trị body "$.bookings" vào ":SC_bookings_phong_xem_lai"
* kiểm tra status bằng "200"

Bước 1: Tạo booking

* Tạo booking với thông tin
   |path                   |value                    |
   |-----------------------|-------------------------|
   |$.roomid               |<$.roomid>               |
   |$.firstname            |"John"                   |
   |$.lastname             |"Smith"                  |
   |$.depositpaid          |true                     |
   |$.email                |"john@test.com"          |
   |$.phone                |"012345678901"           |
   |$.bookingdates.checkin |<$.bookingdates.checkin> |
   |$.bookingdates.checkout|<$.bookingdates.checkout>|
* kiểm tra status bằng "400"
* kiểm tra body response thỏa các điều kiện trong bảng
   |path         |type |expression     |
   |-------------|-----|---------------|
   |$.fieldErrors|array|<$.fieldErrors>|

Bước 2: Kiểm tra booking không được lưu

* Danh sách booking của phòng "1" không thay đổi

* khởi tạo request với timeout bằng "30" giây
* với query params
   |key   |value         |
   |------|--------------|
   |roomid|<query.roomid>|
* gửi request "GET" đến "https://automationintesting.online/api/booking/summary"
* kiểm tra status bằng "200"
* kiểm tra body response thỏa các điều kiện trong bảng
   |path      |type |expression                   |
   |----------|-----|-----------------------------|
   |$.bookings|array|${:SC_bookings_phong_xem_lai}|

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
