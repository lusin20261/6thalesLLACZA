print("======================================================================================================")
print("=================================== BIENVENIDO A MI CALCULADORA ======================================")
print("======================================================================================================")
print("")
while True:
    print("")
    print("¿Que operaciones deseas realizar?")
    print("1.Suma")
    print("2.Resta")
    print("3.Multiplicación")
    print("4.División")
    print("5.Radicación")
    print("6.Potencia")
    print("7.Salir")
    print("-------------------------------------------------------------------------------------------------")
    opcion = input("ELIGE UNA OPCIÓN: ")

    if opcion == "1":
       num1 = input("Ingresa el primer número: ")
       num1 = int(num1)
       num2 = input("Ingresa el segundo número: ")
       num2 = int(num2)
       print("El resultado de la suma es: ", num1 + num2)

    elif opcion == "2":
         num1 = input("Ingresa el primer número: ")
         num1 = int(num1)
         num2 = input("Ingresa el segundo número: ")
         num2 = int(num2)
         print("El resultado de la resta es: ", num1 - num2)

    elif opcion == "3":
         num1 = input("Ingresa el primer número: ")
         num1 = int(num1)
         num2 = input("Ingresa el segundo número: ")
         num2 = int(num2)
         print("El resultado de la multiplicación es: ", num1 * num2)
    
    elif opcion == "4":
         num1 = input("Ingresa el primer número: ")
         num1 = int(num1)
         num2 = input("Ingresa el segundo número: ")
         num2 = int(num2)
         print("El resultado de la división es: ", num1/num2)
    elif opcion == "5":
         num1 = input("Ingresa el primer número: ")
         num1 = int(num1)
         num2 = input("Ingresa el segundo número: ")
         num2 = int(num2)
         print("El resultado de la radicación: ", num1**(1/num2))
    elif opcion == "6":
         num1 = input("Ingresa el primer número: ")
         num1 = int(num1)
         num2 = input("Ingresa el segundo número: ")
         num2 = int(num2)
         print("El resultado de la potencia es: ", num1**num2)
    elif opcion == "7":
        print("¡Gracias por usar mi calculadora!")
        break
    else:
         print("Opcion incorrecta intenta nuevamente.")
     

print("=====================================================================================================")
print("============================== GRACIAS POR USAR MI CALCULADORA ======================================")
print("=====================================================================================================")