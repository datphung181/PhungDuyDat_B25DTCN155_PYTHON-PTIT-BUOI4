import json
import os

FILE_NAME = "data.json"


def load_students():
    if not os.path.exists(FILE_NAME):
        print("Không tìm thấy file data.json, tạo danh sách rỗng.")
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        return json.load(f)


def save_students(student_list):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(student_list, f, ensure_ascii=False, indent=2)


def calculate_avg(math_score, physics_score, chemistry_score):
    return round((math_score + physics_score + chemistry_score) / 3, 2)


def get_rank(avg_score):
    if avg_score < 5.0:
        return "Yếu"
    elif avg_score < 7.0:
        return "Trung Bình"
    elif avg_score < 8.0:
        return "Khá"
    else:
        return "Giỏi"


def input_score(subject_name):
    while True:
        try:
            score = float(input(f"  Nhập điểm {subject_name}: "))
            if 0 <= score <= 10:
                return score
            else:
                print("  Điểm phải từ 0 đến 10, nhập lại!")
        except ValueError:
            print("  Điểm không hợp lệ, nhập lại!")


def print_table(student_list):
    if len(student_list) == 0:
        print("  (Danh sách trống)")
        return
    print()
    print(f"  {'STT':<5} {'Mã SV':<10} {'Họ Tên':<22} {'Toán':>6} {'Lý':>6} {'Hóa':>6} {'ĐTB':>7} {'Xếp loại':<12}")
    print("  " + "-" * 78)
    for i, s in enumerate(student_list, 1):
        print(
            f"  {i:<5} {s['id']:<10} {s['name']:<22} "
            f"{s['math']:>6.1f} {s['physics']:>6.1f} {s['chemistry']:>6.1f} "
            f"{s['avg']:>7.2f} {s['rank']:<12}"
        )
    print("  " + "-" * 78)
    print(f"  Tổng số: {len(student_list)} sinh viên\n")


def find_student_by_id(student_list, student_id):
    for i, s in enumerate(student_list):
        if s['id'].upper() == student_id.upper():
            return i, s
    return -1, None


def show_all_students(student_list):
    print("\n========== DANH SÁCH SINH VIÊN ==========")
    print_table(student_list)


def add_student(student_list):
    print("\n========== THÊM SINH VIÊN MỚI ==========")

    while True:
        new_id = input("  Nhập mã SV: ").strip().upper()
        if new_id == "":
            print("  Mã SV không được để trống!")
            continue
        idx, _ = find_student_by_id(student_list, new_id)
        if idx != -1:
            print(f"  Mã SV '{new_id}' đã tồn tại, nhập mã khác!")
        else:
            break

    while True:
        new_name = input("  Nhập họ tên: ").strip()
        if new_name == "":
            print("  Tên không được để trống!")
        else:
            break

    math_score      = input_score("Toán")
    physics_score   = input_score("Lý")
    chemistry_score = input_score("Hóa")

    avg  = calculate_avg(math_score, physics_score, chemistry_score)
    rank = get_rank(avg)

    new_student = {
        "id":        new_id,
        "name":      new_name,
        "math":      math_score,
        "physics":   physics_score,
        "chemistry": chemistry_score,
        "avg":       avg,
        "rank":      rank
    }

    student_list.append(new_student)
    save_students(student_list)
    print(f"\n  Đã thêm thành công! ĐTB: {avg} | Xếp loại: {rank}")


