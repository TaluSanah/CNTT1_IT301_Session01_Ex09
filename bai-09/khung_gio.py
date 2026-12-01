"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""
def parse_hour(text):
    if not isinstance(text, str):
        return None
    s = text.strip()
    if len(s) != 5 or s[2] != ":":
        return None
    hh, mm = s[:2], s[3:]
    if not (hh.isascii() and hh.isdigit() and mm.isascii() and mm.isdigit()):
        return None
    hour, minute = int(hh), int(mm)
    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return hour
    return None


def count_by_hour(times):
    counts = [0] * 24
    invalid = 0
    for item in times:
        hour = parse_hour(item)
        if hour is None:
            invalid += 1
        else:
            counts[hour] += 1
    return counts, invalid


def peak_hour_message(times):
    counts, invalid = count_by_hour(times)
    best_hour = 0
    best_count = 0
    for h in range(24):
        if counts[h] > best_count:
            best_count = counts[h]
            best_hour = h
    if best_count == 0:
        return "Không có đơn hàng hợp lệ."
    return f"Khung giờ cao điểm: {best_hour:02d}:00-{best_hour:02d}:59 ({best_count} đơn, {invalid} dòng lỗi)"

if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))
