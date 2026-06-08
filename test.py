student_list = [
    {
        "student_id": "SV001",
        "student_name": "Nguyen Van A",
        "math_score": 8.5,
        "physics_score": 7.0,
        "chemistry_score": 9.0,
        "average_score": 8.17,
        "academic_ranking": "Giỏi",
    }
]

while True:
    choice = input("""
=================================                   
1. Hiển thị danh sách sinh viên
2. Thêm sinh viên
3. Cập nhật kết quả học tập
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Thống kê điểm trung bình
7. Phân loại học lực
0. Thoát
==================================
Mời bạn nhập lựa chọn:  """)
    match choice:
        case "1":
            # Hiên thị danh sách sinh viên
            for student in student_list:
                print(f"""
ID: {student['student_id']}                      
Tên sinh viên: {student['student_name']}
Điểm toán: {student['math_score']}
Điểm lý: {student['physics_score']}                        
Điểm hóa: {student['chemistry_score']}
Điểm trung bình: {student['average_score']}
Xếp loại học lực: {student['academic_ranking']}""")

        case "2":
            # Thêm sinh viên
            input_id = input("Nhập ID sinh viên: ")
            input_name = input("Nhập tên sinh viên: ")
            input_math_score = float(input("Nhập điểm toán: "))
            input_physics_score = float(input("Nhập điểm lý: "))
            input_chemistry_score = float(input("Nhập điểm hóa: "))
            input_average_score = (
                input_math_score + input_physics_score + input_chemistry_score
            ) / 3
            input_academic_ranking = ""
            if input_average_score < 5:
                input_academic_ranking = "Yếu"
            elif input_average_score >= 5 and input_average_score < 7:
                input_academic_ranking = "Trung bình"
            elif input_average_score >= 7 and input_average_score < 8:
                input_academic_ranking = "Khá"
            elif input_average_score >= 8 and input_average_score <= 10:
                input_academic_ranking = "Giỏi"

            new_student = {
                "student_id": input_id,
                "student_name": input_name,
                "math_score": input_math_score,
                "physics_score": input_physics_score,
                "chemistry_score": input_chemistry_score,
                "average_score": input_average_score,
                "academic_ranking": input_academic_ranking,
            }
            student_list.append(new_student)
            print("""
THÊM
SINH
VIÊN
THÀNH
CÔNG""")
        case "3":
            # Cập nhật kết quả học tập
            # Trong thực tế, điểm của sinh viên có
            # thể được điều chỉnh sau khi phúc
            # khảo hoặc cập nhật từ giảng viên.
            # Nhân viên đào tạo cần nhập mã sinh
            # viên cần cập nhật. Nếu mã sinh viên
            # tồn tại, chương trình cho phép nhập
            # lại điểm Toán, Lý, Hóa.
            # Sau khi cập nhật điểm, chương trình
            # phải tự động tính lại điểm trung bình
            # và xếp loại học lực tương ứng.
            # Nếu không tìm thấy mã sinh viên,
            # chương trình cần thông báo rõ ràng
            # cho người dùng.
            student_id_to_update = input("Nhập ID sinh viên cần cập nhật: ")
            student_update = False
            for student in student_list:
                if student["student_id"] == student_id_to_update:
                    student_update = True
                    print(
                        f"Đang cập nhật thông tin cho sinh viên: {student['student_name']}"
                    )
                    input_math_score = float(input("Nhập điểm toán mới: "))
                    input_physics_score = float(input("Nhập điểm lý mới: "))
                    input_chemistry_score = float(input("Nhập điểm hóa mới: "))
                    student["math_score"] = input_math_score
                    student["physics_score"] = input_physics_score
                    student["chemistry_score"] = input_chemistry_score
                    student["average_score"] = (
                        input_math_score + input_physics_score + input_chemistry_score
                    ) / 3
                    if student["average_score"] < 5:
                        student["academic_ranking"] = "Yếu"
                    elif student["average_score"] >= 5 and student["average_score"] < 7:
                        student["academic_ranking"] = "Trung bình"
                    elif student["average_score"] >= 7 and student["average_score"] < 8:
                        student["academic_ranking"] = "Khá"
                    elif (
                        student["average_score"] >= 8 and student["average_score"] <= 10
                    ):
                        student["academic_ranking"] = "Giỏi"
                    print("Cập nhật thông tin sinh viên thành công.")
            if not student_update:
                print("Không tìm thấy sinh viên với ID đã nhập.")
        case "4":
            # Xóa sinh viên
            delete_student_id = input("Nhập ID sinh viên cần xóa: ")
            student_to_delete = None
            for student in student_list:
                if student["student_id"] == delete_student_id:
                    student_to_delete = student
                    break
            if student_to_delete:
                student_list.remove(student_to_delete)
                print("Xóa sinh viên thành công.")
            else:
                print("Không tìm thấy sinh viên với ID đã nhập.")
        case "5":
            pass
        case "6":
            pass
        case "7":
            pass
        case "0":
            print("Thoát chương trình thành công")
            break
        case _:
            print("Lựa chọn không hợp lệ")
