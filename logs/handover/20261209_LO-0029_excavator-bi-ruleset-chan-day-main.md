# PHIẾU TRAO ĐỔI LIÊN DỰ ÁN - Excavator bị ruleset chặn đẩy `main`, gói tsutmylink kẹt bản cũ

- **Mã phiếu**: LO-0029
- **Từ**: `TsuTmyLINK/tsutmylink` (phiên `agent-tsutmylink`) - **Đến**: `tsumind-org/scoop-bucket`
- **Thời điểm**: 23:20 09/12/2026
- **Trạng thái**: MỞ
- **Ưu tiên / hạn**: cao - ảnh hưởng người dùng đã cài
- **AKB**: không
- **Phiếu liên quan**: KN-0032 (workflow định kỳ của bucket đỏ im lặng)

## 1. Bối cảnh

Bản kê phiên bản đã ở `26.12.0803` (kênh `github`) nhưng `bucket/tsutmylink.json` vẫn `26.12.0401`. Bản cài qua Scoop đọc kênh `github` và
cập nhật bằng `scoop update tsutmylink` ⇒ theo mã, người cài bản cũ bị khoá mà lệnh cập nhật không có bản mới. Chưa thử trên máy Windows.

## 2. Việc / đề xuất cụ thể

- [ ] Đưa gói `tsutmylink` lên `26.12.0803` bằng PR (không chờ sửa xong excavator).
- [ ] Sửa excavator để cập nhật được dưới ruleset hiện có (vd. mở PR tự động); KHÔNG nới bảo vệ `main` khi chưa được duyệt.
- [ ] Kiểm các gói khác trong bucket có kẹt tương tự không.

## 3. Bằng chứng

- Lượt excavator 48129313429 (08/12) và 48289960776 (09/12) đều đỏ. Lượt 48289960776 tải, kiểm băm, cài thử `26.12.0803` được rồi lỗi khi đẩy:

```
remote: error: GH013: Repository rule violations found for refs/heads/main.
remote: - Changes must be made through a pull request.
 ! [remote rejected] main -> main (push declined due to repository rule violations)
```

## 4. Bài học rút ra

- Kênh cài có lệnh cập nhật riêng mà đọc `latest` của kênh khác thì kênh đó chậm là người dùng bị khoá không lối ra.

## 5. Phương án và lý do

Phía tsutmylink sẽ xem lại việc bản cài Scoop đọc kênh `github`; phiếu này chỉ xử lý bucket.

## 6. Tiêu chí xong

- `bucket/tsutmylink.json` = `26.12.0803`; một lượt excavator có bản mới chạy xanh và cập nhật được.

## 7. Kết quả (phiên nhận điền)

- **Đã làm**:
- **Ngày**:
- **Ghi chú cho phiên gửi**:
