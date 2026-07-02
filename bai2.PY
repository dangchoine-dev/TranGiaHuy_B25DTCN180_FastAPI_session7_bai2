from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app = FastAPI()
orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]
class StatusUpdate(BaseModel):
    status: str
@app.get("/orders/{order_id}")
def get_order(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return order
    raise HTTPException(status_code=404, detail="Order not found")
@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = None
    for o in orders_db:
        if o["id"] == order_id:
            order = o
    if order == None:
        raise HTTPException(status_code=404, detail="Order not found")
    if data.status not in ["PENDING", "SHIPPING", "DELIVERED"]:
        raise HTTPException(status_code=400, detail="Trạng thái không hợp lệ")
    order["status"] = data.status
    return {
        "message": "Cập nhật thành công",
        "data": order
    }
# STT 1
# dữ liệu gửi lên PUT /orders/999/status với status = "SHIPPING"
# kết quả hiện tại 200 OK
# kết quả đúng 404 Not Found
# lỗi phát hiện Không trả lỗi khi không tìm thấy đơn hàng
# STT 2
# dữ liệu gửi lên PUT /orders/1/status với status = "TRONG_SANG"
# kết quả hiện tại 200 OK {"error":"Trạng thái không hợp lệ"}
# kết quả đúng 400 Bad Request
# lỗi phát hiện Trả sai mã HTTP khi trạng thái không hợp lệ