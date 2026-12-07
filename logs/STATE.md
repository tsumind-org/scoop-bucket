# STATE.md - Trạng thái project `scoop-bucket`

> Agent đọc file này ở đầu mỗi phiên và cập nhật ở cuối mỗi phiên.
> Quy trình: `.standards/docs/AGENT_PROTOCOL.md`. Kế hoạch: `docs/PLAN.md`.

## Hàng đợi task (làm từ trên xuống)

- [ ] 👤 [OWNER] Excavator ĐỎ từ 05/12 (5 lượt, run 47777220841): deploy key của `BOT_DEPLOY_KEY` đã bị gỡ khỏi repo (`GET /repos/tsumind-org/scoop-bucket/keys` rỗng; secret environment `bot` còn, cập nhật 28/11) ⇒ `Permission denied (publickey)`. Chủ dự án: `ssh-keygen -t ed25519 -N '' -f <tạm>`; thêm khoá công khai làm deploy key **cho phép ghi** ở repo; đặt khoá bí mật vào secret `BOT_DEPLOY_KEY` của environment `bot` (`gh secret set BOT_DEPLOY_KEY --env bot --repo tsumind-org/scoop-bucket < <tạm>`), xoá tệp tạm; rồi chạy tay excavator. AKB ISS-20261207-2226-0023
- [ ] Phase TM9d: sau khi có deploy key, kiểm bước `git push` của excavator (checkout v7) ở lượt đầu có bản mới
- [ ] Phase RQ1: cảnh báo Scorecard #1, #6 chờ ruleset ADR-0011 (phiên điều phối); hồ sơ OpenSSF (HH1)
- [ ] Phase TM9c: chờ `contact.tsumind.com`, `sound.tsumind.com` (04/12/2026 19:15: chưa có DNS)

## Đang thực hiện

| Task | Agent | Bắt đầu |
| --- | --- | --- |

## Đã hoàn thành (mới nhất trên cùng)

- 07/12/2026 - Phiếu HD-0025/HD-0035/HD-0055: đồng bộ bộ quy ước v13.51.0 (PR #59), nâng cổng bản quyền bản chuẩn 13.46.1 + đoạn thi hành B.1b ADR-0024 (PR #60, làn C, rà độc lập opus đạt, `duyet-pr.py` tự chạy lại cổng rồi gộp). Không còn dòng bản quyền `TsuDEV` cần đổi (LICENSE/NOTICE đã TsuMIND). Phiếu LO-0022 gửi bộ quy ước (mẫu cổng lệch ADR-0024, setup-node). Phase TM9b xong.

- 04/12/2026 - PR #52 nâng cổng bản quyền gộp (`c420792`) sau khi chủ sở hữu duyệt; phiếu DUY1R HOÀN THÀNH. Phase TM9b chỉ còn ô NOTICE/TRADEMARKS (đã xong thực tế, giữ trống vì cổng chặn sửa dòng đó).
- 04/12/2026 - Phase HH1 xong: nộp hồ sơ OpenSSF 17475 (chủ dự án ủy quyền) ⇒ passing 100%, huy hiệu vào README; phiếu HH1 HOÀN THÀNH. Gửi phiếu HD-0014 tới bộ quy ước (kiểm hồ sơ bảo mật + tự nộp OpenSSF ở mọi dự án).
- 04/12/2026 - PR #54 gộp (`2a58fd1`); tạo hồ sơ OpenSSF id 17475, chạy thử `fill` đủ ô (100%), chưa nộp. `version_semver`/`version_tags` đổi N/A ⇒ Unmet (trang không có N/A).
- 04/12/2026 - Phiếu HH1: thêm `## Kế hoạch huy hiệu` vào PLAN; thêm `CONTRIBUTING.md`, `SECURITY.md`, mẫu Issue, tóm tắt English trong README; soạn hồ sơ OpenSSF (`docs/certification/`, 56 Met / 9 N/A / 2 Unmet SUGGESTED).
- 04/12/2026 - Mở PR #52 nâng cổng bản quyền lên bản chuẩn (`doi_ten_duoc_phep`, vá lỗ `-- Copyright`); phiếu LO-0012 gửi bộ quy ước (mẫu tự kiểm thiếu `workflow_dispatch`). HD-0009: phiên bộ quy ước báo đã xử lý, repo này không phải làm gì.
- 04/12/2026 - `NOTICE` đổi sang tên TsuMIND (PR #50, chủ sở hữu duyệt); phiếu HD-0009 gửi bộ quy ước về tên cũ của dự án gốc.
- 04/12/2026 - Phiếu LO-0009 xong: PR #48 (chủ sở hữu duyệt) gộp; excavator lọc dữ liệu Release trước khi cài thử.
- 04/12/2026 - Gộp PR #40, #42 (chủ sở hữu duyệt đúng commit đầu nhánh, cổng `Bảo vệ bản quyền` chạy lại đạt); CI `main` và excavator xanh.
- 04/12/2026 - Phase TM9 xong: PR #39 gộp, cài thử 9/9, excavator xanh; phiếu HD-0004, DP-0006 HOÀN THÀNH; HD-0007 chờ PR #40; phiếu WEB-0004 gửi website chính.
- 04/12/2026 - Đồng bộ bộ quy ước v13.28.0; đổi tên gói sang TsuMIND (HD-0007, DP-0006); thêm `tsutmylink` (HD-0004);
  thêm `.gitignore`, `logs/LOCKS.md`, `docs/PLAN.md`, `allowlist-legacy.txt`; commit `logs/handover/` (phiếu CT0).

## Quyết định quan trọng

- 04/12/2026 - Đổi tên gói thẳng, xoá manifest tên cũ (không giữ cầu nối): NAMING_CONVENTION.md mục 21.1 (chưa có người
  dùng thật) thắng PACKAGING.md mục 2.2 mà phiếu DP-0006 dẫn.
- 04/12/2026 - Dòng có chữ `trademark`/`Copyright` và `.github/workflows/` chỉ đổi qua PR riêng chờ chủ sở hữu (cổng
  `Bảo vệ bản quyền` không phân biệt hoa/thường, chặn cả dòng liên kết `TRADEMARKS.md`).

## Sự cố bảo mật

- (chưa có)