def update_student(student_list):
    print("\n========== CẬP NHẬT SINH VIÊN ==========")
    student_id = input("  Nhập mã SV cần cập nhật: ").strip()
    idx, student = find_student_by_id(student_list, student_id)

    if idx == -1:
        print(f"  Không tìm thấy sinh viên có mã '{student_id}'!")
        return

    print(f"\n  Thông tin hiện tại của '{student['name']}':")
    print_table([student])
    print("  Nhập điểm mới (Enter để giữ nguyên):")

    def input_score_optional(subject_name, old_score):
        while True:
            raw = input(f"  Điểm {subject_name} [{old_score}]: ").strip()
            if raw == "":
                return old_score
            try:
                score = float(raw)
                if 0 <= score <= 10:
                    return score
                print("  Điểm phải từ 0 đến 10!")
            except ValueError:
                print("  Giá trị không hợp lệ!")

    new_math      = input_score_optional("Toán", student["math"])
    new_physics   = input_score_optional("Lý",   student["physics"])
    new_chemistry = input_score_optional("Hóa",  student["chemistry"])

    new_avg  = calculate_avg(new_math, new_physics, new_chemistry)
    new_rank = get_rank(new_avg)

    student_list[idx]["math"]      = new_math
    student_list[idx]["physics"]   = new_physics
    student_list[idx]["chemistry"] = new_chemistry
    student_list[idx]["avg"]       = new_avg
    student_list[idx]["rank"]      = new_rank

    save_students(student_list)
    print(f"\n  Cập nhật thành công! ĐTB mới: {new_avg} | Xếp loại: {new_rank}")


def delete_student(student_list):
    print("\n========== XÓA SINH VIÊN ==========")
    student_id = input("  Nhập mã SV cần xóa: ").strip()
    idx, student = find_student_by_id(student_list, student_id)

    if idx == -1:
        print(f"  Không tìm thấy sinh viên có mã '{student_id}'!")
        return

    print(f"\n  Sinh viên cần xóa: {student['name']} (Mã: {student['id']})")
    confirm = input("  Bạn có chắc muốn xóa? (y/n): ").strip().lower()

    if confirm == "y":
        student_list.pop(idx)
        save_students(student_list)
        print(f"  Đã xóa sinh viên '{student['name']}' thành công!")
    else:
        print("  Hủy thao tác xóa.")


def search_student(student_list):
    print("\n========== TÌM KIẾM SINH VIÊN ==========")
    print("  1. Tìm theo mã SV")
    print("  2. Tìm theo tên (gần đúng)")
    choice = input("  Chọn: ").strip()

    if choice == "1":
        student_id = input("  Nhập mã SV: ").strip()
        result = [s for s in student_list if s['id'].upper() == student_id.upper()]
    elif choice == "2":
        keyword = input("  Nhập tên cần tìm: ").strip().lower()
        result = [s for s in student_list if keyword in s['name'].lower()]
    else:
        print("  Lựa chọn không hợp lệ!")
        return

    print(f"\n  Tìm được {len(result)} sinh viên:")
    print_table(result)


def sort_students(student_list):
    print("\n========== SẮP XẾP DANH SÁCH ==========")
    print("  1. Sắp xếp theo ĐTB (giảm dần)")
    print("  2. Sắp xếp theo tên (A-Z)")
    choice = input("  Chọn: ").strip()

    if choice == "1":
        sorted_list = sorted(student_list, key=lambda s: s['avg'], reverse=True)
        print("\n  Danh sách sau khi sắp xếp theo ĐTB (cao -> thấp):")
    elif choice == "2":
        sorted_list = sorted(student_list, key=lambda s: s['name'].lower())
        print("\n  Danh sách sau khi sắp xếp theo tên (A -> Z):")
    else:
        print("  Lựa chọn không hợp lệ!")
        return

    print_table(sorted_list)

    save_confirm = input("  Lưu thứ tự sắp xếp này? (y/n): ").strip().lower()
    if save_confirm == "y":
        student_list[:] = sorted_list
        save_students(student_list)
        print("  Đã lưu thứ tự mới!")


