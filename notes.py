FILENAME = "notes.txt"

# اضافه کردن یادداشت
def add_note():
    note = input("متن یادداشت جدید: ")
    with open(FILENAME, "a", encoding="utf-8") as file:
        file.write(note + "\n")
    print("یادداشت اضافه شد!")

# نمایش همه یادداشت‌ها
def show_notes():
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            notes = file.readlines()
            if not notes:
                print("هیچ یادداشتی موجود نیست.")
            else:
                print("\nیادداشت‌های شما:")
                for i, note in enumerate(notes, 1):
                    print(f"{i}. {note.strip()}")
    except FileNotFoundError:
        print("هیچ یادداشتی موجود نیست.")

# حذف یادداشت
def delete_note():
    show_notes()
    try:
        index = int(input("شماره یادداشتی که میخواید حذف بشه: "))
        with open(FILENAME, "r", encoding="utf-8") as file:
            notes = file.readlines()
        if 1 <= index <= len(notes):
            removed = notes.pop(index - 1)
            with open(FILENAME, "w", encoding="utf-8") as file:
                file.writelines(notes)
            print(f"یادداشت حذف شد: {removed.strip()}")
        else:
            print("شماره نامعتبره.")
    except ValueError:
        print("لطفاً عدد وارد کنید.")
    except FileNotFoundError:
        print("هیچ یادداشتی موجود نیست.")

# حلقه اصلی برنامه
def main():
    while True:
        print("\n==== دفترچه یادداشت ====")
        print("1. نمایش یادداشت‌ها")
        print("2. اضافه کردن یادداشت")
        print("3. حذف یادداشت")
        print("4. خروج")
        choice = input("انتخاب شما: ")
        if choice == "1":
            show_notes()
        elif choice == "2":
            add_note()
        elif choice == "3":
            delete_note()
        elif choice == "4":
            print("خداحافظ!")
            break
        else:
            print("انتخاب نامعتبر است.")

if __name__ == "__main__":
    main()
