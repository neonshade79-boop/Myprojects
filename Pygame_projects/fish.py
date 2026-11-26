try:
    number1 = int(input("Введите число: "))
    result = 100 / number1
    print(f"Ваш результат: {result}")
except ValueError:
    print("это не число, monkey")
except ZeroDivisionError:
    print("Are you srupid?? на ноль делить незя")
finally:
    print("программа завершилась, лол")