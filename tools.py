from langchain_core.tools import tool


# =========================================================
# MOCK DATA - Dữ liệu giả lập hệ thống du lịch
# =========================================================

FLIGHTS_DB = {
    ("Hà Nội", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "07:20", "price": 1_450_000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "14:00", "arrival": "15:20", "price": 2_800_000, "class": "business"},
        {"airline": "VietJet Air", "departure": "08:30", "arrival": "09:50", "price": 890_000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "11:00", "arrival": "12:20", "price": 1_200_000, "class": "economy"},
    ],
    ("Hà Nội", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "07:00", "arrival": "09:15", "price": 2_100_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "10:00", "arrival": "12:15", "price": 1_350_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "16:00", "arrival": "18:15", "price": 1_100_000, "class": "economy"},
    ],
    ("Hà Nội", "Hồ Chí Minh"): [
        {"airline": "Vietnam Airlines", "departure": "06:00", "arrival": "08:10", "price": 1_600_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "07:30", "arrival": "09:40", "price": 950_000, "class": "economy"},
        {"airline": "Bamboo Airways", "departure": "12:00", "arrival": "14:10", "price": 1_300_000, "class": "economy"},
        {"airline": "Vietnam Airlines", "departure": "18:00", "arrival": "20:10", "price": 3_200_000, "class": "business"},
    ],
    ("Hồ Chí Minh", "Đà Nẵng"): [
        {"airline": "Vietnam Airlines", "departure": "09:00", "arrival": "10:20", "price": 1_300_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "13:00", "arrival": "14:20", "price": 780_000, "class": "economy"},
    ],
    ("Hồ Chí Minh", "Phú Quốc"): [
        {"airline": "Vietnam Airlines", "departure": "08:00", "arrival": "09:00", "price": 1_100_000, "class": "economy"},
        {"airline": "VietJet Air", "departure": "15:00", "arrival": "16:00", "price": 650_000, "class": "economy"},
    ],
}

HOTELS_DB = {
    "Đà Nẵng": [
        {"name": "Mường Thanh Luxury", "stars": 5, "price_per_night": 1_800_000, "area": "Mỹ Khê", "rating": 4.5},
        {"name": "Sala Danang Beach", "stars": 4, "price_per_night": 1_200_000, "area": "Mỹ Khê", "rating": 4.3},
        {"name": "Fivitel Danang", "stars": 3, "price_per_night": 650_000, "area": "Sơn Trà", "rating": 4.1},
        {"name": "Memory Hostel", "stars": 2, "price_per_night": 250_000, "area": "Hải Châu", "rating": 4.6},
        {"name": "Christina's Homestay", "stars": 2, "price_per_night": 350_000, "area": "An Thượng", "rating": 4.7},
    ],
    "Phú Quốc": [
        {"name": "Vinpearl Resort", "stars": 5, "price_per_night": 3_500_000, "area": "Bãi Dài", "rating": 4.4},
        {"name": "Sol by Meliá", "stars": 4, "price_per_night": 1_500_000, "area": "Bãi Trường", "rating": 4.2},
        {"name": "Lahana Resort", "stars": 3, "price_per_night": 800_000, "area": "Dương Đông", "rating": 4.0},
        {"name": "9Station Hostel", "stars": 2, "price_per_night": 200_000, "area": "Dương Đông", "rating": 4.5},
    ],
    "Hồ Chí Minh": [
        {"name": "Rex Hotel", "stars": 5, "price_per_night": 2_800_000, "area": "Quận 1", "rating": 4.3},
        {"name": "Liberty Central", "stars": 4, "price_per_night": 1_400_000, "area": "Quận 1", "rating": 4.1},
        {"name": "Cochin Zen Hotel", "stars": 3, "price_per_night": 550_000, "area": "Quận 3", "rating": 4.4},
        {"name": "The Common Room", "stars": 2, "price_per_night": 180_000, "area": "Quận 1", "rating": 4.6},
    ],
}


def format_currency(amount: int) -> str:
    return f"{amount:,}đ".replace(",", ".")


