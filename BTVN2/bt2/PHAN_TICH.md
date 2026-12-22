# Đề xuất và phân tích giải pháp: đối soát giỏ hàng Lazada

## 1. Phân tích Input / Output

### Kiểu dữ liệu

- `cart_a`, `cart_b`: hai list mã món, ví dụ `list[str]`. Một mã có thể xuất hiện nhiều lần; mỗi lần xuất hiện được tính là một món.
- `same_items_v1(cart_a, cart_b)` và `same_items_v2(cart_a, cart_b)`: trả về `bool` (`True` hoặc `False`). Hai hàm không thay đổi list ban đầu.
- `compare_carts(cart_a, cart_b)`: trả về một chuỗi thông báo (`str`). Hàm kiểm tra số phần tử trước khi đối soát nội dung.

### Kết quả theo trường hợp và các bẫy

| Trường hợp | `same_items_v1`, `same_items_v2` | `compare_carts` |
|---|---|---|
| Hai giỏ có cùng mã và cùng số lần, thứ tự giống hoặc khác nhau | `True` | `Khớp n món` |
| Có ít nhất một mã hoặc số lần xuất hiện không khớp, nhưng hai list cùng độ dài | `False` | `Lệch món: cần đồng bộ lại` |
| Bẫy 1: `['SKU203', 'SKU101']` và `['SKU101', 'SKU203']` | `True` vì không xét thứ tự | `Khớp 2 món` |
| Bẫy 2: `['A', 'A', 'B']` và `['A', 'B', 'B']` | `False` vì số lần xuất hiện của A và B khác nhau | `Lệch món: cần đồng bộ lại` |
| Bẫy 3: hai list rỗng | `True` | `Khớp 0 món` |
| Bẫy 3: độ dài khác nhau | `False` ngay sau khi kiểm tra độ dài | Ví dụ: `Lệch số món: ứng dụng 5, web 4` |
| Bẫy 4: gọi hàm với hai list bất kỳ | Trả kết quả đúng nhưng không sửa list gốc | Trả thông báo, không sửa list gốc |
| Bẫy 5: hai giỏ 3.000 món gần có thứ tự | Trả `True`; v1 xử lý nhanh nhờ insertion sort | Dùng v1, 20 lần đo được khoảng 0,015 giây trên máy đo bên dưới |

`n` trong bảng là số phần tử của mỗi giỏ. Nếu hai list có độ dài khác nhau, hai hàm `same_items` trả `False` mà không cần sắp xếp.

## 2. Giải pháp 1 — Sao chép và sắp xếp chèn (Insertion Sort)

### Ý tưởng

Tạo bản sao của hai giỏ để không làm thay đổi thứ tự khách đã thêm hàng. Dùng insertion sort sắp xếp từng bản sao theo mã SKU, sau đó so sánh từng vị trí; cách này kiểm tra được cả mã hàng lẫn số lần lặp.

Insertion sort phù hợp với dữ liệu gần có thứ tự: khi phần lớn phần tử đã đúng vị trí, mỗi phần tử chỉ cần kiểm tra và dịch chuyển rất ít.

### Minh họa

Với hai giỏ ở dòng đầu kịch bản:

```text
Giỏ ứng dụng: [SKU203, SKU101, SKU101, SKU450, SKU377]
Giỏ web:     [SKU101, SKU377, SKU203, SKU450, SKU101]

Bản sao ứng dụng sau insertion sort:
[SKU101, SKU101, SKU203, SKU377, SKU450]
Bản sao web sau insertion sort:
[SKU101, SKU101, SKU203, SKU377, SKU450]

So sánh từng vị trí: đều bằng nhau => True.
```

### Giải thuật

- **B1:** Nếu độ dài hai giỏ khác nhau, trả về `False`.
- **B2:** Sao chép `cart_a` và `cart_b` sang hai list mới.
- **B3:** Với từng bản sao, lấy phần tử hiện tại làm `current_item`.
- **B4:** So sánh `current_item` với các phần tử bên trái. Nếu phần tử bên trái lớn hơn thì dịch nó sang phải; tiếp tục đến khi gặp phần tử không lớn hơn hoặc đến đầu list.
- **B5:** Đặt `current_item` vào vị trí trống vừa tìm được. Lặp lại cho đến hết list.
- **B6:** So sánh hai bản sao đã sắp xếp từ đầu đến cuối. Gặp một cặp khác nhau thì trả `False`; nếu tất cả bằng nhau thì trả `True`.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B{Hai giỏ cùng độ dài?}
    B -- Không --> C[Trả về False]
    B -- Có --> D[Sao chép hai giỏ]
    D --> E[Sắp xếp hai bản sao bằng Insertion Sort]
    E --> F{Còn vị trí để so sánh?}
    F -- Không --> G[Trả về True]
    F -- Có --> H{Hai phần tử tại vị trí này bằng nhau?}
    H -- Không --> I[Trả về False]
    H -- Có --> J[Tăng vị trí]
    J --> F
