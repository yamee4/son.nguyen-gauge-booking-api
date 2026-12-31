# Validation - Response - Tra cứu booking theo phòng thành công

- 10: phòng có booking thì response đúng cấu trúc


## Khi phòng có booking thì response đúng cấu trúc

tags: tra_cuu_booking_theo_phong, validation, response, thanh_cong, S2, A3, P3

Precondition:

* Phòng "1" đã có booking A từ ngày "2028-08-04" đến ngày "2028-08-05"
* Đăng nhập admin

Bước 1: Tra cứu booking theo phòng

* Tra cứu booking theo phòng "1"
* kiểm tra status bằng "200"
* kiểm tra header "content-type" chứa "application/json"

Không được có booking nào thiếu field

* kiểm tra body response thỏa các điều kiện trong bảng
   |path                                     |type |expression|
   |-----------------------------------------|-----|----------|
   |$.bookings                               |array|not empty |
   |$.bookings[?(!(@.bookingid))]            |array|empty     |
   |$.bookings[?(!(@.roomid))]               |array|empty     |
   |$.bookings[?(!(@.firstname))]            |array|empty     |
   |$.bookings[?(!(@.lastname))]             |array|empty     |
   |$.bookings[?(!(@.depositpaid))]          |array|empty     |
   |$.bookings[?(!(@.bookingdates.checkin))] |array|empty     |
   |$.bookings[?(!(@.bookingdates.checkout))]|array|empty     |

Kiểm tra có checkin là 2028-08-04

* kiểm tra body response thỏa các điều kiện trong bảng
   |path                                                                            |type |expression          |
   |--------------------------------------------------------------------------------|-----|--------------------|
   |$.bookings[?(@.bookingdates.checkin=='2028-08-04' && @.bookingid > 0)].bookingid|array|[${:SC_bookingid_A}]|
   |$.bookings[?(@.bookingdates.checkin=='2028-08-04')].roomid                      |array|[1]                 |
   |$.bookings[?(@.bookingdates.checkin=='2028-08-04')].firstname                   |array|["John"]            |
   |$.bookings[?(@.bookingdates.checkin=='2028-08-04')].lastname                    |array|["Smith"]           |
   |$.bookings[?(@.bookingdates.checkin=='2028-08-04')].depositpaid                 |array|[true]              |
   |$.bookings[?(@.bookingdates.checkin=='2028-08-04')].bookingdates.checkout       |array|["2028-08-05"]      |

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
