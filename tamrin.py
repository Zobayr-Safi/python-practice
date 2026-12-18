while True:
    print("\n=== simple calculator===")
    print("1. جمع")
    print("2. تفریق")
    print("3. ضرب")
    print("4.تقسیم")
    print("5.خروج")

    choice = input("گزینه را انتخاب کنید")

    if choice == 5:
        print("برنامه پایان یافت")
        break
if choice in[1, 2, 3, 4]:
    a = float(input("عدد اول را انتخاب کنید"))
    b = float(input("عدد دوم را وارد کنید"))

    if choice == 1:
        print("نتیجه:", a + b)
    elif choice == 2:
        print("نتیجه:", a - b)
    elif choice == 3:
        print("نتیجه:", a * b)
    elif choice == 4:

        if b == 0:
            print("خطا: تقسیم بر صفر مجاز نیست")
        else:
            print("نتیجه:, a \ b")
    else:
            print("گزینه ی نامعتبر! لطفا از 1 تا 5 انتخاب کنید")