```

## 3. Giải pháp 2 — Sao chép và sắp xếp chọn (Selection Sort)

### Ý tưởng

Giải pháp này cũng sao chép hai giỏ và so sánh sau khi sắp xếp, nhưng cách sắp xếp khác insertion sort. Ở mỗi lượt, selection sort tìm phần tử nhỏ nhất trong đoạn chưa sắp xếp rồi đổi phần tử đó về đầu đoạn.

Selection sort dễ theo dõi vì mỗi lượt chỉ chọn một phần tử nhỏ nhất. Tuy nhiên, dù dữ liệu đã gần có thứ tự, thuật toán vẫn phải quét toàn bộ đoạn chưa sắp xếp để tìm phần tử nhỏ nhất.

### Minh họa

Dùng cùng hai giỏ ở dòng đầu kịch bản. Sau khi selection sort hai bản sao, cả hai đều thành:

```text
[SKU101, SKU101, SKU203, SKU377, SKU450]
```

So sánh từ vị trí 0 đến vị trí 4, tất cả đều bằng nhau nên kết quả là `True`.

### Giải thuật

- **B1:** Nếu độ dài hai giỏ khác nhau, trả về `False`.
- **B2:** Sao chép hai giỏ để giữ nguyên dữ liệu ban đầu.
- **B3:** Với mỗi vị trí `i`, tạm xem phần tử tại `i` là nhỏ nhất (`min_index = i`).
- **B4:** Duyệt phần còn lại của list. Nếu gặp phần tử nhỏ hơn phần tử ở `min_index`, cập nhật `min_index`.
- **B5:** Kết thúc lượt tìm kiếm, đổi phần tử ở `i` với phần tử ở `min_index` (nếu hai vị trí khác nhau).
- **B6:** Lặp lại cho đến khi list được sắp xếp; thực hiện với cả hai bản sao.
- **B7:** So sánh hai bản sao theo từng vị trí. Có vị trí khác nhau thì trả `False`; nếu tất cả bằng nhau thì trả `True`.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B{Hai giỏ cùng độ dài?}
    B -- Không --> C[Trả về False]
    B -- Có --> D[Sao chép hai giỏ]
    D --> E[Chọn vị trí i trong đoạn chưa sắp xếp]
    E --> F[Tìm phần tử nhỏ nhất từ i đến cuối]
    F --> G[Đổi phần tử nhỏ nhất về vị trí i]
    G --> H{Còn đoạn chưa sắp xếp?}
    H -- Có --> E
    H -- Không --> I[So sánh hai bản sao theo từng vị trí]
    I --> J{Có vị trí khác nhau?}
    J -- Có --> K[Trả về False]
    J -- Không --> L[Trả về True]
```

## 4. Số phép so sánh và đo thời gian

### Cách đo

- Đếm phép so sánh giữa hai mã SKU trong lúc sắp xếp và lúc so sánh hai list đã sắp xếp. Không tính phép kiểm tra độ dài, chỉ số vòng lặp hoặc thao tác đổi chỗ.
- Với insertion sort, tính cả lần so sánh cuối cùng làm điều kiện dừng khi phần tử bên trái không lớn hơn phần tử cần chèn.
- Với selection sort, mỗi lần so sánh phần tử đang xét với phần tử nhỏ nhất tạm thời được tính là một phép so sánh.
- Mỗi con số là tổng của cả hai giỏ và bước so sánh hai bản sao. Các cặp giỏ trong phép đo đều có cùng nội dung nên bước so sánh cuối đi hết `n` vị trí.
- **Gần có thứ tự:** tạo list SKU tăng dần; giỏ thứ hai đổi chỗ một cặp phần tử kề nhau ở giữa list.
- **Xáo trộn:** tạo hai bản sao của list SKU rồi xáo trộn bằng `random.Random(20261222)` và `random.Random(20261223)`. Hạt giống được cố định để có thể lặp lại phép đo.
- Thời gian dùng `timeit.repeat(repeat=5, number=1)`, lấy lần chạy nhanh nhất trong 5 lần. Đơn vị trong bảng là giây cho một lần đối soát hai giỏ.

