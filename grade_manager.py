# ==============================================================================
# โปรแกรมจัดการคะแนนนักเรียน (Student Grade Management System)
# รายวิชา: การเขียนโปรแกรมด้วยภาษาไพธอน (Python Programming)
# เกณฑ์การให้คะแนน: คะแนนเก็บ (50) + สอบกลางภาค (20) + สอบปลายภาค (30) = 100 คะแนน
# ==============================================================================

students = []  # List สำหรับเก็บข้อมูลนักเรียนแต่ละคนในรูปแบบ Dictionary


def get_valid_score(prompt, max_score):
    """ฟังก์ชันรับค่าคะแนนและตรวจสอบความถูกต้อง (Data Validation)"""
    while True:
        try:
            score = float(input(prompt))
            if 0 <= score <= max_score:
                return score
            else:
                print(f"[แจ้งเตือน] คะแนนต้องอยู่ระหว่าง 0 ถึง {max_score} เท่านั้น กรุณากรอกใหม่")
        except ValueError:
            print("[แจ้งเตือน] รูปแบบข้อมูลไม่ถูกต้อง กรุณากรอกเป็นตัวเลขเท่านั้น")


def calculate_grade(total_score):
    """ฟังก์ชันตัดเกรดตามเกณฑ์มาตรฐาน 8 ระดับ (ใช้คำสั่งเงื่อนไข if-elif-else)"""
    if total_score >= 80:
        return "4"
    elif total_score >= 75:
        return "3.5"
    elif total_score >= 70:
        return "3"
    elif total_score >= 65:
        return "2.5"
    elif total_score >= 60:
        return "2"
    elif total_score >= 55:
        return "1.5"
    elif total_score >= 50:
        return "1"
    else:
        return "0"


def add_student():
    """ฟังก์ชันเพิ่มข้อมูลนักเรียนและคำนวณคะแนน"""
    print("\n--- เพิ่มข้อมูลคะแนนนักเรียน ---")
    
    # ตรวจสอบรหัสนักเรียน (ห้ามว่าง และห้ามซ้ำ)
    while True:
        student_id = input("รหัสนักเรียน (เช่น 67001): ").strip()
        if not student_id:
            print("[แจ้งเตือน] กรุณากรอกรหัสนักเรียน")
            continue
        if any(s["id"] == student_id for s in students):
            print("[แจ้งเตือน] รหัสนักเรียนนี้มีอยู่ในระบบแล้ว กรุณาใช้รหัสอื่น")
            continue
        break

    # ตรวจสอบชื่อ-นามสกุล (ห้ามว่าง)
    while True:
        name = input("ชื่อ-นามสกุล: ").strip()
        if name:
            break
        print("[แจ้งเตือน] กรุณากรอกชื่อ-นามสกุล")

    # รับคะแนนแต่ละส่วนพร้อมตรวจสอบช่วงคะแนน
    work_score = get_valid_score("คะแนนเก็บ/ปฏิบัติการเขียนโค้ด (เต็ม 50): ", 50)
    midterm_score = get_valid_score("คะแนนสอบกลางภาค (เต็ม 20): ", 20)
    final_score = get_valid_score("คะแนนสอบปลายภาค (เต็ม 30): ", 30)

    # ประมวลผลคะแนนรวม เกรด และสถานะ
    total = work_score + midterm_score + final_score
    grade = calculate_grade(total)
    status = "ผ่าน" if total >= 50 else "ไม่ผ่าน (ติด 0)"

    # บันทึกข้อมูลลง List
    students.append({
        "id": student_id,
        "name": name,
        "work": work_score,
        "midterm": midterm_score,
        "final": final_score,
        "total": total,
        "grade": grade,
        "status": status
    })
    print(f"\n[สำเร็จ] บันทึกข้อมูลของ '{name}' เรียบร้อยแล้ว (คะแนนรวม: {total:.2f} | เกรด: {grade})")


