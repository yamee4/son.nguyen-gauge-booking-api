# Business - Tên khách - Tạo booking thành công

- 105: họ và tên có dấu tiếng Việt
- 106: lastname có dấu nháy đơn
- 107: firstname có dấu gạch nối


   |case|$.firstname |$.lastname   |$.bookingdates.checkin|$.bookingdates.checkout|
   |----|------------|-------------|----------------------|-----------------------|
   |105 |"Nguyễn"    |"Trần Thị Hà"|"2027-09-16"          |"2027-09-17"           |
   |106 |"John"      |"O'Neil"     |"2027-09-18"          |"2027-09-19"           |
   |107 |"Anne-Marie"|"Smith"      |"2027-09-20"          |"2027-09-21"           |

## Khi tên khách có ký tự đặc biệt
tags: tao_booking, business, thanh_cong, S2, A2, P2

Bước 1: Tạo booking

* Tạo booking với thông tin
   |path                   |value                    |
   |-----------------------|-------------------------|
   |$.roomid               |1                        |
   |$.firstname            |<$.firstname>            |
   |$.lastname             |<$.lastname>             |
   |$.depositpaid          |true                     |
   |$.email                |"john@test.com"          |
   |$.phone                |"012345678901"           |
   |$.bookingdates.checkin |<$.bookingdates.checkin> |
   |$.bookingdates.checkout|<$.bookingdates.checkout>|
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo
* Lưu ngày của booking vừa tạo
* Booking vừa tạo có firstname <$.firstname> và lastname <$.lastname>

Bước 2: Kiểm tra booking đã được lưu

* Phòng "1" có booking vừa tạo

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
