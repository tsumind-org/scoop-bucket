# Mô hình đe doạ - `scoop-bucket`

- **Phạm vi**: manifest Scoop (`bucket/`), danh mục `catalog.json`, công cụ `tools/catalog.py`, workflow CI. Không có dịch vụ chạy, không dữ liệu
  người dùng.
- **Cập nhật**: 04/12/2026 (phiếu RQ1).

## 1. Tài sản và ranh giới tin cậy

| Tài sản | Vì sao quan trọng |
| --- | --- |
| `bucket/*.json` trên `main` | Máy người dùng tải và chạy đúng tệp mà manifest trỏ tới |
| `catalog.json` | Website và `install.ps1` đọc để in lệnh cài |
| Khoá đẩy của bot (environment `bot`) | Đẩy thẳng lên `main` mà không qua PR |

Ranh giới: dữ liệu từ Release của repo sản phẩm (tag, tên tệp, tệp băm) là dữ liệu không tin cậy khi đi vào manifest.

## 2. Đe doạ và biện pháp

| Đe doạ | Biện pháp |
| --- | --- |
| Tệp tải về bị thay sau khi phát hành | Manifest ghim SHA-256; Scoop từ chối cài khi lệch |
| Tag hoặc tên tệp của Release chứa dữ liệu độc | `tools/catalog.py` chỉ nhận version, hash, URL đúng khuôn; sai thì dừng trước khi đẩy (KN-0019) |
| PR sửa workflow hoặc cổng để tự cho qua | Check `Bảo vệ bản quyền` chạy mã từ nhánh gốc, đòi chủ sở hữu duyệt |
| Khoá đẩy của bot bị lấy từ nhánh PR | Secret chỉ cấp cho nhánh `main` (environment `bot`) |
| Action bên thứ ba bị thay | Ghim action theo SHA commit |

## 3. Rủi ro còn lại (chấp nhận, ghi rõ)

1. **Repo sản phẩm bị chiếm quyền phát hành**: tệp băm nằm cùng Release với tệp tải về, nên kẻ chiếm được repo sản phẩm thay được cả hai. Excavator
   cài thử rồi đẩy bản mới mà không có người duyệt.
2. **Cảnh báo OpenSSF Scorecard về quy trình** (đóng "won't fix" có lý do theo `SECURITY_BASELINE.md`, xem lại khi đổi quy ước):
   - *Fuzzing*: repo chỉ có manifest JSON và một công cụ Python nhỏ đọc JSON của chính repo; không có bộ phân tích dữ liệu nhị phân.
   - *Maintained*: Scorecard cho 0 điểm với mọi repo dưới 90 ngày tuổi; không sửa được bằng mã.
   - *CII-Best-Practices*: repo chưa có hồ sơ OpenSSF Best Practices. Việc lập hồ sơ theo dõi ở phiếu HH1 và `docs/PLAN.md`.

Deploy key của bot excavator đẩy thẳng `main` không qua PR (chủ dự án duyệt 24/12/2026). Bù lại: khoá chỉ ở environment `bot` (chỉ nhánh `main`), chỉ
job `day-len-main` giữ, job này không chạy mã tải về và chỉ đổi được phiên bản, mã băm theo hướng tăng (`tools/cap_nhat.py`).

Không đóng *Code-Review* và *Branch-Protection*: hai cảnh báo này sửa bằng ruleset ADR-0011 do phiên điều phối áp.