@tool
def search_flights(origin: str, destination: str) -> str:
    """
    Tìm kiếm các chuyến bay giữa hai thành phố.

    Tham số:
    - origin: thành phố khởi hành (VD: 'Hà Nội', 'Hồ Chí Minh')
    - destination: thành phố đến (VD: 'Đà Nẵng', 'Phú Quốc')

    Trả về danh sách chuyến bay với hãng, giờ bay, giá vé.
    Nếu không tìm thấy tuyến bay, trả về thông báo không có chuyến.
    """
    route = (origin, destination)
    flights = FLIGHTS_DB.get(route)

    reversed_route = False
    if not flights:
        reverse = (destination, origin)
        flights = FLIGHTS_DB.get(reverse)
        if flights:
            reversed_route = True

    if not flights:
        return f"Không tìm thấy chuyến bay từ {origin} đến {destination}."

    sorted_flights = sorted(flights, key=lambda x: x["price"])

    lines = []
    if reversed_route:
        lines.append(
            f"Không có dữ liệu chiều {origin} -> {destination}, đang hiển thị tuyến ngược {destination} -> {origin}:"
        )
    else:
        lines.append(f"Danh sách chuyến bay từ {origin} đến {destination}:")

    for idx, flight in enumerate(sorted_flights, start=1):
        lines.append(
            f"{idx}. {flight['airline']} | "
            f"{flight['departure']} - {flight['arrival']} | "
            f"{flight['class']} | "
            f"{format_currency(flight['price'])}"
        )

    return "\n".join(lines)


@tool
def search_hotels(destination: str, max_price: int) -> str:
    """
    Tìm kiếm khách sạn tại điểm đến theo ngân sách tối đa mỗi đêm.

    Tham số:
    - destination: thành phố cần ở (VD: 'Đà Nẵng', 'Phú Quốc')
    - max_price: giá tối đa mỗi đêm (VNĐ)

    Trả về danh sách khách sạn đã được lọc và sắp xếp.
    """
    hotels = HOTELS_DB.get(destination)

    if not hotels:
        return f"Không tìm thấy dữ liệu khách sạn tại {destination}."

    filtered_hotels = [hotel for hotel in hotels if hotel["price_per_night"] <= max_price]

    if not filtered_hotels:
        return f"Không tìm thấy khách sạn tại {destination} với ngân sách tối đa {format_currency(max_price)}/đêm."

    # ưu tiên rating cao hơn, nếu bằng thì giá thấp hơn
    sorted_hotels = sorted(filtered_hotels, key=lambda x: (-x["rating"], x["price_per_night"]))

    lines = [f"Khách sạn phù hợp tại {destination} (tối đa {format_currency(max_price)}/đêm):"]
    for idx, hotel in enumerate(sorted_hotels, start=1):
        lines.append(
            f"{idx}. {hotel['name']} | "
            f"{hotel['stars']} sao | "
            f"Khu vực: {hotel['area']} | "
            f"Rating: {hotel['rating']} | "
            f"{format_currency(hotel['price_per_night'])}/đêm"
        )

    return "\n".join(lines)


@tool
def calculate_budget(total_budget: int, expenses: str) -> str:
    """
    Tính toán ngân sách còn lại sau khi trừ các khoản chi phí.

    Tham số:
    - total_budget: tổng ngân sách ban đầu (VNĐ)
    - expenses: chuỗi mô tả các khoản chi, mỗi khoản cách nhau bởi dấu phẩy,
      định dạng 'tên_khoản:số_tiền'
      VD: 've_may_bay:890000,khach_san:650000'

    Trả về bảng chi tiết các khoản chi và số tiền còn lại.
    Nếu vượt ngân sách, cảnh báo rõ ràng số tiền bị thiếu.
    """
    try:
        expense_items = {}
        raw_items = [item.strip() for item in expenses.split(",") if item.strip()]

        if not raw_items:
            return "Lỗi: chưa có khoản chi nào để tính ngân sách."

        for item in raw_items:
            if ":" not in item:
                return f"Lỗi định dạng khoản chi: '{item}'. Đúng định dạng phải là ten_khoan:so_tien"

            name, value = item.split(":", 1)
            name = name.strip()
            value = value.strip()

            if not name:
                return f"Lỗi định dạng khoản chi: '{item}'. Tên khoản chi không được để trống."

            if not value.isdigit():
                return f"Lỗi định dạng số tiền ở khoản '{name}': '{value}'. Chỉ nhập số, ví dụ 890000"

            expense_items[name] = int(value)

        total_expense = sum(expense_items.values())
        remaining = total_budget - total_expense

        lines = ["Bảng chi phí:"]
        for name, amount in expense_items.items():
            pretty_name = name.replace("_", " ").title()
            lines.append(f"- {pretty_name}: {format_currency(amount)}")

        lines.append("---")
        lines.append(f"Tổng chi: {format_currency(total_expense)}")
        lines.append(f"Ngân sách: {format_currency(total_budget)}")

        if remaining >= 0:
            lines.append(f"Còn lại: {format_currency(remaining)}")
        else:
            lines.append(f"Vượt ngân sách {format_currency(abs(remaining))}! Cần điều chỉnh.")

        return "\n".join(lines)

    except Exception as e:
        return f"Lỗi khi tính ngân sách: {str(e)}"