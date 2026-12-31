# Validation - HTTP method - Tra cứu chi tiết booking thất bại

- 1: dùng method PATCH

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi dùng sai HTTP method

tags: tra_cuu_chi_tiet_booking, validation, http_method, that_bai, S3, A3, P4

Precondition:

* Phòng "1" đã có booking A từ ngày "2028-07-21" đến ngày "2028-07-22"
* Đăng nhập admin
* Ghi lại thông tin chi tiết của booking A

Bước 1: Tra cứu chi tiết booking

* Tra cứu chi tiết booking A bằng method "PATCH"
* kiểm tra status bằng "405"

Bước 2: Kiểm tra booking không bị thay đổi

* Thông tin chi tiết của booking A không thay đổi

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