def show_all_students():
    """ฟังก์ชันแสดงตารางคะแนนทั้งหมดและสรุปสถิติของห้อง"""
    print("\n" + "=" * 92)
    print("รายงานผลการเรียน รายวิชา: การเขียนโปรแกรมด้วยภาษาไพธอน (Python Programming)")
    print("=" * 92)

    if not students:
        print("ยังไม่มีข้อมูลนักเรียนในระบบ กรุณาเพิ่มข้อมูลก่อน")
        print("=" * 92)
        return

    # หัวตาราง
    print(f"{'รหัส':<10} {'ชื่อ-นามสกุล':<24} {'เก็บ(50)':>8} {'กลาง(20)':>8} {'ปลาย(30)':>8} {'รวม(100)':>9} {'เกรด':>6} {'สถานะ':<12}")
    print("-" * 92)

    # วนลูปแสดงข้อมูลนักเรียนทีละคน
    for s in students:
        print(f"{s['id']:<10} {s['name']:<24} {s['work']:>8.1f} {s['midterm']:>8.1f} {s['final']:>8.1f} {s['total']:>9.1f} {s['grade']:>6} {s['status']:<12}")

    print("-" * 92)

    # คำนวณค่าสถิติภาพรวม
    totals = [s["total"] for s in students]
    avg_score = sum(totals) / len(totals)
    max_score = max(totals)
    min_score = min(totals)
    passed_count = sum(1 for s in students if s["total"] >= 50)

    print(f"จำนวนนักเรียนทั้งหมด: {len(students)} คน | ผ่านเกณฑ์: {passed_count} คน | ไม่ผ่าน: {len(students) - passed_count} คน")
    print(f"คะแนนเฉลี่ย: {avg_score:.2f} | คะแนนสูงสุด: {max_score:.2f} | คะแนนต่ำสุด: {min_score:.2f}")
    print("=" * 92)


def search_student():
    """ฟังก์ชันค้นหาข้อมูลนักเรียนจากรหัสหรือชื่อ"""
    if not students:
        print("\n[แจ้งเตือน] ยังไม่มีข้อมูลนักเรียนในระบบ")
        return

    keyword = input("\nกรอกรหัสนักเรียน หรือ ชื่อที่ต้องการค้นหา: ").strip().lower()
    results = [s for s in students if keyword in s["id"].lower() or keyword in s["name"].lower()]

    if not results:
        print(f"[ไม่พบข้อมูล] ไม่มีนักเรียนที่ตรงกับ '{keyword}'")
    else:
        print(f"\nพบข้อมูลทั้งหมด {len(results)} รายการ:")
        for s in results:
            print(f"- รหัส: {s['id']} | ชื่อ: {s['name']} | คะแนนรวม: {s['total']:.1f} | เกรด: {s['grade']} ({s['status']})")


def delete_student():
    """ฟังก์ชันลบข้อมูลนักเรียนตามรหัส"""
    if not students:
        print("\n[แจ้งเตือน] ยังไม่มีข้อมูลนักเรียนในระบบ")
        return

    target_id = input("\nกรอกรหัสนักเรียนที่ต้องการลบ: ").strip()
    for i, s in enumerate(students):
        if s["id"] == target_id:
            confirm = input(f"ยืนยันการลบข้อมูลของ '{s['name']}' (y/n): ").strip().lower()
            if confirm == "y":
                students.pop(i)
                print("[สำเร็จ] ลบข้อมูลเรียบร้อยแล้ว")
            else:
                print("[ยกเลิก] ยกเลิกการลบข้อมูล")
            return
    print(f"[ไม่พบข้อมูล] ไม่พบรหัสนักเรียน '{target_id}' ในระบบ")


def main():
    """ฟังก์ชันหลักสำหรับแสดงเมนูและควบคุมการทำงานของโปรแกรม"""
    while True:
        print("\n==============================================")
        print("  ระบบจัดการคะแนนนักเรียน - วิชาการเขียนโปรแกรม Python")
        print("==============================================")
        print("  1. เพิ่มข้อมูลคะแนนนักเรียน")
        print("  2. แสดงรายงานคะแนนทั้งหมดและสรุปผล")
        print("  3. ค้นหาข้อมูลนักเรียน")
        print("  4. ลบข้อมูลนักเรียน")
        print("  5. ออกจากโปรแกรม")
        print("==============================================")

        choice = input("เลือกเมนูการทำงาน (1-5): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            show_all_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            print("\nขอบคุณที่ใช้งานโปรแกรมจัดการคะแนนนักเรียน สวัสดีครับ!")
            break
        else:
            print("\n[แจ้งเตือน] กรุณาเลือกเมนูหมายเลข 1 ถึง 5 เท่านั้น")


if __name__ == "__main__":
    main()
