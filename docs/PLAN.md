# PLAN.md - `tsumind-org/scoop-bucket`

Kế hoạch theo Phase (AGENT_PROTOCOL.md mục 4.3). Nguồn việc: phiếu trong `logs/handover/`.

## Phase TM9 - Đổi sang TsuMIND, gói tên mới, gói tsutmylink (phiếu HD-0007, DP-0006, HD-0004)

- [x] Đồng bộ bộ quy ước `v13.28.0` (`.standards/`, `scripts/check-standards.sh`, `scripts/sync-standards.sh`)
- [x] Đổi tên gói thẳng, không cầu nối (NAMING_CONVENTION.md mục 21.1 thắng PACKAGING.md 2.2): `tsudev-files` → `tsufiles`, <!-- TMNC-EXCEPTION: tên gói cũ đã bỏ -->
      `tsudev-trafficmonitor` → `tsutramon`, `tsudev-sound-db` → `sound-db`; bỏ `tsudev-contact`, `tsudev-swico`, `tsudev-lotus` <!-- TMNC-EXCEPTION: tên gói cũ đã bỏ -->
- [x] `tsutramon`, `sound-db` lên `26.12.0101` theo Release mới (excavator đỏ từ 30/11 vì manifest tên cũ trỏ tệp/org cũ)
- [x] Thêm `tsutmylink` `26.12.0401` (HD-0004), SHA-256 khớp `SHA256SUMS.txt` của Release
- [x] Tên kho Scoop `tsumind` trong `catalog.json`/README (PACKAGING.md mục 1.1); trang chủ `*.tsumind.com` nào trả 200 thì đổi
- [x] `NAMING_LEGACY=full NAMING_STRICT=1 .standards/scripts/check-naming.sh` đạt (chỗ giữ khai `allowlist-legacy.txt`)
- [x] PR chính xanh (catalog + cài thử thật trên Windows) và gộp - PR #39
- [x] excavator chạy lại xanh sau khi gộp - run 47327660612
- [x] Phiếu WEB-0004 cho website chính (catalog đổi tên gói); kết quả HD-0004 ghi trong phiếu (phiên tsutmylink không chạy)

Tiêu chí nghiệm thu: CI `ci` xanh, excavator xanh, cổng tên đạt, catalog.json khớp bucket.

## Phase TM9b - Phần thuộc cổng `Bảo vệ bản quyền` (làn C ADR-0024)

- [x] PR #40 (đã gộp 04/12/2026, `2357ebe`): bật `check-naming` (STRICT, LEGACY=full) trong `ci.yml`; `excavator.yml` đổi tên bot `tsumind-bot` + chú thích;
      `scorecard.yml`, `bao-ve-ban-quyen.yml` chú thích tên mới; `bao-ve-ban-quyen-tu-kiem.yml` thêm `workflow_dispatch`
