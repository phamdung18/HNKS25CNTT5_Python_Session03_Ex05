''' Tên biến (snake_case) | Câu hỏi input                       | Kiểu dữ liệu | Validation        
 `employee_id`          | Enter Employee ID                   | `str`        | Không được rỗng  
 `employee_name`        | Enter Full Name                     | `str`        | Không được rỗng   
 `current_salary`        | Enter current Salary in VND         | `float`      | > 0               
 `performance_score`    | Enter Performance Score (1.0 → 5.0) | `float`      | 1.0 ≤ score ≤ 5.0 
 `experience_years`    | Enter Year of Experience            | `int`        | ≥ 0               '''




print("KIOSK HR")
while True:
    print("\nNhập thông tin nhân viên")
    while True:
        employee_id = input("Nhập mã nhân viên: ")
        if employee_id.strip() == "":
            print("Lỗi: Không được để trống mã nhân viên!")
        else:
            break
    while True:
        employee_name = input("Nhập họ tên: ")
        if employee_name.strip() == "":
            print("Lỗi: Không được để trống họ tên!")
        else:
            break
    while True:
        try:
            current_salary = float(input("Nhập lương: "))
            if current_salary <= 0:
                print("Lỗi: Lương phải lớn hơn 0!")
            else:
                break
        except:
            print("Lỗi: Phải nhập số!")
    while True:
        try:
            performance_score = float(input("Nhập điểm KPI (1.0 - 5.0): "))
            if performance_score < 1 or performance_score > 5:
                print("Lỗi: KPI phải từ 1 đến 5!")
            else:
                break
        except:
            print("Lỗi: KPI phải là số!")
    while True:
        try:
            experience_years = int(input("Nhập số năm kinh nghiệm: "))
            if experience_years < 0:
                print("Lỗi: Không được nhập số âm!")
            else:
                break
        except:
            print("Lỗi: Phải nhập số nguyên!")
    print("\nHỒ SƠ NHÂN VIÊN")
    print("Mã nhân viên:", employee_id)
    print("Họ tên:", employee_name)
    print("Lương:", current_salary)
    print("Điểm KPI:", performance_score)
    print("Kinh nghiệm:", experience_years, "năm")
    print("\nSYSTEM LOG")
    print("employee_id:", type(employee_id))
    print("employee_name:", type(employee_name))
    print("current_salary:", type(current_salary))
    print("performance_score:", type(performance_score))
    print("experience_years:", type(experience_years))
    choice = input("\nTiếp tục nhập nhân viên khác? (y/n): ")
    if choice.lower() != "y":
        print("Thoát chương trình...")
        break