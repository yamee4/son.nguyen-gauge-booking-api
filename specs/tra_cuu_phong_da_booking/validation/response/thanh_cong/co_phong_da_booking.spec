# Validation - Response có phòng đã booking - Tra cứu phòng không khả dụng thành công

- 19: có phòng đã booking thì response đúng cấu trúc

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi có phòng đã booking thì response đúng cấu trúc

tags: tra_cuu_phong_da_booking, validation, response, thanh_cong, S2, A2, P2

Precondition:

* Phòng "1" đã có booking A từ ngày "2028-04-04" đến ngày "2028-04-06"

Bước 1: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-04-04" đến ngày "2028-04-06"
* kiểm tra status bằng "200"
* kiểm tra header "content-type" chứa "application/json"

Hai dòng cuối trong bảng tìm phần tử có roomid không phải số nguyên, kết quả phải rỗng

* kiểm tra body response thỏa các điều kiện trong bảng
   |path                         |type |expression|
   |-----------------------------|-----|----------|
   |$                            |array|not empty |
   |$[?(!(@.roomid >= 1))]       |array|empty     |
   |$[?(!(@.roomid =~ /[0-9]+/))]|array|empty     |
* Phòng 1 có trong danh sách phòng đã booking

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
