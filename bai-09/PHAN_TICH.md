# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output




| Hàm                       | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ                                                                                       | Trả về trong các bẫy                                                                                                                                                                                                                                         |
| -------------------------- | ---------------------------- | ----------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `parse_hour(text)`         | `text` (`str`)               | `int` trong `0..23` (kể cả có khoảng trắng hai đầu như `" 09:05 "` -> `9`)                          | `None` nếu không phải `str`, rỗng, sai dạng `"HH:MM"` (`"9:05"`, `"ab:cd"`, dư `:`), không phải chữ số ASCII, giờ ngoài `0..23` (`"24:10"`), hoặc phút ngoài `0..59` (`"07:60"`)                                                                  |
| `count_by_hour(times)`     | `times` (`list[str]`)        | `(counts, invalid)` với `counts` là `list` 24 số nguyên (`0..23`), `invalid` là số dòng lỗi (`int`) | `times = []` -> `([0]*24, 0)`; toàn lỗi -> `([0]*24, len(times))`; có dòng lỗi xen kẽ -> bỏ qua khi đếm và tăng `invalid`                                                                                                                             |
| `peak_hour_message(times)` | `times` (`list[str]`)        | Chuỗi thông báo khung giờ cao điểm (`HH:00-HH:59`) và số đơn (câu chữ theo quy ước mục 2.3)  | `times = []` hoặc toàn lỗi (`max == 0`) -> thông báo không có đơn hợp lệ; đồng hạng (`08` và `13` cùng 2 đơn) -> chọn giờ sớm nhất (hoặc liệt kê theo quy ước); giờ biên `00`, `23` -> định dạng đủ 2 chữ số (`00:00-00:59`) |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử




| Giờ     | Số đơn |
| -------- | --------- |
| 9 (`09`) | 1         |
| 13       | 2         |
| 20       | 3         |
| 21       | 2         |

## 3. Các bước kiểm tra trong parse_hour

## 4. Mã giả của peak_hour_message


HÀM peak_hour_message(times):
          counts, invalid <- count_by_hour(times)

```
best_hour <- -1
           best_count <- 0
           VỚI h TỪ 0 ĐẾN 23:
                  NẾU counts[h] > best_count:   // dùng '>' để ưu tiên giờ sớm nhất khi đồng         hạng
                  best_count <- counts[h]
best_hour <- h
```


```
NẾU best_count == 0:
                  TRẢ VỀ "Chưa có đơn hàng hợp lệ."   // chỉnh theo đúng mẫu câu của đề (mục 2.3)
```


```
hh <- định_dạng_2_chữ_số(best_hour)
          TRẢ VỀ chuỗi thông báo khung giờ hh:00-hh:59 với best_count đơn (và invalid dòng lỗi nếu đề yêu cầu)
```


## 5. Độ phức tạp




| Hàm                | Thời gian                                 | Bộ nhớ phụ                             |
| ------------------- | ------------------------------------------ | ----------------------------------------- |
| `parse_hour`        | `O(1)` (hoặc `O(m)` với `m = len(text)`) | `O(1)` (hoặc `O(m)` sau `.strip()`)      |
| `count_by_hour`     | `O(n)`                                     | `O(1)` (mảng cố định 24 ô)           |
| `peak_hour_message` | `O(n)`                                     | `O(1)` (mảng 24 ô và các biến đếm) |

So với cách lưu tất cả các giờ rồi sắp xếp:

Lưu danh sách giờ hợp lệ rồi sort mất thời gian O(n log n) và bộ nhớ phụ O(n); dùng mảng đếm 24 ô đạt thời gian tuyến tính O(n) và bộ nhớ phụ hằng số O(1), nhanh hơn và nhẹ hơn hẳn khi số đơn n lớn.


## 6. Thêm khung giờ vắng nhất

Hai trường hợp cần làm rõ theo nghiệp vụ:

- Tính trên cả 24 giờ (0..23): Mọi giờ chưa có đơn đều có counts[h] == 0, nên giờ vắng nhất sẽ là các giờ 0 đơn (dùng < từ 0..23 sẽ ra 00:00-00:59, hoặc liệt kê toàn bộ các giờ bằng 0).

- Tính trên các khung giờ có đơn (counts[h] > 0): Chỉ xét các ô counts[h] > 0 để tìm min\_count (trong ví dụ chạy thử trên, vắng nhất trong các giờ có đơn là 09:00-09:59 với 1 đơn).

Trường hợp không có đơn hợp lệ (best\_count == 0): Vẫn trả về thông báo không có đơn hợp lệ ngay từ đầu trước khi tính giờ cao điểm / vắng nhất.
