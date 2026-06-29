# Báo cáo phân tích 
# - Input: Danh sách sinh viên students
# - Output: JSON gồm message và data
# - Diều kiện  status == "active"
# - Các bước xử lý: 
#     1. Nhận request từ frontend.
#     2. Lọc danh sách students theo điều kiện status == "active".
#     3. Nếu không  trả về "Không có sinh viên đang học", "data": [] .
#     4. Nếu có trả về "Danh sách sinh viên đang học".

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_active_students():
    active_students = [stu for stu in students if stu["status"] == "active"]
    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }
