from datetime import date, timedelta
day = int(input("Введіть день: "))
month = int(input("Введіть місяць: "))
year = int(input("Введіть рік: "))
today = date(year, month, day)
tomorrow = today + timedelta(days=1)
print("Завтрашня дата:", tomorrow.strftime("%d.%m.%Y"))