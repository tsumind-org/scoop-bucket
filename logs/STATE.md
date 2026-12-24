# STATE.md - Trạng thái project `scoop-bucket`

> Agent đọc file này ở đầu mỗi phiên và cập nhật ở cuối mỗi phiên.
> Quy trình: `.standards/docs/AGENT_PROTOCOL.md`. Kế hoạch: `docs/PLAN.md`.

> 24/12/2026: thêm gói `tsuguard` 26.12.2401 (HD-0258), giải nén từ bộ cài NSIS; bản kế có gói portable thì đổi `url`.

## Hàng đợi task (làm từ trên xuống)

- [ ] Phase TM9d: chỉ còn xem lần đẩy đầu tiên của excavator khi có bản phát hành mới (job "Day len main"). Đã xong 24/12/2026: deploy key tạo lại
      (id 174376635); chủ dự án thêm DeployKey vào ngoại lệ của ruleset "Bao ve main - bat buoc PR"; máy cài thử không còn giữ khoá (#83, làn C, rà
      độc lập đạt); excavator trên `main` xanh (run 51625347185, không có bản mới). Force-push và xoá `main` vẫn cấm với mọi người, kể cả khoá.
      Khoá mất lần nữa thì xem `gh` có vừa đăng nhập lại: GitHub xoá deploy key khi token OAuth đã tạo nó bị thu hồi. Bền hơn: tạo khoá trên web
- [ ] Phase RQ1: cảnh báo Scorecard #1, #6 chờ ruleset ADR-0011 (phiên điều phối; 07/12 repo vẫn 3 ruleset cũ, ruleset org không đọc được vì token thiếu `admin:org`)
- [ ] Phase TM9c: chờ `contact.tsumind.com`, `sound.tsumind.com` (07/12/2026 23:30: vẫn chưa có DNS)

## Đang thực hiện

| Task | Agent | Bắt đầu |
| --- | --- | --- |

## Đã hoàn thành (mới nhất trên cùng)

- 07/12/2026 - Đồng bộ bộ quy ước v13.52.0 (ADR-0026, mẫu quyền). Cổng 5d vẫn LƯU Ý: chỉ lệch `setup-node` (repo 7.2.0 qua Dependabot, mẫu 7.1.0) - chờ bộ quy ước xử lý phiếu LO-0022 (còn MỞ), không hạ phiên bản ở repo.

- 07/12/2026 - Chủ dự án ủy quyền: tạo deploy key ghi mới (id 172410528) + đặt lại secret `BOT_DEPLOY_KEY` (environment `bot`), khoá tạm đã huỷ; excavator chạy tay xanh (run 47864646013, checkout SSH đạt, không có bản mới). Gộp Dependabot #58 (setup-node 7.2.0) làn C.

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
