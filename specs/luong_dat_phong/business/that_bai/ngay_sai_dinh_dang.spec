# Business - Ngày sai định dạng - Đặt phòng thất bại

- 17: checkin viết dạng dd/MM/yyyy

   |case|checkin   |checkout  |$.bookingdates.checkin|$.bookingdates.checkout|
   |----|----------|----------|----------------------|-----------------------|
   |17  |04/10/2028|2028-10-06|"04/10/2028"          |"2028-10-06"           |

## Khi ngày sai định dạng ở cả bước tra cứu và bước đặt phòng

tags: luong_dat_phong, business, that_bai, S2, A2, P2

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày <checkin> đến ngày <checkout>
* kiểm tra status bằng "400"

Bước 2: Tạo booking với cùng khoảng ngày

* Tạo booking cho phòng "1" từ ngày <$.bookingdates.checkin> đến ngày <$.bookingdates.checkout>
* kiểm tra status bằng "400"

Bước 3: Kiểm tra booking không được lưu

* Tra cứu lịch đặt của phòng "1"
* kiểm tra status bằng "200"
* Lịch phòng không có booking nào trả phòng ngày <checkout>

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
