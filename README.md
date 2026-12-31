# Gauge Booking API - Automation Testing

Kiểm thử tự động API đặt phòng của https://automationintesting.online, dùng Gauge, Java và Maven.

## Phạm vi kiểm thử

| Thư mục trong `specs/` | Nội dung | API |
|---|---|---|
| `tao_booking` | Tạo booking | `POST /api/booking/` |
| `tra_cuu_phong_da_booking` | Tra cứu phòng không khả dụng | `GET /api/booking/unavailable` |
| `tra_cuu_booking_theo_phong` | Tra cứu booking theo phòng | `GET /api/booking/` |
| `tra_cuu_chi_tiet_booking` | Tra cứu chi tiết booking | `GET /api/booking/{id}` |
| `tra_cuu_lich_dat_phong` | Tra cứu lịch đặt của phòng | `GET /api/booking/summary` |
| `luong_dat_phong` | Luồng đặt phòng | Kết hợp nhiều API |

Spec của từng API chia thành `validation` (kiểm tra request, response) và `business` (kiểm tra nghiệp vụ). Riêng luồng đặt phòng chỉ có `business`.

Chưa bao gồm: kiểm tra trực tiếp trong database, kiểm thử giao diện và hiệu năng.

## Cấu trúc

- `specs/`: các file Specification
- `concept/`: các bước dùng chung
- `src/test/java/`: mã nguồn Java
- `data/`: dữ liệu test
- `env/`: cấu hình môi trường
- `ket-qua/`: báo cáo kết quả

## Cài đặt

Cần có JDK 11 trở lên, Maven và Gauge. Trên macOS:

```bash
brew install maven gauge
gauge install java --version 1.0.5
gauge install html-report
```

## Thực thi

Chạy toàn bộ:

```bash
mvn test
```

Chạy một API:

```bash
mvn test-compile gauge:execute -DspecsDir=specs/tao_booking
```

Báo cáo của lần chạy mới nằm ở `reports/html-report/index.html`.

## Kết quả thực thi

Báo cáo HTML nằm ở `ket-qua/<tên nhóm>/html-report/index.html`, log chi tiết ở `ket-qua/<tên nhóm>.log`. GitHub không hiển thị trực tiếp HTML, vui lòng tải repository về rồi mở bằng trình duyệt.

Case Fail là case có kết quả thực tế khác mong đợi, ví dụ mong đợi 400 nhưng API trả 500 hoặc 201. Server dùng chung nên một số case có thể fail do người khác thay đổi dữ liệu.

| Nhóm | Tổng | Pass | Fail |
|---|---|---|---|
