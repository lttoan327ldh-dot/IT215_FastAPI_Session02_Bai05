

# ────────────────────────────────────────────
# THIẾT KẾ ROUTING
# ────────────────────────────────────────────

# Method  │ Endpoint                  │ Mục đích
# ────────┼───────────────────────────┼────────────────────────────────
# GET     │ /students                 │ Lấy toàn bộ danh sách sinh viên
# GET     │ /students/detail          │ Xem chi tiết sinh viên đầu tiên (mẫu)
# POST    │ /students                 │ Thêm sinh viên mới
# PUT     │ /students/update          │ Cập nhật thông tin sinh viên
# DELETE  │ /students/delete          │ Xóa sinh viên
# GET     │ /students/statistics      │ Thống kê tổng quan
# ── Mở rộng ──────────────────────────────────────────────────────────
# GET     │ /students/active          │ Danh sách sinh viên đang học
# GET     │ /students/honor-roll      │ Danh sách sinh viên xuất sắc (GPA >= 8.5)


# ────────────────────────────────────────────
# TRIỂN KHAI CODE
# ────────────────────────────────────────────

from fastapi import FastAPI

app = FastAPI(
    title="Student Management API",
    description="Hệ thống quản lý sinh viên — CNTT5",
    version="1.0.0"
)

# Dữ liệu mẫu
students = [
    {"id": 1, "name": "An",    "major": "CNTT", "gpa": 8.5, "status": "active"},
    {"id": 2, "name": "Binh",  "major": "KTPM", "gpa": 7.2, "status": "inactive"},
    {"id": 3, "name": "Cuong", "major": "CNTT", "gpa": 9.1, "status": "active"},
    {"id": 4, "name": "Dung",  "major": "MMT",  "gpa": 6.8, "status": "active"},
    {"id": 5, "name": "Em",    "major": "KTPM", "gpa": 8.9, "status": "active"},
]


# ── 1. Lấy toàn bộ danh sách ─────────────────
@app.get("/students")
def get_all_students():
    return {
        "message": "Danh sách sinh viên",
        "data": students
    }


# ── 2. Xem chi tiết (mẫu: sv đầu tiên) ───────
@app.get("/students/detail")
def get_student_detail():
    # Chưa dùng path parameter → trả về sv đầu tiên làm ví dụ
    if not students:
        return {"message": "Không có sinh viên nào", "data": None}
    return {
        "message": "Chi tiết sinh viên",
        "data": students[0]
    }


# ── 3. Thêm sinh viên mới ─────────────────────
@app.post("/students")
def create_student():
    # Chưa dùng request body → mô phỏng thêm sv mới
    return {
        "message": "Đã thêm sinh viên mới thành công",
        "note": "Tính năng nhập dữ liệu sẽ bổ sung ở session sau (Request Body)"
    }


# ── 4. Cập nhật thông tin sinh viên ──────────
@app.put("/students/update")
def update_student():
    return {
        "message": "Đã cập nhật thông tin sinh viên thành công",
        "note": "Tính năng chỉnh sửa sẽ bổ sung ở session sau (Path Parameter + Body)"
    }


# ── 5. Xóa sinh viên ──────────────────────────
@app.delete("/students/delete")
def delete_student():
    return {
        "message": "Đã xóa sinh viên thành công",
        "note": "Tính năng xóa theo ID sẽ bổ sung ở session sau (Path Parameter)"
    }


# ── 6. Thống kê tổng quan ─────────────────────
@app.get("/students/statistics")
def get_statistics():
    total       = len(students)
    active      = len([s for s in students if s["status"] == "active"])
    inactive    = total - active
    avg_gpa     = round(sum(s["gpa"] for s in students) / total, 2) if total else 0

    return {
        "message": "Thống kê sinh viên",
        "data": {
            "total":    total,
            "active":   active,
            "inactive": inactive,
            "avg_gpa":  avg_gpa
        }
    }


# ── 7. Mở rộng: Sinh viên đang học ───────────
@app.get("/students/active")
def get_active_students():
    active_list = [s for s in students if s["status"] == "active"]
    if not active_list:
        return {"message": "Không có sinh viên đang học", "data": []}
    return {
        "message": f"Có {len(active_list)} sinh viên đang học",
        "data": active_list
    }


# ── 8. Mở rộng: Sinh viên xuất sắc (GPA >= 8.5) ──
@app.get("/students/honor-roll")
def get_honor_roll():
    honor_list = [s for s in students if s["gpa"] >= 8.5]
    if not honor_list:
        return {"message": "Không có sinh viên xuất sắc", "data": []}
    return {
        "message": f"Có {len(honor_list)} sinh viên xuất sắc (GPA >= 8.5)",
        "data": honor_list
    }


# ────────────────────────────────────────────
# CHẠY THỬ
# ────────────────────────────────────────────

# uvicorn Bai05:app --reload
# → http://localhost:8000/docs
# → Kiểm tra tất cả 8 endpoint trên Swagger UI  
