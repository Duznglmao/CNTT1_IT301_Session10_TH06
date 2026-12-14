# Phân tích và thiết kế: màn hình bếp Jollibee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem màn hình | — | Từng dòng `JBxxx \| món` từ cũ nhất đến mới nhất rồi `Đang hiện <k>/6 đơn` | Màn hình đủ 6 đơn thì `Đang hiện 6/6 đơn`; rỗng thì `Đang hiện 0/6 đơn` |
| 2. Thêm đơn — `add_order(board, text)` | `text` chuỗi tên món (bỏ khoảng trắng hai đầu) | `Đã thêm JBxxx: <món>.`; nếu màn hình đang đủ 6 đơn thì thêm dòng `<mã> rời màn hình.` (đơn cũ nhất); hàm trả về `(đơn mới, đơn bị đẩy hoặc None)` | Tên rỗng hoặc dài quá 40 ký tự → `Lỗi: Tên món phải có từ 1 đến 40 ký tự`; màn hình còn chỗ sau khi bếp làm xong đơn thì không đơn nào rời màn hình |
| 3. Bếp làm xong đơn — `finish(board, text)` | `text` chuỗi mã đơn (bỏ khoảng trắng, viết hoa nên `jb004` hợp lệ) | `Đã xong JBxxx: <món>.`; đơn bị bỏ khỏi màn hình, hàm trả về đơn đó | Mã không có trên màn hình → `Lỗi: Đơn <mã> không có trên màn hình` (mã in hoa) |
| 4. Đo ba cách giữ N đơn gần nhất — `bench_window(sizes, m=20000)` | — (N = 1.000, 2.000, 4.000; m = 20.000 phần tử) | Dòng tiêu đề `n \| del items[0] (ms) \| cắt lát (ms) \| deque (ms)` rồi từng dòng `N \| ms \| ms \| ms` | — |
| 5. Thoát | — | `Bếp đóng ca. Tạm biệt!` | Menu chính nhập khác 1–5 → `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. `board = make_board()` — 5 đơn mẫu JB001…JB005, `issued = 5`.
2. Lặp: in menu chính, đọc **một** dòng lựa chọn, `match`:
   - `"1"`: in từng đơn trong `board.orders` theo thứ tự, rồi `Đang hiện len/6 đơn`.
   - `"2"`: đọc tên món, gọi `add_order`; `ValueError` → `Lỗi: ...`; hợp lệ → in `Đã thêm ...`, nếu có đơn bị đẩy thì in `<mã> rời màn hình.`
   - `"3"`: đọc mã đơn, gọi `finish`; lỗi → `Lỗi: ...`; hợp lệ → `Đã xong ...`.
   - `"4"`: in tiêu đề, gọi `bench_window((1000, 2000, 4000))`, in mỗi dòng một bộ ba số đo.
   - `"5"`: in lời tạm biệt, `return`.
   - Khác: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`
3. Mọi thao tác sai chỉ in `Lỗi: ...`, không dừng chương trình.

## 3. Ba cách giữ N phần tử gần nhất

| Cách | Mỗi lần thêm (Big-O theo N) | m lần thêm |
|---|---|---|
| del items[0] | O(N): khi list đã đủ N, `del items[0]` phải dời N−1 phần tử còn lại sang trái một ô | O(m·N) — thực tế (m−N) lần dời N−1 phần tử |
| cắt lát | O(N): mỗi lần thêm đều chép N phần tử sang một list mới (`items[-n:]`) rồi bỏ list cũ | O(m·N), hệ số lớn hơn vì mỗi lần thêm đều cấp phát list mới |
| deque(maxlen) | O(1): chỉ ghi một ô ở đầu đối diện, nếu đầy thì ô cũ nhất tự bị bỏ, không dời phần tử nào | O(m) |

Phiên bản Python, máy đo: Python 3.14.10, laptop i5-13420H (Intel UHD), Linux; `bench_window` đo 1 lần mỗi cách cho từng N, lặp 3 lần, số dưới là lần thứ 3 (hai lần sau chênh dưới 3%).

| N | del items[0] (ms) | cắt lát (ms) | deque (ms) |
|---|---|---|---|
| 1.000 | 3,35 | 49,29 | 0,82 |
| 2.000 | 5,15 | 106,55 | 0,82 |
| 4.000 | 8,20 | 207,04 | 0,86 |

Khi N gấp đôi: cột del tăng ×1,54 rồi ×1,59 (chậm hơn tuyến tính vì còn phần chi phí cố định của 20.000 vòng lặp Python, nhưng rõ ràng tăng theo N); cột cắt lát tăng ×2,16 rồi ×1,94 — đúng bậc O(N) mỗi lần thêm và chậm gấp 15–25 lần cột del vì mỗi lần thêm phải cấp phát list mới; cột deque gần như không đổi ×1,00 rồi ×1,05 — đúng O(1), không phụ thuộc N.

## 4. finish và kết luận

`finish` duyệt `board.orders` để tìm đơn có mã rồi gọi `deque.remove(đơn)`: `remove` cũng duyệt tối đa N phần tử nên tốn O(N) phép so sánh. Với màn hình chỉ 6 đơn, tối đa 6 phép so sánh — không đáng kể, nên dùng `remove` cho gọn và dễ đọc là hợp lý. Nếu N là 100.000 thì mỗi lần bếp bấm "làm xong" sẽ tốn tới 100.000 phép so sánh (O(N)) và `remove` phải dò lại từ đầu; khi đó nên bỏ cách quét này mà giữ thêm một bảng tra `mã -> đơn` (dict) hoặc dùng danh sách liên kết kèm dict tham chiếu để xóa O(1).

Kết luận cho Jollibee: màn hình bếp (N = 6) dùng `deque(maxlen=6)` — thêm đơn O(1), đơn cũ nhất tự rời màn hình đúng thứ tự, `finish` bằng `remove` chấp nhận được vì N nhỏ. Hệ thống báo cáo "N sự kiện gần nhất" với N hàng nghìn cũng dùng `deque(maxlen=N)`: cùng 20.000 lần thêm, ở N = 4.000 thì deque 0,86 ms so với 207,04 ms của cách cắt lát (~240 lần) và 8,20 ms của cách `del items[0]` (~9,5 lần), và khi N tăng gấp đôi thì deque không chậm đi còn hai cách list đều chậm đi theo N.
