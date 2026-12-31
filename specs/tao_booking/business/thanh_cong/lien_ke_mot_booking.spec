# Business - Liền kề một booking đã có - Tạo booking thành công

- 108: nhận phòng đúng ngày khách trước trả phòng
- 109: trả phòng đúng ngày khách sau nhận phòng


   |case|A.checkin   |A.checkout  |$.bookingdates.checkin|$.bookingdates.checkout|
   |----|------------|------------|----------------------|-----------------------|
   |108 |"2027-09-25"|"2027-09-28"|"2027-09-28"          |"2027-09-30"           |
   |109 |"2027-10-05"|"2027-10-08"|"2027-10-03"          |"2027-10-05"           |

## Khi đặt vào lịch liền kề booking đã có

tags: tao_booking, business, thanh_cong, S2, A2, P2

Precondition:

* Phòng "1" đã có booking A từ ngày <A.checkin> đến ngày <A.checkout>

Bước 1: Tạo booking

* Tạo booking cho phòng "1" từ ngày <$.bookingdates.checkin> đến ngày <$.bookingdates.checkout>
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo
* Lưu ngày của booking vừa tạo

Bước 2: Kiểm tra lại lịch phòng 1

* Phòng "1" có booking vừa tạo
* Phòng "1" vẫn còn booking A

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
