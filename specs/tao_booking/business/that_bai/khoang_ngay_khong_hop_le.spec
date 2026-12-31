# Business - Khoảng ngày - Tạo booking thất bại

- 116: ngày trả bằng ngày nhận
- 117: ngày trả trước ngày nhận


   |case|$.bookingdates.checkin|$.bookingdates.checkout|
   |----|----------------------|-----------------------|
   |116 |"2027-10-25"          |"2027-10-25"           |
   |117 |"2027-10-28"          |"2027-10-27"           |

## Khi khoảng ngày không hợp lệ

tags: tao_booking, business, that_bai, S2, A2, P2

Precondition:

* Ghi lại danh sách booking hiện có của phòng "1"

Bước 1: Tạo booking

* Tạo booking cho phòng "1" từ ngày <$.bookingdates.checkin> đến ngày <$.bookingdates.checkout>
* kiểm tra status bằng "400"

Bước 2: Kiểm tra booking không được lưu

* Danh sách booking của phòng "1" không thay đổi

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
