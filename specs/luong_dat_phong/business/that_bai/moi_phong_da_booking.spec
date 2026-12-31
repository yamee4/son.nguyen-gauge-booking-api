# Business - Mọi phòng đã booking - Đặt phòng thất bại

- 12: mọi phòng đã booking trong khoảng ngày

Trước khi chạy lại, đổi ngày sang khoảng còn trống nếu ngày cũ vẫn còn booking. API tạo booking sẽ trả 409.

## Khi mọi phòng đã booking trong khoảng ngày

tags: luong_dat_phong, business, that_bai, S1, A2, P1

Precondition: khách sạn chỉ có phòng 1, 2 và 3. Nếu có thêm phòng khác thì tạo thêm booking cho phòng đó.

* Phòng "1" đã có booking A từ ngày "2028-09-29" đến ngày "2028-09-30"
* Phòng "2" đã có booking B từ ngày "2028-09-29" đến ngày "2028-09-30"
* Phòng "3" đã có booking C từ ngày "2028-09-29" đến ngày "2028-09-30"

Bước 1: Lấy danh sách phòng

* Lấy danh sách phòng
* kiểm tra status bằng "200"
* Ghi lại mã của mọi phòng

Bước 2: Tra cứu phòng đã booking

* Tra cứu phòng đã booking từ ngày "2028-09-29" đến ngày "2028-09-30"
* kiểm tra status bằng "200"
* Mọi phòng đều có trong danh sách phòng đã booking

Bước 3: Tạo booking phòng 1

* Tạo booking cho phòng "1" từ ngày "2028-09-29" đến ngày "2028-09-30"
* kiểm tra status bằng "409"

Bước 4: Tra cứu lịch phòng 1

* Tra cứu lịch đặt của phòng "1"
* kiểm tra status bằng "200"
* Lịch phòng có đúng một booking từ ngày "2028-09-29" đến ngày "2028-09-30"

___

Teardown: Xoá dữ liệu sau khi test

* Xoá mọi booking đã tạo
