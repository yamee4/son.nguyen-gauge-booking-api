# Business - Trùng lịch - Tạo booking thất bại

- 120: trùng hoàn toàn
- 121: chồng lên phần đầu
- 122: chồng lên phần cuối
- 123: nằm trong booking đã có
- 124: bao trùm booking đã có



   |case|A.checkin   |A.checkout  |$.bookingdates.checkin|$.bookingdates.checkout|
   |----|------------|------------|----------------------|-----------------------|
   |120 |"2027-10-30"|"2027-11-02"|"2027-10-30"          |"2027-11-02"           |
   |121 |"2027-11-05"|"2027-11-08"|"2027-11-04"          |"2027-11-06"           |
   |122 |"2027-11-11"|"2027-11-14"|"2027-11-13"          |"2027-11-15"           |
   |123 |"2027-11-17"|"2027-11-20"|"2027-11-18"          |"2027-11-19"           |
   |124 |"2027-11-23"|"2027-11-26"|"2027-11-22"          |"2027-11-27"           |

## Khi khoảng ngày trùng với booking đã có

tags: tao_booking, business, that_bai, S1, A2, P1

Precondition:

* Phòng "1" đã có booking A từ ngày <A.checkin> đến ngày <A.checkout>
* Ghi lại danh sách booking hiện có của phòng "1"

Bước 1: Tạo booking

* Tạo booking cho phòng "1" từ ngày <$.bookingdates.checkin> đến ngày <$.bookingdates.checkout>
* kiểm tra status bằng "409"

Bước 2: Kiểm tra lại lịch phòng 1

* Danh sách booking của phòng "1" không thay đổi
* Phòng "1" vẫn còn booking A

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
