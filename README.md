# GameFi – Dữ liệu game

Kho lưu số liệu (giá, công thức, năng lượng, tỷ giá) các game GameFi đang chơi, để AI (Claude, ChatGPT…) đọc và tính lãi/lỗ.

## Danh sách game

| Game | File dữ liệu |
|---|---|
| RRF Village (play.rrfvillage.xyz) | [rrfvillage/gia-ca.md](rrfvillage/gia-ca.md) |

Link raw (dán cho AI đọc trực tiếp):
https://raw.githubusercontent.com/thienbtf1/gamefi/main/rrfvillage/gia-ca.md

## Hướng dẫn cho AI

1. Đọc file dữ liệu của game được hỏi, trả lời bằng tiếng Việt.
2. Tính lãi/lỗ theo các quy ước ghi trong file (giá năng lượng, tỷ giá Rokie ↔ coin, phí chợ…).
3. Chỉ tính **tiền hạt**; năng lượng tự hồi (1 phút = 1 NL), không mua. Mỗi order/món chỉ cần báo: **lãi bao nhiêu coin** và **tổng năng lượng tốn**.
4. Số liệu thiếu thì nói rõ là giả định.
