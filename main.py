print("=====Мій калькулятор=====")
a = float(input("Введіть перше число:"))
b = float(input("Введіть друге число:"))
print ("Оберіть дію:")
print ("1 - Додавання(+)")
print ("2 - Віднімання (-)")
print ("3 - Множення (*)")
print ("4 - Ділення(/)")

d = input("Ваш вибір:")
if d =="1":
    result=a+b
    print("Результат:",result)
    
elif d == "2":
    result =a-b
    print("Результат:",result)
    
elif d == "3":
    result = a*b
    print ("Результат:",result)

elif d == "4":
    if b!=0:
        result = a/b
        print("Результат:",result)
    else:
        print("Помилка! На нуль ділити не можна.")
else:
        print("Неправильний вибір!")
    
    

    