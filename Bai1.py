from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

# Sửa lại Path Parameter bằng cách thêm dấu {}
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    for product in products:
        # FastAPI tự động ép kiểu dữ liệu từ URL thành int dựa trên type hint (product_id: int)
        if product["id"] == product_id:
            return product
            
    # Xử lý trường hợp không tìm thấy sản phẩm
    return {
        "message": "Không tìm thấy sản phẩm"
    }