# 🪷 Sách Trí Tuệ — Inner Mastery • Book Wisdom

**Thương hiệu:** Jenifer_DoNa  ·  **Liên hệ:** Tel/Zalo 0902.65.2225 – Ms Ngân

Đây là ứng dụng khai mở trí tuệ từ sách kinh điển theo triết lý
**Đọc → Hiểu → Thấu → Ngộ → Hành → Chuyển Hóa → Tự Dẫn Dắt**.
Ứng dụng chạy trên máy tính Windows, điện thoại Android và iPhone (chuẩn PWA), dùng được cả khi không có mạng.

## ✨ Tính năng
- **Tủ Sách Tinh Hoa có sẵn 6 bộ giải mã chuyên sâu:** Đi Tìm Lẽ Sống, Người Bán Hàng Vĩ Đại Nhất Thế Giới, Nhà Lãnh Đạo Không Chức Danh, Tâm Lý Học Về Tiền, Sức Mạnh Tiềm Thức, Quy Luật Bốn Mùa.
- **Nạp sách tự động:** dán văn bản hoặc tải lên tệp `.txt`, `.md`, `.pdf` (dùng pdf.js). Ứng dụng tự chia chương và tạo hồ sơ trí tuệ.
- **4 chế độ học cho mỗi cuốn sách:**
  1. ⚡ **Tinh Hoa Nhanh:** linh hồn cuốn sách, 5 tư tưởng cốt lõi, 1 nguyên tắc sống và 1 hành động làm trong 24 giờ.
  2. 🏛️ **Giải Mã Chuyên Sâu:** góc nhìn của Hội đồng 7 chuyên gia và lộ trình 7 cấp độ chuyển hóa (có đánh dấu tiến độ).
  3. 🕯️ **Người Thầy Bên Trong:** câu hỏi tự vấn theo lối Socrates, nhật ký tự lưu, xuất/nhập tệp sao lưu `.json`.
  4. 🌙 **Bài Đọc Đầu Giường:** giọng đọc tiếng Việt (tốc độ 0.7x – 1.5x) và lịch ôn tập 1 – 7 – 30 – 90 ngày.
- Giao diện Modern Luxury tông Nâu Be – Ánh Vàng Chiều Muộn, có Chế độ Ban Đêm, thanh chỉnh cỡ chữ từ 18px đến 28px và nút **Cài Đặt Ứng Dụng**.

## 📦 Cấu trúc
| Tệp | Vai trò |
|---|---|
| `index.html` | Giao diện và toàn bộ logic |
| `books-data.js` | Kho dữ liệu 6 cuốn sách |
| `manifest.json`, `sw.js` | Chuẩn PWA để cài đặt và đọc offline |
| `icon-192.png`, `icon-512.png`, `app.ico` | Bộ biểu tượng hoa sen vàng kim |
| `lib/` | Thư viện pdf.js 3.11.174 |
| `tools/` | Các script vẽ icon và đóng gói |
| `BanDongGoi/` | Bản Offline 1 tệp, gói ZIP, Launcher VBS, mã QR (không đưa lên GitHub) |

## 🔄 Đồng bộ dữ liệu
Dữ liệu được lưu ngay trên từng thiết bị (localStorage). Để chuyển dữ liệu giữa máy tính và điện thoại:
1. Bấm **Xuất File Sao Lưu** trên thiết bị đang có dữ liệu.
2. Gửi tệp `.json` qua Zalo.
3. Bấm **Nhập File Sao Lưu** trên thiết bị kia.

© Jenifer_DoNa
