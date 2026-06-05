student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]

def display_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")

def display_grades(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")
    for i, student in enumerate(records, 1):
        average = (student["math"] + student["physics"] + student["chemistry"]) / 3
        if average >= 8:
            rank = "Giỏi"
        elif average >= 6.5:
            rank = "Khá"
        elif average >= 5:
            rank = "Trung bình"
        else:
            rank = "Yếu"
        print(f"{i}. [{student['student_id']}] {student['name']} | Toán: {student['math']} | Lý: {student['physics']} | Hóa: {student['chemistry']} | ĐTB: {average:.2f} - {rank}")

def update_student_score(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    found_student = None
    for student in records:
        if student["student_id"] == student_id:
            found_student = student
            break
    if found_student is None:
        print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")
        return

    while True:
        subject = input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ").strip()
        if subject in ["1", "2", "3"]:
            break
        print("Môn học không hợp lệ!")

    while True:
        score = input("Nhập điểm mới: ").strip()
        check_score = score.replace(".", "", 1)
        if check_score.isdigit():
            score = float(score)
            if 0 <= score <= 10:
                break
        print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")

    match subject:
        case "1":
            found_student["math"] = score
            subject_name = "Toán"
        case "2":
            found_student["physics"] = score
            subject_name = "Lý"
        case "3":
            found_student["chemistry"] = score
            subject_name = "Hóa"

    print(f"Đã cập nhật điểm {subject_name} của sinh viên {found_student['name']} thành {score:.2f}.")

def generate_report(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    passed = 0
    failed = 0
    for student in records:
        average = (student["math"] + student["physics"] + student["chemistry"]) / 3
        if average >= 5:
            passed += 1
        else:
            failed += 1
    total = len(records)
    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed} sinh viên ({passed / total * 100:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed} sinh viên ({failed / total * 100:.2f}%)")

def find_valedictorian(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    top_student = records[0]
    top_average = (top_student["math"] + top_student["physics"] + top_student["chemistry"]) / 3
    for student in records:
        average = (student["math"] + student["physics"] + student["chemistry"]) / 3
        if average > top_average:
            top_average = average
            top_student = student
    print("\n--- VINH DANH THỦ KHOA ---")
    print(f"Sinh viên: {top_student['name']} (Mã: {top_student['student_id']})")
    print(f"Điểm Trung Bình: {top_average:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")

while True:
    display_menu()
    choice = input("Chọn chức năng (1-5): ").strip()
    match choice:
        case "1":
            display_grades(student_records)

        case "2":
            update_student_score(student_records)

        case "3":
            generate_report(student_records)

        case "4":
            find_valedictorian(student_records)

        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")