def statistics(student_list):
    print("\n========== THỐNG KÊ ĐIỂM TB ==========")
    if len(student_list) == 0:
        print("  (Danh sách trống)")
        return

    count_gioi = 0
    count_kha  = 0
    count_tb   = 0
    count_yeu  = 0

    for s in student_list:
        if s['rank'] == "Giỏi":
            count_gioi += 1
        elif s['rank'] == "Khá":
            count_kha += 1
        elif s['rank'] == "Trung Bình":
            count_tb += 1
        elif s['rank'] == "Yếu":
            count_yeu += 1

    total = len(student_list)
    print()
    print(f"  {'Xếp loại':<15} {'Số lượng':>10} {'Tỉ lệ':>10}")
    print("  " + "-" * 38)
    print(f"  {'Giỏi':<15} {count_gioi:>10} {count_gioi/total*100:>9.1f}%")
    print(f"  {'Khá':<15} {count_kha:>10} {count_kha/total*100:>9.1f}%")
    print(f"  {'Trung Bình':<15} {count_tb:>10} {count_tb/total*100:>9.1f}%")
    print(f"  {'Yếu':<15} {count_yeu:>10} {count_yeu/total*100:>9.1f}%")
    print("  " + "-" * 38)
    print(f"  {'Tổng':<15} {total:>10}")
    print()


def show_best_worst(student_list):
    print("\n========== SINH VIÊN ĐTB CAO NHẤT / THẤP NHẤT ==========")
    if len(student_list) == 0:
        print("  (Danh sách trống)")
        return

    max_avg = max(s['avg'] for s in student_list)
    min_avg = min(s['avg'] for s in student_list)

    best_students  = [s for s in student_list if s['avg'] == max_avg]
    worst_students = [s for s in student_list if s['avg'] == min_avg]

    print(f"\n  [ĐTB cao nhất: {max_avg}]")
    print_table(best_students)

    print(f"  [ĐTB thấp nhất: {min_avg}]")
    print_table(worst_students)


def classify_students(student_list):
    print("\n========== PHÂN LOẠI HỌC LỰC ==========")
    if len(student_list) == 0:
        print("  (Danh sách trống)")
        return

    group_gioi = []
    group_kha  = []
    group_tb   = []
    group_yeu  = []

    for s in student_list:
        rank = get_rank(s['avg'])
        if rank == "Giỏi":
            group_gioi.append(s)
        elif rank == "Khá":
            group_kha.append(s)
        elif rank == "Trung Bình":
            group_tb.append(s)
        else:
            group_yeu.append(s)

    print(f"\n  --- GIỎI (ĐTB >= 8.0) --- ({len(group_gioi)} sinh viên)")
    print_table(group_gioi)

    print(f"  --- KHÁ (7.0 <= ĐTB < 8.0) --- ({len(group_kha)} sinh viên)")
    print_table(group_kha)

    print(f"  --- TRUNG BÌNH (5.0 <= ĐTB < 7.0) --- ({len(group_tb)} sinh viên)")
    print_table(group_tb)

    print(f"  --- YẾU (ĐTB < 5.0) --- ({len(group_yeu)} sinh viên)")
    print_table(group_yeu)


def print_menu():
    print("\n====================================")
    print("       QUẢN LÝ SINH VIÊN")
    print("====================================")
    print("  1. Hiển thị danh sách sinh viên")
    print("  2. Thêm mới sinh viên")
    print("  3. Cập nhật thông tin sinh viên")
    print("  4. Xóa sinh viên")
    print("  5. Tìm kiếm sinh viên")
    print("  6. Sắp xếp danh sách")
    print("  7. Thống kê điểm TB")
    print("  8. Sinh viên ĐTB cao nhất / thấp nhất")
    print("  9. Phân loại học lực")
    print("  0. Thoát")
    print("====================================")


def main():
    print("Đang tải dữ liệu...")
    student_list = load_students()
    print(f"Đã tải {len(student_list)} sinh viên từ file '{FILE_NAME}'.")

    while True:
        print_menu()
        choice = input("Nhập lựa chọn: ").strip()

        match choice:
            case "1":
                show_all_students(student_list)
            case "2":
                add_student(student_list)
            case "3":
                update_student(student_list)
            case "4":
                delete_student(student_list)
            case "5":
                search_student(student_list)
            case "6":
                sort_students(student_list)
            case "7":
                statistics(student_list)
            case "8":
                show_best_worst(student_list)
            case "9":
                classify_students(student_list)
            case "0":
                print("\nTạm biệt! Hẹn gặp lại.\n")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng chọn từ 0 - 9.")

        input("\nNhấn Enter để tiếp tục...")


if __name__ == "__main__":
    main()
