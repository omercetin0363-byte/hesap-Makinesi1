ilksayi = int(input("ilk sayıyı giriniz: "))
ikincisayi = int(input("ikinci sayıyı giriniz: "))
islem = input("yapmak istediginiz islemi giriniz (+,-,*,/) ")
print("sonuç: ", end="")
if islem == "+":
    print(str(ilksayi + ikincisayi))
elif islem == "-":
    print(str(ilksayi - ikincisayi))
elif islem == "*":
    print(str(ilksayi * ikincisayi))
elif islem == "/":
    print(str(ilksayi / ikincisayi))