### Kết quả đo

| Loại giỏ | Số món mỗi giỏ | v1: phép so sánh | v1: thời gian (giây) | v2: phép so sánh | v2: thời gian (giây) |
|---|---:|---:|---:|---:|---:|
| Gần có thứ tự | 500 | 1.499 | 0,000106 | 250.000 | 0,011894 |
| Gần có thứ tự | 1.000 | 2.999 | 0,000230 | 1.000.000 | 0,048021 |
| Gần có thứ tự | 2.000 | 5.999 | 0,000479 | 4.000.000 | 0,195957 |
| Xáo trộn | 500 | 128.990 | 0,010726 | 250.000 | 0,012117 |
| Xáo trộn | 1.000 | 509.693 | 0,045748 | 1.000.000 | 0,048993 |
| Xáo trộn | 2.000 | 2.036.492 | 0,201722 | 4.000.000 | 0,215394 |

**Máy đo:** Python 3.13.5, Linux x86_64 (kernel 6.18.64), CPU AMD EPYC 9V74, môi trường được cấp 3 CPU logic. Thời gian phụ thuộc máy và môi trường chạy, vì vậy nên dùng để so sánh tương đối trên cùng máy, không xem là cam kết thời gian cho mọi máy.

### Nhận xét

- Với giỏ gần có thứ tự, số phép so sánh của v1 tăng gần tuyến tính: từ 1.499 lên 5.999 khi số món tăng từ 500 lên 2.000. V2 tăng từ 250.000 lên 4.000.000 vì selection sort vẫn quét các đoạn chưa sắp xếp.
- Với giỏ xáo trộn, v1 cũng phải dịch chuyển nhiều phần tử nên số phép so sánh tăng gần theo bình phương. Tuy vậy, ở phép đo này v1 vẫn cần ít phép so sánh và có thời gian thấp hơn v2.
- Kiểm tra riêng bẫy 5 với 3.000 món, hai giỏ chỉ đổi chỗ một cặp kề nhau: v1 cần **8.999 phép so sánh**. Gọi `compare_carts` 20 lần mất khoảng **0,0152 giây**, nhỏ hơn giới hạn 1 giây của đề.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 — Insertion Sort | Giải pháp 2 — Selection Sort |
|---|---|---|
| Thời gian (Big-O tốt nhất và xấu nhất) | Tốt nhất `O(n)` khi list đã có thứ tự; xấu nhất `O(n^2)` khi list ngược thứ tự. Trường hợp trung bình `O(n^2)`. | Tốt nhất và xấu nhất đều `O(n^2)` vì luôn phải tìm phần tử nhỏ nhất trong đoạn còn lại. |
| Bộ nhớ phụ | `O(n)` để giữ hai bản sao; bản thân insertion sort dùng `O(1)` bộ nhớ phụ. | `O(n)` để giữ hai bản sao; bản thân selection sort dùng `O(1)` bộ nhớ phụ. |
| Kết quả đo | Rất tốt với giỏ gần có thứ tự; ở giỏ xáo trộn vẫn ít phép so sánh hơn trong số liệu đo. | Số phép so sánh lớn và gần như không đổi theo mức độ có thứ tự của dữ liệu. |
| Dễ đọc, dễ bảo trì | Dễ hiểu: lấy một phần tử rồi chèn vào đúng vị trí ở phần đã sắp xếp. Cần chú ý điều kiện dịch chuyển để không bỏ sót phần tử trùng. | Dễ theo dõi: mỗi lượt tìm phần tử nhỏ nhất rồi đổi chỗ. Số vòng lặp rõ ràng, nhưng luôn quét hết phần còn lại. |
| Phù hợp bối cảnh | **Phù hợp hơn** vì dữ liệu kho phần lớn gần có thứ tự; đạt yêu cầu đo 3.000 món và 20 lần đối soát dưới 1 giây. | Kém phù hợp hơn với hàng triệu lượt đối soát vì tốn `O(n^2)` phép so sánh ngay cả khi giỏ gần được sắp xếp. |

## 6. Lựa chọn cho `compare_carts`

Chọn **giải pháp 1 — insertion sort** cho `compare_carts`.

Lý do chính là dữ liệu thực tế được mô tả là phần lớn đã gần xếp theo mã. Insertion sort tận dụng đặc điểm đó và phép đo 3.000 món cho thấy 20 lần đối soát mất khoảng 0,0152 giây, đạt yêu cầu dưới 1 giây. Selection sort vẫn cần hàng triệu phép so sánh dù hai giỏ gần như đã có thứ tự.

