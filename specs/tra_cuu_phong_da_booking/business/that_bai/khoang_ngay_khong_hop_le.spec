# Business - Khoảng ngày - Tra cứu phòng không khả dụng thất bại

- 33: ngày trả bằng ngày nhận
- 34: ngày trả trước ngày nhận

   |case|checkin   |checkout  |
   |----|----------|----------|
   |33  |2028-04-01|2028-04-01|
   |34  |2028-04-03|2028-04-01|

## Khi khoảng ngày không hợp lệ

tags: tra_cuu_phong_da_booking, business, that_bai, S3, A2, P3

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày <checkin> đến ngày <checkout>
* kiểm tra status bằng "400"
