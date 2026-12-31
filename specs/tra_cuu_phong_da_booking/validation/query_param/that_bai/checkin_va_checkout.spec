# Validation - Query param checkin và checkout - Tra cứu phòng không khả dụng thất bại

- 4: thiếu cả checkin và checkout

## Khi thiếu cả checkin và checkout

tags: tra_cuu_phong_da_booking, validation, query_param, that_bai, checkin, checkout, S3, A2, P3

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking với thông tin
   |key     |value    |
   |--------|---------|
   |checkin |undefined|
   |checkout|undefined|
* kiểm tra status bằng "400"

Response nhắc tới checkin hoặc checkout, cả hai đều có chữ "check"

* kiểm tra body response thỏa các điều kiện trong bảng
   |path |type  |expression      |
   |-----|------|----------------|
   |$text|string|contains "check"|
