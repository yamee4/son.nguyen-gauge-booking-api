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

## Cấu trúc

- `specs/`: các file Specification
- `concept/`: các bước dùng chung
- `src/test/java/`: mã nguồn Java
- `data/`: dữ liệu test
- `env/`: cấu hình môi trường
- `ket-qua/`: báo cáo kết quả, được tạo khi xuất báo cáo

## Cài đặt

Cần có JDK 11 trở lên, Maven và Gauge.

### macOS

Dùng [Homebrew](https://brew.sh):

```bash
brew install maven gauge
```

### Windows

Dùng [Chocolatey](https://chocolatey.org/install). Mở PowerShell bằng quyền Administrator (Run as administrator):

```powershell
choco install temurin21 maven gauge git
```

Cài xong, đóng cửa sổ PowerShell và mở **Git Bash** (được cài cùng `git`). Các lệnh còn lại trong README này viết cho Git Bash; một số lệnh không chạy được trong PowerShell hoặc CMD.

### Linux (Ubuntu, Debian)

```bash
sudo apt update
sudo apt install default-jdk maven curl unzip
curl -SsL https://downloads.gauge.org/stable | sh
```

### Cài plugin và kiểm tra

Thực hiện trên cả ba hệ điều hành:

```bash
gauge install java --version 1.0.5
gauge install html-report
```

Kiểm tra lại, `gauge version` phải liệt kê hai plugin `java (1.0.5)` và `html-report`:

```bash
java -version
mvn -v
gauge version
```

## Thực thi

Chạy các lệnh dưới đây tại thư mục gốc của project, máy cần có kết nối mạng. Test gọi API thật và có tạo booking trên server; booking được tự động xóa ở cuối mỗi case.

Kiểm tra spec và step đã khớp nhau chưa (không gọi API):

```bash
mvn -q test-compile gauge:validate -DspecsDir=specs
```

Chạy toàn bộ:

```bash
mvn test
```

Chạy một API:

```bash
mvn test-compile gauge:execute -DspecsDir=specs/tao_booking
```

Chạy một file spec:

```bash
mvn test-compile gauge:execute -DspecsDir=specs/tao_booking/business/that_bai/trung_lich.spec
```

Chạy nhiều file spec hoặc nhiều API, cách nhau bằng dấu phẩy, không có khoảng trắng:

```bash
mvn test-compile gauge:execute -DspecsDir=specs/tao_booking/business/that_bai/trung_lich.spec,specs/tao_booking/business/that_bai/phong_khong_ton_tai.spec
mvn test-compile gauge:execute -DspecsDir=specs/tao_booking,specs/luong_dat_phong
```

Chạy theo tag:

```bash
mvn test-compile gauge:execute -DspecsDir=specs -Dtags="S1"
mvn test-compile gauge:execute -DspecsDir=specs -Dtags="S1 & A2"
mvn test-compile gauge:execute -DspecsDir=specs -Dtags="tao_booking & validation"
```

Các tag có thể dùng: tên nhóm (`tao_booking`, `luong_dat_phong`...), `validation`, `business`, `thanh_cong`, `that_bai`, và hai tag mức độ đứng đầu dòng `tags:` của mỗi spec, ví dụ `tags: S1, A2, tao_booking, business, that_bai`.

Severity: mức ảnh hưởng tới người dùng nếu case fail.

| Tag | Ý nghĩa |
|---|---|
| `S1` | Không dùng được và không có cách khác: không đặt được phòng, hai khách trùng phòng, lộ thông tin khách |
| `S2` | Không dùng được theo cách bình thường, nhưng còn cách khác: đổi phòng, đặt lại |
| `S3` | Vẫn dùng được nhưng bất tiện: nhận dữ liệu sai, báo lỗi chưa đúng |

Area: phạm vi ảnh hưởng.

| Tag | Ý nghĩa |
|---|---|
| `A1` | Hơn hai chức năng chính: luồng đặt phòng đầy đủ (`di_het_luong.spec`) |
| `A2` | Chức năng chính: `tao_booking`, `tra_cuu_phong_da_booking`, `tra_cuu_lich_dat_phong`, các spec còn lại của `luong_dat_phong` |
| `A3` | Chức năng phụ, chỉ admin dùng: `tra_cuu_chi_tiet_booking`, `tra_cuu_booking_theo_phong` |

Chạy lại các case fail của lần chạy gần nhất:

```bash
mvn test-compile gauge:execute -Dflags="--failed"
```

Khi có case fail, Maven báo `BUILD FAILURE`. Báo cáo vẫn được tạo bình thường.

## Xuất báo cáo

Mỗi lần chạy, Gauge tự tạo báo cáo HTML ở `reports/html-report/index.html` và ghi đè báo cáo của lần trước. Mở file này bằng trình duyệt, hoặc dùng lệnh:

| Hệ điều hành | Lệnh |
|---|---|
| macOS | `open reports/html-report/index.html` |
| Windows (Git Bash) | `start reports/html-report/index.html` |
| Linux | `xdg-open reports/html-report/index.html` |

Xuất báo cáo và log riêng cho một nhóm vào `ket-qua/` (đổi `tao_booking` thành tên nhóm cần chạy):

```bash
api=tao_booking
mkdir -p ket-qua
gauge_reports_dir=ket-qua/$api mvn -q test-compile gauge:execute -DspecsDir=specs/$api -Dflags="--verbose" 2>&1 | tee ket-qua/$api.log
```

Báo cáo của nhóm nằm ở `ket-qua/<tên nhóm>/html-report/index.html`, mở tương tự như trên.

Xuất báo cáo và log cho tất cả các nhóm, chạy lần lượt từng nhóm:

```bash
mkdir -p ket-qua
for dir in specs/*/; do
  api=$(basename "$dir")
  gauge_reports_dir=ket-qua/$api mvn -q test-compile gauge:execute -DspecsDir=specs/$api -Dflags="--verbose" 2>&1 | tee ket-qua/$api.log
done
```

Xem nhanh số case pass, fail của từng nhóm:

```bash
grep "Scenarios:" ket-qua/*.log
```

## Kết quả thực thi

Kết quả thực thi API: [Google Sheet kết quả kiểm thử](https://docs.google.com/spreadsheets/d/1PvN8m1au3CUgdKvanuWNUQShMf1Qc5z_GeWKWaLgd8Q/edit?usp=sharing)

Báo cáo HTML và log chi tiết không có sẵn trong repository, chúng được tạo khi chạy lệnh ở mục [Xuất báo cáo](#xuất-báo-cáo).

