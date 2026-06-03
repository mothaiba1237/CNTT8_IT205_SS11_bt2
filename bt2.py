# (1) PHÂN TÍCH LỖI

# employee gồm các key: employee_id, full_name, department, status.
# employee[0] gây lỗi vì dictionary không truy cập bằng index.
# Muốn lấy mã nhân viên dùng employee["employee_id"].
# employee["name"] gây lỗi vì không tồn tại key "name".
# Key đúng để lấy họ tên là "full_name".
# employee["employee_status"] = "official" cập nhật sai key.
# Muốn cập nhật trạng thái dùng key "status".
# employee.append(...) gây lỗi vì dictionary không có phương thức append().
# Muốn thêm lương dùng employee["base_salary"] = 15000000.
# del employee["team"] gây lỗi vì không tồn tại key "team".
# Muốn xóa phòng ban dùng key "department".


# (2) SỬA LỖI

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]

full_name = employee["full_name"]

employee["status"] = "official"

employee["base_salary"] = 15000000

del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)