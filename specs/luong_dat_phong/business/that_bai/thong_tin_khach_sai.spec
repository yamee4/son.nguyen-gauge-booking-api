# Business - Thông tin khách sai - Đặt phòng thất bại

- 13: thông tin khách sai thì lịch phòng không đổi

## Khi thông tin khách sai thì lịch phòng không đổi

tags: luong_dat_phong, business, that_bai, S3, A2, P3

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-10-01" đến ngày "2028-10-03"
* kiểm tra status bằng "200"
* Ghi lại danh sách phòng đã booking

Bước 2: Tra cứu lịch phòng 1

* Ghi lại danh sách booking hiện có của phòng "1"

Bước 3: Tạo booking với email thiếu ký tự @

* Tạo booking với email thiếu ký tự @ cho phòng "1" từ ngày "2028-10-01" đến ngày "2028-10-03"
* kiểm tra status bằng "400"

Bước 4: Tra cứu lại phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-10-01" đến ngày "2028-10-03"
* kiểm tra status bằng "200"
* Danh sách phòng đã booking giống lần tra cứu trước

Bước 5: Tra cứu lại lịch phòng 1

* Danh sách booking của phòng "1" không thay đổi

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