**Nếu giỏ luôn xáo trộn thì lựa chọn có đổi không?** Không đổi trong hai giải pháp đang so sánh. Khi xáo trộn, cả hai đều có thời gian `O(n^2)`; số liệu đo cho thấy insertion sort vẫn cần ít phép so sánh hơn và nhanh hơn một chút. Tuy nhiên, lợi thế rất lớn của insertion sort trên dữ liệu gần có thứ tự sẽ không còn. Nếu hệ thống thực tế luôn xáo trộn, nên cân nhắc một thuật toán `O(n log n)` nếu nội dung môn học cho phép; trong phạm vi hai thuật toán của bài này, vẫn chọn insertion sort.

## 7. Chạy tay — dòng thứ hai của kịch bản

Dữ liệu cần đối soát:

```text
cart_a = [SKU101, SKU101, SKU203]
cart_b = [SKU101, SKU203, SKU203]
```

Hai giỏ cùng 3 món nên không bị loại ở bước kiểm tra độ dài. Hai giỏ có mã giống nhau nhưng số lần xuất hiện khác nhau.

### Giải pháp 1 — Insertion Sort

**Sắp xếp `cart_a`:**

| Lượt | Phần tử lấy ra | So sánh | Trạng thái list |
|---|---|---|---|
| i = 1 | SKU101 | SKU101 > SKU101? Sai (1 phép) | `[SKU101, SKU101, SKU203]` |
| i = 2 | SKU203 | SKU101 > SKU203? Sai (1 phép) | `[SKU101, SKU101, SKU203]` |

Số phép so sánh lúc sắp xếp `cart_a`: **2**.

**Sắp xếp `cart_b`:**

| Lượt | Phần tử lấy ra | So sánh | Trạng thái list |
|---|---|---|---|
| i = 1 | SKU203 | SKU101 > SKU203? Sai (1 phép) | `[SKU101, SKU203, SKU203]` |
| i = 2 | SKU203 | SKU203 > SKU203? Sai (1 phép) | `[SKU101, SKU203, SKU203]` |

Số phép so sánh lúc sắp xếp `cart_b`: **2**.

Sau khi sắp xếp:

```text
copy_a = [SKU101, SKU101, SKU203]
copy_b = [SKU101, SKU203, SKU203]
```

So sánh hai bản sao: vị trí 0 bằng nhau (phép so sánh thứ 1); vị trí 1 khác nhau (`SKU101` và `SKU203`, phép so sánh thứ 2) nên dừng và trả về `False`.

**Tổng số phép so sánh: 2 + 2 + 2 = 6.** Kết quả: `Lệch món: cần đồng bộ lại`.

### Giải pháp 2 — Selection Sort

**Sắp xếp `cart_a`:**

- Lượt `i = 0`: lấy SKU101 làm nhỏ nhất tạm thời. So sánh phần tử thứ hai SKU101 với SKU101 (không nhỏ hơn, phép 1); so sánh SKU203 với SKU101 (không nhỏ hơn, phép 2). Không đổi chỗ.
- Lượt `i = 1`: so sánh SKU203 với SKU101 (không nhỏ hơn, phép 3). Không đổi chỗ.
- Kết quả: `[SKU101, SKU101, SKU203]`; có **3** phép so sánh lúc sắp xếp.

**Sắp xếp `cart_b`:**

- Lượt `i = 0`: lấy SKU101 làm nhỏ nhất tạm thời. So sánh SKU203 với SKU101 (phép 1), rồi SKU203 còn lại với SKU101 (phép 2). Không đổi chỗ.
- Lượt `i = 1`: so sánh SKU203 với SKU203 (phép 3). Không đổi chỗ.
- Kết quả: `[SKU101, SKU203, SKU203]`; có **3** phép so sánh lúc sắp xếp.

So sánh hai bản sao: vị trí 0 bằng nhau (phép 1); vị trí 1 khác nhau (phép 2), nên trả về `False`.

**Tổng số phép so sánh: 3 + 3 + 2 = 8.** Kết quả: `Lệch món: cần đồng bộ lại`.

### Kết luận chạy tay

Cả hai cách đều phát hiện đúng giỏ bị lệch số lần xuất hiện, nhưng insertion sort cần 6 phép so sánh còn selection sort cần 8 phép so sánh trên ví dụ này. Cả hai thao tác trên bản sao nên giữ nguyên thứ tự hai list ban đầu.
