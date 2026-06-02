grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]
def display_grades(books):
    print("Xem bảng điểm học sinh")
    if books == []:
        print("Danh sách hiện tại đang trống!")
    else:
        print("--- BẢNG ĐIỂM HỌC SINH ---")
        print("Mã SV       | Tên Học Sinh        | Điểm Toán | Điểm Anh | ĐTB")
        print("-----------------------------------------------------------------------")
        for book in books:
            print(f"{book["id"]:<10}  | {book["name"]:<20}|  {book["info"][0]:<9}| {book["info"][1]:<9}| {(book["info"][0] + book["info"][1]) / 2}")


def add_student(books):
    student_id = input("Nhập mã học sinh mới: ").strip().upper()
    is_found = False
    
    for student in books:
        if student["id"] == student_id:
            # Nên sửa chữ SV01 thành biến {student_id} cho linh hoạt nhé
            print(f"Lỗi: Mã học sinh {student_id} đã tồn tại! Vui lòng nhập mã khác.")
            is_found = True
            break # Dùng break để dừng vòng lặp ngay khi tìm thấy, không cần continue
            
    if not is_found:
        student_name = input("Nhập tên học sinh: ").strip()
        
        # Ép kiểu float ngay khi nhập để phục vụ tính toán ở Chức năng 1
        score_math = float(input("Nhập điểm Toán: ").strip())
        score_english = float(input("Nhập điểm Anh: ").strip())
        
        new_add = {"id": student_id, "name": student_name, "info": (score_math, score_english)}
        
        # SỬA TẠI ĐÂY: Append trực tiếp vào tham số books, không dùng list(books)
        books.append(new_add)
        print("Thành công: Đã thêm học sinh vào hệ thống!")
        
def update_scores(books):
    if books ==[]:
        print("Danh sách đang bị rổng không thể cập nhật")
    else:
        is_found = False
        student_id = input("Nhập mã học sinh mới: ").strip().upper()
        for index, student in enumerate(books):
            if student["id"] == student_id:
                score_math = float(input("Nhập điểm Toán cần cập nhật: ").strip())
                score_english = float(input("Nhập điểm Anh cần cập nhật: ").strip())
                books[index]["info"] = (score_math, score_english)
                print(f"Thành công: Đã cập nhật điểm cho sinh viên {student["id"]}")
                is_found = True
                break
        if not is_found:
            print(f"Lỗi: Không tìm thấy học sinh có mã {student_id}")
            
def delete_student(books):
    if books ==[]:
        print("Danh sách đang bị rổng không thể cập nhật")
    else:
        is_found = False
        student_id = input("Nhập mã học sinh cần xóa: ").strip().upper()
        for index, student in enumerate(books):
            if student["id"] == student_id:
                del books[index]
                print(f"Thành công: Đã xóa hồ sơ học sinh {student["id"]} khỏi hệ thống!")
                is_found = True
                break
        if not is_found:
            print("Không tìm thấy học sinh cần xóa")
                
while True:
    choose = input("""
                   === HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
                        1. Xem bảng điểm học sinh
                        2. Thêm hồ sơ học sinh mới
                        3. Cập nhật điểm số
                        4. Xóa hồ sơ học sinh
                        5. Thoát chương trình
                        ================================
                        Chọn chức năng (1-5): """)
    
    match choose:
        case "1":
            display_grades(grade_book)
        case "2":
            add_student(grade_book)
        case "3":
            update_scores(grade_book)
        case "4":
            delete_student(grade_book)    
        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        