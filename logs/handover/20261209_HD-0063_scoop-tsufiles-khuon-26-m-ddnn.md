# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Manifest Scoop `tsufiles` theo khuôn phiên bản 26.M.DDNN

- **Mã phiếu**: HD-0063 (hợp đồng dùng chung: tên thẻ + tên tệp phát hành TsuFiles)
- **Từ**: tsumind-org/tsufiles (phiên REL1) - **Đến**: tsumind-org/scoop-bucket
- **Thời điểm**: 01:45 09/12/2026
- **Trạng thái**: XONG
- **Ưu tiên / hạn**: vừa - áp SAU khi TsuFiles Publish bản đầu khuôn mới (Phase REL1 R5), không trước
- **AKB**: không

## 1. Bối cảnh

TsuFiles chuyển sang khuôn `VERSIONING.md` 2.2 ở bản phát hành kế (Phase REL1 R0, PR ở tsufiles): thẻ `v26.M.DDNN` (vd.
`v26.12.1001`), tệp `tsufiles_<ver>_windows-x64-portable.zip`, `tsufiles_<ver>_windows-x64-setup.exe`, tệp kiểm gộp
`SHA256SUMS.txt` (+ `.sig`). Release VẪN mang thêm bộ tên cũ cùng nội dung (`tsudev-files-<ver>-win-Portable.zip`,
`-win-Setup.exe`, `-SHA256SUMS.txt`) cho trình cập nhật 2.4.x đã cài.

Hệ quả cho `bucket/tsufiles.json` hiện tại: `checkver` khớp `"name": "tsudev-files-...-win-Portable.zip"` nên VẪN chạy được với
bản mới (không gãy). Nhưng `VERSIONING.md` 2.4 điểm 4 yêu cầu đồng bộ mọi nơi đọc tên tệp sang khuôn mới, và bộ tên cũ sẽ bị bỏ khi
TsuFiles ngừng hỗ trợ cập nhật từ 2.4.x - lúc đó manifest cũ đứng im lặng ở bản cuối có tên cũ.

## 2. Việc / đề xuất cụ thể

- [ ] Sau khi `https://api.github.com/repos/tsumind-org/tsufiles/releases/latest` trả thẻ `v26.*`: đổi `checkver`/`autoupdate` của
      `bucket/tsufiles.json` theo mẫu `tsucwico.json` (tệp + tệp kiểm gộp), ví dụ:

```json
"checkver": {
    "url": "https://api.github.com/repos/tsumind-org/tsufiles/releases/latest",
    "regex": "\"tag_name\":\\s*\"v(?<version>\\d{2}\\.\\d{1,2}\\.\\d{4})\"[\\s\\S]*?\"name\":\\s*\"(?<file>tsufiles_\\d{2}\\.\\d{1,2}\\.\\d{4}_windows-x64-portable\\.zip)\""
},
"autoupdate": {
    "url": "https://github.com/tsumind-org/tsufiles/releases/download/v$version/$matchFile",
    "hash": {
        "url": "https://github.com/tsumind-org/tsufiles/releases/download/v$version/SHA256SUMS.txt",
        "regex": "$sha256\\s+$basename"
    }
}
```

- [ ] Chạy `checkver`/`autoupdate` của bucket để sinh `version`, `url`, `hash` từ Release thật; `bin`/`shortcuts` giữ nguyên
      (`tsufiles-cli.exe`, `TsuFiles.exe` - nội dung zip không đổi).
- [ ] `catalog.json` (nếu ghi phiên bản/tên tệp) đồng bộ theo.

## 3. Bằng chứng

- Tên tệp: `src/TsuFiles.Core/ReleaseNames.cs`, `build/build-installer.ps1`, `.github/workflows/release.yml` (bước Draft dừng nếu thiếu
  một trong sáu tệp) ở tsumind-org/tsufiles; `packaging/package.json` `release.tagRegex` = `^v(?<version>\d{2}\.[1-9]\d?\.[0-3]\d{3})$`,
  `sums` = `SHA256SUMS.txt`.
- Định dạng dòng `SHA256SUMS.txt`: `<sha256 chữ thường>  <tên tệp>` (hai dấu cách), liệt kê cả bộ tên mới và cũ.

## 4. Bài học rút ra

- Đổi khuôn tên tệp nên phát hành CẢ HAI bộ tên một thời gian: manifest gói, trình cập nhật đã cài và trang tải về chuyển dần, không
  phải đổi đồng loạt trong một khoảnh khắc.
- Regex `checkver` nên khớp tên tệp cụ thể kèm phiên bản, không chỉ hậu tố, để không vô tình bắt nhầm tệp của bộ tên khác.

## 5. Phương án và lý do

| Phương án | Ưu | Nhược | Bên đề xuất |
| --- | --- | --- | --- |
| Đổi sau Publish (đề xuất) | `checkver` luôn có tệp khớp | Chờ TsuFiles phát hành | tsufiles |
| Đổi ngay, regex nhận cả hai bộ | Không phải chờ | Regex + hash phức tạp, hai nhánh URL | - |

## 6. Tiêu chí xong

- `bucket/tsufiles.json` trỏ `tsufiles_<ver>_windows-x64-portable.zip` của bản mới nhất, hash khớp `SHA256SUMS.txt`;
  `scoop install tsumind/tsufiles` + `scoop update tsufiles` chạy được (TsuFiles kiểm ở REL1 R4/R5).

## 7. Kết quả (phiên nhận điền)

- **Đã làm**: phiên tsufiles (chủ dự án ủy quyền) mở và gộp tsumind-org/scoop-bucket#64: manifest 26.12.1101, checkver/autoupdate khuôn mới, catalog.json.
- **Ngày**: 11/12/2026
- **Ghi chú cho phiên gửi**:
