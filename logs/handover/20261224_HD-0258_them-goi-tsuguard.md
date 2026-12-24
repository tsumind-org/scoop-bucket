# PHIẾU HD-0258 - Thêm gói Scoop `tsuguard` (Tsu Guard, bản đầu 26.12.2401)

- **Mã phiếu**: HD-0258
- **Từ**: `tsumind-org/tsuguard` (phiên "Tiến độ PLAN.md và STATE.md") - **Đến**: phiên kế tiếp của `scoop-bucket`
- **Thời điểm**: 24/12/2026
- **Trạng thái**: ĐÓNG
- **Ưu tiên / hạn**: vừa
- **AKB**: không

## 1. Bối cảnh

Tsu Guard 26.12.2401 đã công bố 24/12/2026. `app-integrity.json` khai kênh `scoop`, manifest `tsuguard`; bản kê phiên bản đang bỏ qua kênh này vì
bucket chưa có `bucket/tsuguard.json`. Release chỉ có bộ cài NSIS (Tauri, theo người dùng), chưa có gói portable.

## 2. Việc cần làm

- [x] Thêm `bucket/tsuguard.json`:
  - `version` `26.12.2401`, `homepage` `https://guard.tsumind.com`, `license` `AGPL-3.0-only`, chỉ x64.
  - Đề xuất `url`: `https://github.com/tsumind-org/tsuguard/releases/download/v26.12.2401/tsuguard_26.12.2401_windows-x64-setup.exe#/dl.7z`
  - `hash` `30fe82bb0fa209aef5e6487e9561980892af1145a175c4dccd5c60b38f05f860` (trùng `SHA256SUMS.txt`)
  - `pre_install` xoá `$PLUGINSDIR` và `uninstall.exe*`; `bin` `tsuguard.exe`; lối tắt `tsuguard-tray.exe` tên `Tsu Guard`.
  - `checkver` theo thẻ `v26.12.2401`; `autoupdate.hash` lấy từ `SHA256SUMS.txt`.
  - `notes`: bộ cài chưa ký Authenticode.
- [x] Tệp phải nằm ngay dưới `scoop\apps\tsuguard\current\`: ứng dụng nhận kênh Scoop theo đường dẫn `\scoop\apps\tsuguard\`.
- [x] Sinh lại `catalog.json`, cài thử thật, chạy `tsuguard update check --json` phải ra `"channel":"scoop"`, rồi gỡ.

CHƯA KIỂM: việc Scoop giải nén bộ cài NSIS này (`#/dl.7z`), vì máy gửi không có 7-Zip. Không giải nén được thì nhắn lại, tsuguard sẽ thêm
gói portable ở bản kế.

## 3. Bằng chứng

- Release công khai `v26.12.2401`; `sha256sum -c` khớp, `gh attestation verify` đạt.
- Cài thật trên Windows 24/12/2026: tệp gồm `tsuguard.exe`, `tsuguard-tray.exe`, `toast-icon.png`, `wsl\tsuguard`, `wsl\SHA256`, các tệp giấy phép.

## 4. Bài học rút ra

- Sản phẩm khai kênh `scoop` nên phát hành kèm gói portable ngay từ bản đầu, để bucket không phải giải nén bộ cài.

## 5. Kết quả (phiên nhận điền)

- **Đã làm**: thêm `bucket/tsuguard.json`, `catalog.json`, dòng README. 7-Zip 26.06 giải nén bộ cài NSIS được, đủ tệp; chạy từ đường dẫn
  `scoop\apps\tsuguard\current\` trên Windows thì `update check --json` ra `"channel":"scoop"`, `gate=current`. Cài và gỡ bằng Scoop thật: job `Cai thu that moi goi` của CI.
- **Ngày**: 24/12/2026
