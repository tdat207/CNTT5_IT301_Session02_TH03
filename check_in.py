"""Nghiệp vụ danh sách hành khách check-in chuyến VJ123 của Vietjet Air.

Mỗi hành khách là một list: [mã đặt chỗ, họ tên, hành lý ký gửi (kg)].
Danh sách luôn được xếp tăng dần theo mã đặt chỗ.
"""

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20


def make_passengers():
    """Có sẵn. Trả về bản sao danh sách mẫu (đã xếp tăng dần theo mã)."""
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    """Có sẵn. "AB123 | Nguyễn Minh An | 15 kg"."""
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    """Đổi mã về chữ in hoa, bỏ khoảng trắng hai đầu; mã hợp lệ gồm đúng 2 chữ cái rồi 3 chữ số.
    Sai báo ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")."""
    s = text.strip().upper()
    if len(s) != 5:
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    for c in s[0:2]:
        if c < "A" or c > "Z":
            raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    for c in s[2:5]:
        if c < "0" or c > "9":
            raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return s


def parse_count(text):
    """Đổi chuỗi thành số nguyên dương; sai báo ValueError("Số hành khách phải là số nguyên dương")."""
    s = text.strip()
    if s == "":
        raise ValueError("Số hành khách phải là số nguyên dương")
    for c in s:
        if c < "0" or c > "9":
            raise ValueError("Số hành khách phải là số nguyên dương")
    n = int(s)
    if n <= 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return n


def first_k(passengers, k):
    """List k hành khách đầu (ít hơn k thì trả tất cả); không làm đổi passengers."""
    res = []
    limit = k
    if limit > len(passengers):
        limit = len(passengers)
    for i in range(limit):
        res.append(passengers[i][:])
    return res


def last_k(passengers, k):
    """List k hành khách cuối, giữ thứ tự (ít hơn k thì trả tất cả); không làm đổi passengers."""
    res = []
    start = len(passengers) - k
    if start < 0:
        start = 0
    for i in range(start, len(passengers)):
        res.append(passengers[i][:])
    return res


def find_linear(passengers, code):
    """Tìm tuần tự từ đầu tới cuối. Trả về (hành khách hoặc None, số lần so sánh mã)."""
    ma = code.strip().upper()
    dem = 0
    for p in passengers:  # duyệt hết danh sách khi không thấy nên O(n)
        dem += 1
        if p[0] == ma:
            return p, dem
    return None, dem


def find_early_stop(passengers, code):
    """Tìm từ đầu, dựa vào danh sách đã xếp: gặp mã lớn hơn code thì dừng ngay vì phía sau không thể có.
    Trả về (hành khách hoặc None, số lần so sánh mã; mỗi phần tử xét là một lần)."""
    ma = code.strip().upper()
    dem = 0
    for p in passengers:  # danh sách đã tăng dần nên gặp mã lớn hơn thì dừng sớm
        dem += 1
        if p[0] == ma:
            return p, dem
        if p[0] > ma:
            return None, dem
    return None, dem


def check_in(passengers, code_text, name, kg_text):
    """Thêm hành khách vào đúng vị trí để danh sách vẫn tăng dần theo mã; trả về vị trí (đếm từ 1).
    Lỗi (danh sách giữ nguyên): thông báo của normalize_code, "Mã đặt chỗ <MÃ> đã check-in",
    "Họ tên không được để trống", "Hành lý phải là số nguyên từ 0 đến 40 kg"."""
    ma = normalize_code(code_text)
    p, _ = find_early_stop(passengers, ma)
    if p is not None:
        raise ValueError(f"Mã đặt chỗ {ma} đã check-in")
    ten = name.strip()
    if ten == "":
        raise ValueError("Họ tên không được để trống")
    s_kg = kg_text.strip()
    if s_kg == "":
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")
    for c in s_kg:
        if c < "0" or c > "9":
            raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")
    kg = int(s_kg)
    if kg < 0 or kg > 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")
    pos = 0
    while pos < len(passengers) and passengers[pos][0] < ma:  # tìm vị trí chèn O(n)
        pos += 1
    passengers.insert(pos, [ma, ten, kg])  # chèn dịch các phần tử sau O(n)
    return pos + 1


def baggage_stats(passengers):
    """Trả về (tổng kg hành lý, số hành khách có hành lý vượt BAGGAGE_LIMIT kg). Bộ nhớ phụ O(1): không tạo list phụ."""
    tong = 0
    vuot = 0
    for p in passengers:  # chỉ dùng 2 biến đếm nên bộ nhớ phụ O(1)
        tong += p[2]
        if p[2] > BAGGAGE_LIMIT:
            vuot += 1
    return tong, vuot
