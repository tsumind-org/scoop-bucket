# Scoop bucket chính thức của TsuMIND

[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/17475/badge)](https://www.bestpractices.dev/projects/17475)

Cài các app/tool [TsuMIND](https://tsumind.com) trên Windows bằng [Scoop](https://scoop.sh) - không cần quyền quản trị.

_English: the official [Scoop](https://scoop.sh) bucket for TsuMIND Windows apps and tools. Every manifest pins the SHA-256 of the
official release file; a scheduled workflow checks new releases and test-installs them on Windows before updating. Bug reports:
[Issues](https://github.com/tsumind-org/scoop-bucket/issues/new/choose) (English or Vietnamese); contributing: [CONTRIBUTING.md](CONTRIBUTING.md);
security: [SECURITY.md](SECURITY.md)._

```powershell
scoop bucket add tsumind https://tsumind.com/git/scoop-bucket
scoop install tsumind/tsutramon
```

| Gói | Sản phẩm | Lệnh |
| --- | --- | --- |
| `tsutramon` | [TsuTramon](https://tramon.tsumind.com) - tốc độ mạng, CPU, RAM trên thanh tác vụ (x64) | `scoop install tsumind/tsutramon` |
| `tsufiles` | [TsuFiles](https://files.tsumind.com) - chuyển đổi ngoại tuyến Word, Excel, PDF, PDF scan và ảnh (lệnh `tsufiles`) | `scoop install tsumind/tsufiles` |
| `tsuswico` | [TsuSwico](https://swico.tsumind.com) - kiểm tra bản quyền Windows/Office, cấu hình máy (lệnh `tsuswico`, `swico`) | `scoop install tsumind/tsuswico` |
| `tsucwico` | [TsuCwico](https://cwico.tsumind.com) - rà quét và gỡ bỏ phần mềm Windows chuyên sâu, bản dòng lệnh (lệnh `cwico`) | `scoop install tsumind/tsucwico` |
| `tsucontact` | TsuContact - chuyển danh bạ CSV sang vCard (.vcf), ngoại tuyến (lệnh `tsucontact`) | `scoop install tsumind/tsucontact` |
| `tsuguard` | [Tsu Guard](https://guard.tsumind.com) - báo khi bí mật sắp rời máy qua commit, push, prompt AI; Windows và WSL (lệnh `tsuguard`) | `scoop install tsumind/tsuguard` |
| `tsudisk` | [TsuDisk](https://disk.tsumind.com) - quản lý phân vùng ổ cứng, mở rộng ổ C: an toàn (lệnh `tsudisk`, `tsudisk-gui`) | `scoop install tsumind/tsudisk` |
| `lotus-share` | [Lotus Share](https://lotus.tsumind.com) - gửi tệp trong mạng nội bộ, không cần Internet | `scoop install tsumind/lotus-share` |
| `sound-db` | Sound Db - máy đo âm thanh: mức dB (IEC 61672-1), phổ FFT, dải octave | `scoop install tsumind/sound-db` |
| `tsutmylink` | [Tsu Tmy LINK](https://tmylink.tsumind.com) - danh bạ, sổ văn bản, nhắc việc cho đơn vị, dữ liệu mã hoá trên thiết bị (lệnh `tmylink`) | `scoop install tsumind/tsutmylink` |

Cập nhật: `scoop update *`. Gỡ: `scoop uninstall <gói>`.

## Danh mục máy đọc

[`catalog.json`](catalog.json) (schema 1) liệt kê mọi gói trong bucket: phiên bản, kiến trúc, lệnh, gói thay thế khi đổi
tên (`replacedBy`), lệnh cài. Website `*.tsumind.com` và `install.ps1` của tsumind.com đọc tệp này lúc build qua
`https://raw.githubusercontent.com/tsumind-org/scoop-bucket/main/catalog.json`. Sinh bằng `python3 tools/catalog.py`;
CI từ chối nếu tệp cũ, `excavator` sinh lại cùng commit cập nhật manifest.

## Bảo mật

- Mọi manifest ghim **SHA-256** của tệp tải về. Mã băm lấy từ `SHA256SUMS` của chính Release của sản phẩm, không chép
  tay; Scoop từ chối cài nếu tệp không khớp.
- Workflow `excavator` kiểm Release mới mỗi 6 giờ, **cài thử thật** trên Windows trước khi cập nhật manifest.
- Quy ước đóng gói: [`tsumind-standards/docs/PACKAGING.md`](https://github.com/tsumind-org/tsumind-standards/blob/main/docs/PACKAGING.md).
- Báo lỗ hổng của bucket (manifest, mã băm, excavator): [`SECURITY.md`](SECURITY.md); lỗ hổng của ứng dụng: theo `SECURITY.md` của repo
  sản phẩm tương ứng. Không mở Issue công khai.
- Báo lỗi, đóng góp: [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Giấy phép

Repo này (manifest, `catalog.json`, công cụ): [Apache-2.0](LICENSE). Bản phân phối lại phải giữ `NOTICE` (điều 4(d)).
Mỗi ứng dụng giữ giấy phép của sản phẩm gốc. Tên và logo TsuMIND là nhãn hiệu, không nằm trong giấy phép: xem
[TRADEMARKS.md](https://github.com/tsumind-org/tsumind/blob/main/TRADEMARKS.md). PR chạm `LICENSE`, `NOTICE` hoặc xoá dòng
bản quyền cần chủ sở hữu phê duyệt (check `Bảo vệ bản quyền`, xem `AGENTS.md`).
