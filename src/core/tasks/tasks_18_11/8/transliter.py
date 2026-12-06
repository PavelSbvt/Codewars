def convert(number: int) -> str | None:
    if number in range(1,4000):
        count_1000 = number // 1000
        count_500 = (number - count_1000*1000)//500
        count_100 = (number - count_500*500 - count_1000*1000)//100
        count_50 = (number - count_100*100 - count_500*500 - count_1000*1000)//50
        count_10 = (number - count_50*50 - count_100*100 - count_500*500 - count_1000*1000)//10
        count_5 = (number - count_10*10 - count_50*50 - count_100*100 - count_500*500 - count_1000*1000)//5
        count_1 = (number - count_5*5 - count_10*10 - count_50*50 - count_100*100 - count_500*500 - count_1000*1000)//1

        # M - 1000
        # D - 500
        # C - 100
        # L - 50
        # X - 10
        # V -5
        # I - 1

        count_CM = 0
        count_CD = 0

        count_XC = 0
        count_XL = 0

        count_IX = 0
        count_IV = 0

        if count_100 > 5 and count_100 < 9:
            count_100 -= 5
            count_500 += 1
        elif count_100 == 9:
            count_CM += 1
            count_100 -= 9
        elif count_100 == 4:
            count_CD += 1
            count_100 -= 4
            count_500 -= 1

        if count_10 > 5 and count_10 < 9:
            count_50 += 1
            count_10 -= 5
        elif count_10 == 9:
            count_XC += 1
            count_10 -= 9
        elif count_10 == 4:
            count_XL += 1
            count_10 -= 4

        if count_1 > 5 and count_1 < 9:
            count_5 += 1
            count_1 -= 5
        elif count_1 == 9:
            count_IX += 1
            count_1 -= 9
        elif count_1 == 4:
            count_IV += 1
            count_1 -= 4




        out_string = (f"{"M"*count_1000}{"CM"*count_CD}{"D"*count_500}"
                      f"{"XC"*count_XC}{"C"*count_100}{"XL"*count_XL}"
                      f"{"L"*count_50}{"IX"*count_IX}{"X"*count_10}"
                      f"{"IV"*count_IV}{"V"*count_5}{"I"*count_1}")

        print(out_string)

        return out_string

    else:
        return None

count = int(input("Введите число арабскими цифрами: "))

convert(count)