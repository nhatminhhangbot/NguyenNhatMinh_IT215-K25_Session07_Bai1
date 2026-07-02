"""
- Test case 1: 
    + Dữ liệu gửi lên: order_id = 999
    + Kết quả hiện tại (Mã HTTP + Body): HTTP 200 OK, {"message": "Order not found"}
    + Kết quả đúng mong muốn: HTTP 404 Not Found, {"detail": "Order not found"}
    + Lỗi phát hiện: Trả sai HTTP Status Code khi không tìm thấy dữ liệu, gây khó khăn cho việc xử lý logic ở phía Client.
- Test case 2:
    + Dữ liệu gửi lên: order_id = 1
    + Kết quả hiện tại (Mã HTTP + Body): HTTP 200 OK, {"id": 1, "customer_name": "Nguyen Van A", "total_amount": 1500000.0, "profit_margin": 0.25, "supplier_id": "SUP_DELL_01"}
    + Kết quả đúng mong muốn: HTTP 200 OK, {"id": 1, "customer_name": "Nguyen Van A", "total_amount": 1500000.0}
    + Lỗi phát hiện: Lộ các trường dữ liệu nhạy cảm của nội bộ (profit_margin và supplier_id) ra API công khai.
"""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
app = FastAPI()

orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,
        "supplier_id": "SUP_DELL_01"
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,
        "supplier_id": "SUP_LOGI_02"
    }
]


class OrderResponse(BaseModel):
    id: int
    customer_name: str
    total_amount: float


class OrderInternal(BaseModel):
    id: int
    customer_name: str
    total_amount: float
    profit_margin: float
    supplier_id: str


@app.get("/orders/{order_id}", response_model=OrderResponse, status_code=status.HTTP_200_OK)
def get_order_detail(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return order
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Order not found")
