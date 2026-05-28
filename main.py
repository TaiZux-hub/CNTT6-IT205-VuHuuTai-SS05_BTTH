while True:
        number = int(input("Hay nhap vao so nhan vien: "))
        if number < 1:
            print("So luong nhan vien phai lon hon 0!")
        else:
            break;



for i in range(number):

    print(f"\nHay nhap thong tin cua nhan vien thu {i + 1}")

    name = input("Hay nhap ten cua nhan vien: ")

    while True:
            work_day = int(input("Hay nhap vao so ngay lam viec: "))

            if work_day < 0 or work_day > 22:
                print("So ngay lam viec phai tu 0 den 22!")
            else:
                break

    if work_day == 0:
        print(f"{name} nghi toan bo thang!")
        print("-" * 40)
        continue

    print(f"Bieu do ngay lam viec cua {name}: ", end="")

    for j in range(work_day):
        print("*", end="")

    print()

    if work_day >= 18:
        print("Danh gia: Lam viec cham chi")
    elif work_day < 10:
        print("Danh gia: Lam viec it")
    else:
        print("Danh gia: Lam viec binh thuong")
