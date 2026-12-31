# Validation - Query param roomid - Tra cứu lịch đặt của phòng thất bại

- 2: thiếu roomid
- 3: roomid để trống
- 4: roomid là chữ
- 5: roomid là số thập phân
- 6: roomid bằng 0
- 7: roomid là số âm

   |case|roomid   |$text            |
   |----|---------|-----------------|
   |2   |undefined|contains "roomid"|
   |3   |         |                 |
   |4   |abc      |                 |
   |5   |1.5      |                 |
   |6   |0        |                 |
   |7   |-1       |                 |

## Khi roomid không hợp lệ

tags: tra_cuu_lich_dat_phong, validation, query_param, that_bai, roomid, S3, A2, P3

Bước 1: Tra cứu lịch đặt phòng

* Tra cứu lịch đặt phòng với thông tin
   |key   |value   |
   |------|--------|
   |roomid|<roomid>|
* kiểm tra status bằng "400"
* kiểm tra body response thỏa các điều kiện trong bảng
   |path |type  |expression|
   |-----|------|----------|
   |$text|string|<$text>   |
