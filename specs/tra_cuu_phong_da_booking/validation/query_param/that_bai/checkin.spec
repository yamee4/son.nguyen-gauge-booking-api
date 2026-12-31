# Validation - Query param checkin - Tra cứu phòng không khả dụng thất bại

- 2: thiếu checkin
- 5: checkin để trống
- 7: checkin viết dạng dd/MM/yyyy
- 8: checkin viết thiếu số 0
- 9: checkin là chữ
- 10: checkin có tháng 13
- 11: checkin là ngày 30/02
- 12: checkin là 29/02 của năm không nhuận

   |case|checkin   |checkout  |$text             |
   |----|----------|----------|------------------|
   |2   |undefined |2028-04-03|contains "checkin"|
   |5   |          |2028-04-03|                  |
   |7   |01/04/2028|2028-04-03|                  |
   |8   |2028-4-1  |2028-04-03|                  |
   |9   |abc       |2028-04-03|                  |
   |10  |2028-13-01|2028-04-03|                  |
   |11  |2028-02-30|2028-03-02|                  |
   |12  |2027-02-29|2027-03-02|                  |

## Khi checkin không hợp lệ

tags: tra_cuu_phong_da_booking, validation, query_param, that_bai, checkin, S3, A2, P3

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
