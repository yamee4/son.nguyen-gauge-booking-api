# Validation - Response danh sách rỗng - Tra cứu phòng không khả dụng thành công

- 20: tất cả phòng còn trống thì response là danh sách rỗng

## Khi tất cả phòng còn trống thì response là danh sách rỗng

tags: tra_cuu_phong_da_booking, validation, response, thanh_cong, S2, A2, P2

Precondition: không phòng nào có booking từ 2035-01-10 đến 2035-01-12

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày "2035-01-10" đến ngày "2035-01-12"
* kiểm tra status bằng "200"
* kiểm tra body response thỏa các điều kiện trong bảng
   |path|type |expression|
   |----|-----|----------|
   |$   |array|[]        |
