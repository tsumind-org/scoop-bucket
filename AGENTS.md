# AGENTS.md - `tsumind-org/scoop-bucket`

Luật cho mọi Agent AI / LLM / lập trình viên làm việc trong repo này. Quy ước chung của hệ: repo
[`tsumind-org/tsumind-standards`](https://github.com/tsumind-org/tsumind-standards). Nhật ký bàn giao giữa các phiên: `logs/handover/`.

## B.1b. ⛔ Bản quyền, giấy phép, nhãn hiệu - KHÔNG agent nào được tự đổi

Repo này theo Apache-2.0 (`LICENSE`). Quyền sở hữu và ghi công nằm ở `NOTICE`. Nhãn hiệu theo chính sách chuẩn
[TRADEMARKS.md](https://github.com/tsumind-org/tsumind/blob/main/TRADEMARKS.md).
Mọi Agent AI / LLM / lập trình viên `MUST NOT` tự xoá, sửa hay làm yếu đi:

- `LICENSE`, `NOTICE`, mọi dòng `Copyright` / `©` / `SPDX-License-Identifier`, ở bất kỳ tệp nào;
- tên sản phẩm, mô tả sở hữu ("một sản phẩm của TsuMIND"), kênh ủng hộ;
- danh sách ở `config/ban-quyen.json`, chính cổng bảo vệ (`scripts/bao-ve-ban-quyen.mjs`) và MỌI workflow (`.github/workflows/`).

Cơ chế thi hành KHÔNG dựa vào việc agent tự giác: check bắt buộc `Bảo vệ bản quyền` chặn merge mọi PR chạm các thứ trên
cho tới khi tài khoản trong `nguoi_duyet` (`nguyentrangtinhsu`, team `tsumind-org/chu-so-huu`) PHÊ DUYỆT trên đúng commit đầu PR.
Từ ADR-0023 + ADR-0024 của bộ quy ước (chủ dự án chốt 05/12/2026, phiếu XD-0009, XD-0013) agent được Approve lượt đó CHỈ qua
`python3 ~/.claude/hooks/duyet-pr.py --da-ra ... --ra-doc-lap ...` (làn bản quyền + làn C): PR của tài khoản agent trên máy (hoặc PR
Dependabot chỉ gồm commit của bot), mọi check khác xanh, rà độc lập bằng subagent opus, nhận xét PR ghi lý do và liệt kê phần chủ quyền
bị chạm; công cụ tự chạy lại cổng và chỉ gộp khi cổng xanh. Áp cho cả tệp giấy phép, ghi công, nhãn hiệu, dòng có dấu hiệu bảo vệ,
chính cổng (`scripts/bao-ve-ban-quyen.mjs`, `config/ban-quyen.json`, workflow cổng) và kênh ủng hộ. Đổi LOẠI giấy phép, chủ sở hữu
hay `nguoi_duyet` là lựa chọn của chủ dự án: hỏi trước khi mở PR.
`MUST NOT` Approve bằng lệnh `gh` trần, thêm tài khoản agent vào `nguoi_duyet`/team người duyệt, tắt check, `--admin` hay vượt ruleset.
