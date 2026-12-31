# Business - Khoảng ngày - Tạo booking thành công

- 100: đúng 1 đêm
- 101: qua cuối tháng
- 102: qua cuối năm
- 103: đi qua 29/02 của năm nhuận
- 104: nhận phòng đúng ngày 29/02
- 📅 113: ngày nhận là hôm nay (ngày tự lấy theo máy tính lúc chạy)
- 114: 1.000 đêm liên tiếp, dùng phòng 3 vì phòng sẽ kín gần 3 năm
- 115: ngày nhận rất xa



   |case  |$.roomid|$.bookingdates.checkin|$.bookingdates.checkout|
   |------|--------|----------------------|-----------------------|
   |100   |1       |"2027-09-14"          |"2027-09-15"           |
   |101   |1       |"2027-04-29"          |"2027-05-02"           |
   |102   |1       |"2027-12-30"          |"2028-01-02"           |
   |103   |1       |"2028-02-28"          |"2028-03-01"           |
   |104   |2       |"2028-02-29"          |"2028-03-02"           |
   |113   |2       |"${:hom_nay}"         |"${:ngay_mai}"         |
   |114   |3       |"2030-01-01"          |"2032-09-27"           |
   |115   |1       |"2099-01-01"          |"2099-01-03"           |

## Khi khoảng ngày hợp lệ

tags: tao_booking, business, thanh_cong, S1, A2, P1

Bước 1: Tạo booking

* Tạo booking cho phòng <$.roomid> từ ngày <$.bookingdates.checkin> đến ngày <$.bookingdates.checkout>
* kiểm tra status bằng "201"
* Lưu mã của booking vừa tạo
* Lưu ngày của booking vừa tạo
* Booking vừa tạo có ngày nhận phòng <$.bookingdates.checkin> và ngày trả phòng <$.bookingdates.checkout>

Bước 2: Kiểm tra booking đã được lưu

* Phòng <$.roomid> có booking vừa tạo

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
