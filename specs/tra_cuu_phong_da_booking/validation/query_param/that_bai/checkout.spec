# Validation - Query param checkout - Tra cứu phòng không khả dụng thất bại

- 3: thiếu checkout
- 6: checkout để trống
- 13: checkout viết dạng dd/MM/yyyy
- 14: checkout viết thiếu số 0
- 15: checkout là chữ
- 16: checkout có tháng 13
- 17: checkout là ngày 30/02
- 18: checkout là 29/02 của năm không nhuận

   |case|checkin   |checkout  |$text              |
   |----|----------|----------|-------------------|
   |3   |2028-04-01|undefined |contains "checkout"|
   |6   |2028-04-01|          |                   |
   |13  |2028-04-01|03/04/2028|                   |
   |14  |2028-04-01|2028-4-3  |                   |
   |15  |2028-04-01|abc       |                   |
   |16  |2028-04-01|2028-13-01|                   |
   |17  |2028-02-27|2028-02-30|                   |
   |18  |2027-02-27|2027-02-29|                   |

## Khi checkout không hợp lệ

tags: tra_cuu_phong_da_booking, validation, query_param, that_bai, checkout, S3, A2, P3

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking với thông tin
   |key     |value     |
   |--------|----------|
   |checkin |<checkin> |
   |checkout|<checkout>|
* kiểm tra status bằng "400"
* kiểm tra body response thỏa các điều kiện trong bảng
   |path |type  |expression|
   |-----|------|----------|
   |$text|string|<$text>   |
