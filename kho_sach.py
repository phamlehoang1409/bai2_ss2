SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    return [book[:] for book in SAMPLE_BOOKS]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def format_book(book):
    return f"{book[0]} | {book[1]} | tồn {book[2]} | {money(book[3])}"


def parse_positive(text, message):
    text = text.strip()
    if not text.isdigit() or int(text) == 0:
        raise ValueError(message)
    return int(text)


def stock_summary(books):
    qty = 0
    val = 0
    for b in books:
        qty += b[2]
        val += b[2] * b[3]
    return len(books), qty, val


def find_book(books, code):
    target = code.strip().upper()
    for b in books:
        if b[0] == target:
            return b
    return None


def add_stock(book, qty_text):
    book[2] += parse_positive(str(qty_text), "Số lượng phải là số nguyên dương")
    return book[2]


def add_book(books, code, title, price_text, qty_text):
    code = code.strip().upper()
    if not code:
        raise ValueError("Mã sách không được để trống")
    if find_book(books, code) is not None:
        raise ValueError(f"Mã sách {code} đã có trong kho")
    title = title.strip()
    if not title:
        raise ValueError("Tên sách không được để trống")
    price = parse_positive(str(price_text), "Giá bán phải là số nguyên dương")
    qty = parse_positive(str(qty_text), "Số lượng phải là số nguyên dương")
    book = [code, title, qty, price]
    books.append(book)
    return book


def sell_book(books, code, qty_text):
    code = code.strip().upper()
    book = find_book(books, code)
    if book is None:
        raise ValueError(f"Mã sách {code} không có trong kho")
    qty = parse_positive(str(qty_text), "Số lượng phải là số nguyên dương")
    if qty > book[2]:
        raise ValueError(f"Không đủ sách: còn {book[2]} cuốn")
    book[2] -= qty
    return book


def top_stock(books, k):
    temp = books[:]
    result = []
    while len(result) < k and len(temp) > 0:
        best = temp[0]
        for b in temp:
            if b[2] > best[2]:
                best = b
        result.append(best)
        temp.remove(best)
    return result