- [x] Cùng PR: liên kết `TRADEMARKS.md` mới (README dòng 43, AGENTS.md dòng 9), AGENTS.md dòng 13, `NOTICE` tên TsuMIND
      (đã gộp trong PR #40; `NOTICE` đã gộp trong PR #50 - mục này XONG; phiếu HD-0009)
- [x] Nâng cổng + đoạn thi hành B.1b theo bộ quy ước 13.46.1 (ADR-0024, phiếu HD-0035/HD-0055) - PR làn C, test 27/27
- [x] Nâng cổng bản quyền theo `.standards/templates/ban-quyen/` (thêm `doi_ten_duoc_phep`) - PR riêng, chủ dự án duyệt
      (PR #52 gộp 04/12/2026 `c420792` sau khi `nguyentrangtinhsu` duyệt; test 27/27; giữ `workflow_dispatch` - phiếu LO-0012 gửi bộ quy ước)
- [x] Sau khi gộp: gỡ các dòng tương ứng khỏi `allowlist-legacy.txt`

## Phase TM9c - Host chưa có bản tsumind.com

- [ ] `contact.tsumind.com`, `sound.tsumind.com` trả 200 (repo tsucontact, sound-db dựng) ⇒ đổi `homepage`, gỡ allowlist
- [ ] Bản phát hành mới của tsucwico/tsufiles đổi tên tệp sang tên mới ⇒ nâng bằng PR (excavator bỏ qua gói đổi cả tên tệp và báo đỏ), gỡ allowlist

## Phase TM9d - Dependabot #37 (MAJOR)

- [x] PR nâng cấp riêng #42 (xếp chồng trên #40): checkout v7.0.1, scorecard-action v2.6.0, codeql upload-sarif; SHA khớp tag, đã rà thay đổi phá vỡ
- [x] Đóng Dependabot #37 (chủ dự án cho phép 04/12/2026)
- [x] 👤 Chủ sở hữu duyệt #40 rồi #42 - cả hai đã gộp 04/12/2026 (#42: `14b6379`); excavator xanh, không có bản mới (run 47332829872)
- [x] Tạo lại deploy key ghi + secret `BOT_DEPLOY_KEY` (07/12/2026, chủ dự án ủy quyền; excavator xanh run 47864646013)
- [ ] Sau lượt excavator cập nhật thật đầu tiên trên main: kiểm bước `git push` với checkout v7 (secret `bot` chỉ có trên main)

## Phase RQ1 - Cảnh báo bảo mật trên GitHub (phiếu RQ1)

- [x] Đo 04/12/2026: Dependabot 0, secret scanning 0, code scanning 5 (đều là Scorecard)
- [x] `docs/THREAT_MODEL.md` ghi rủi ro chấp nhận
- [x] Đóng #5 Fuzzing, #7 Maintained, #8 CII kèm trích dẫn `docs/THREAT_MODEL.md` (04/12/2026)
- [ ] #1 Branch-Protection, #6 Code-Review: KHÔNG đóng; chờ phiên điều phối áp ruleset ADR-0011
- [ ] Lập hồ sơ OpenSSF Best Practices (phiếu HH1)

## Phase LO9 - Lọc dữ liệu Release trước manifest (phiếu LO-0009)

- [x] Rà 9 manifest, `tools/catalog.py`, excavator: không có chỗ chèn mã; siết mã băm, thêm test ca chèn mã
- [x] 👤 Chủ sở hữu duyệt PR #48 (excavator lọc trước khi cài thử, CI chạy test); đã gộp 04/12/2026, excavator xanh (run 47335529463)

## Phase HH1 - Kế hoạch huy hiệu + hồ sơ OpenSSF (phiếu 20261203-HH1)

- [x] Mục `## Kế hoạch huy hiệu` (dưới) theo `CERTIFICATION.md` mục 3; loại sản phẩm: công cụ/bucket ⇒ C1-C3, C5
- [x] Làm cho đạt tiêu chí MUST trước khi khai: `CONTRIBUTING.md` (chính sách test), `SECURITY.md` (báo riêng tư), mẫu Issue, tóm tắt English trong README
- [x] Soạn `docs/certification/openssf-best-practices.{json,md}`
- [x] Sau khi PR #54 gộp: `bp-wsl.cjs new` ⇒ id **17475**; chạy thử `fill` (chưa `--submit`): đủ ô, trang báo 100% (04/12/2026)
- [x] NỘP 04/12/2026 (chủ dự án ủy quyền) ⇒ **passing** 100%; huy hiệu trong README

## Kế hoạch huy hiệu

| Mã | Huy hiệu | Trạng thái | Hồ sơ | Hạn | Người làm |
| --- | --- | --- | --- | --- | --- |
| C1 | OpenSSF Best Practices | đạt passing (17475) ⇒ silver | `docs/certification/openssf-best-practices.md` | silver: 30/06/2027 | agent + 👤 đăng nhập |
| C2 | OpenSSF Scorecard | đang chạy (`scorecard.yml` ghim SHA); cảnh báo còn lại có lý do ở `docs/THREAT_MODEL.md` | `.github/workflows/scorecard.yml` | liên tục | agent |
| C3 | Chữ ký + chứng thực bản phát hành | không áp dụng: repo không có Release (gói là manifest trỏ tới Release đã ký của repo sản phẩm) | - | - | - |
| C4 | Microsoft Store | không áp dụng: không phải app | - | - | - |
| C5 | winget-pkgs / Scoop | đạt: chính repo này là kênh Scoop, `excavator` cập nhật mỗi bản | `bucket/` | liên tục | agent (CI) |
| C6-C9 | Ký mã, WDSI, Google Play, Search Console | không áp dụng: không có tệp thực thi, app Android hay website riêng | - | - | - |
| C10 | Nhãn hiệu | không áp dụng: có phí (nguyên tắc chi phí 0) | - | - | - |
| C11 | Quyền tác giả | không áp dụng: có phí (nguyên tắc chi phí 0) | - | - | - |

