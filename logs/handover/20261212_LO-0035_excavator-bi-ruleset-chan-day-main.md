# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Excavator vẫn bị ruleset chặn (bổ sung LO-0029)

- **Mã phiếu**: LO-0035
- **Từ**: `tsumind-org/tsufiles` (phiên `Phương án R2f`) - **Đến**: `tsumind-org/scoop-bucket`
- **Thời điểm**: 19:35 12/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - gói Scoop của mọi sản phẩm không tự lên bản mới
- **AKB**: không
- **Phiếu liên quan**: LO-0029 (cùng lỗi, MỞ từ 09/12)

## 1. Bối cảnh

LO-0029 vẫn chưa xử lý. Excavator đỏ mỗi lượt (run 48808978145 ngày 11/12, 48958231846 ngày 12/12). TsuFiles vừa phát hành
26.12.1201; trong lúc chờ, phiên tsufiles mở PR nâng riêng `bucket/tsufiles.json` (như #64).

## 2. Việc / đề xuất cụ thể

- [ ] Xử lý theo LO-0029: deploy key/app của excavator vào `bypass_actors` của ruleset "Bao ve main - bat buoc PR" (27450994),
      hoặc excavator mở PR rồi tự gộp.

## 3. Bằng chứng

```
remote: error: GH013: Repository rule violations found for refs/heads/main.
remote: - Changes must be made through a pull request.
 ! [remote rejected] main -> main (push declined due to repository rule violations)
```

## 4. Bài học rút ra

- Workflow định kỳ đẩy thẳng `main` phải được kiểm lại mỗi khi thêm ruleset "bắt buộc PR"; nếu không, nó đỏ im lặng nhiều ngày.

## 6. Tiêu chí xong

- Một lượt excavator xanh và đẩy được thay đổi.
