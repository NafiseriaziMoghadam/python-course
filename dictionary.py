#سوال یک شماره تعداد کلمات 
sentence = (input("enter your sentence: "))
word_list = sentence.split()
wordcuont = {}
for word in word_list:
    if word in wordcuont:
        wordcuont[word] = wordcuont[word] +1
    else:
        wordcuont[word] = 1

print(wordcuont)

#شماره دانشجویان دو رویداد متفاوت  با عملگر & و |
students_a ={101, 102, 103, 104}
students_b ={101, 104, 103, 105, 106}

print(students_a & students_b)
print(students_a | students_b)

#سیستم مدیریت نمره
student ={
    "nafise": {
        "python": 18,
        "database ": 17,
        "math":15
    } ,
    "hana":{
                "python": 17,
        "database ": 16,
        "math":14

    }
}

#نمایش نمره درس پایتون حنا
print(student["hana"]["python"])
#نام درس ها و نمره نفیسه
print(student["nafise"])

for name , info in student.items():
    total =0
    for grade in info.values():
        total += grade
    averge = total / len(info)

    #print(name, averge)

#مدیریت انبار
products = {
    "laptop":{"price": 250000,
              "stock":8},
    "mouse":{"price": 50000,
              "stock":5},
    "keyboard":{"price": 150000,
                  "stock":6}
}
for name , info in products.items():
    print(name, info)
# ثبت فروش و کم کردن موجودی 
mahsol = (input(" name mahsol ro vared kom: "))
frosh =int(input(" tedad ro vared kom: "))
mojody = products[mahsol]["stock"]
mojody -= frosh
print(mojody)
products[mahsol]["stock"] = mojody
for name , info in products.items():
     print(name, info)


# نمایش محصولات کمتر از 4
for name , info in products.items():
    if info["stock"] > 4:
        print(name)

#محاسبه ارزش کل انبار
total_value =0 
for name , info in products.items():
    total_value += info["price"] * info["stock"]
print("arzesh kol : ", total_value)

#گزارش کالای رو به اتمام 
if frosh > mojody:
    print("mojody kafi nist")
else:
    mojody -= frosh
    products[mahsol]["stock"] = mojody
    print("kharidish")
















##student = {
    #"name": "ali",
    #"age": 20,
    #"field":"computer",
 #   "grade":18
#}


##student["city"] = "mashhad"
##student["age"] =21
##print(student["name"], student["age"])
#del student["grade"]
##print(student)
##print(f"name: {student['name']} - Age: {student['age']}")

##print("name" in student)
##print("grade" in student)
##print (student.get("job" , "unknown"))
#student.pop("city")
##print(student)

#برای نشون دادن همه کلید های دیکشنری 
#print(student.keys())

#برای نشون دادن تمام مقادیر دیکشنری 
#print(student.values())

# تمام کلید ها و مقدار ها رو به صورت جفت برمیکردونه
#print(student.items())

#برای نمایش key
#for key in student :
    #print(key)

#برای نمایش مقادیر
#for value in student.values() :
    #print(value)

# هر بار یک کید و مقدار مربوط به ان را دریافت می کنیم
##for key, value in student.items():
 ##   print(key, value)
# دیکشنری تو در تو
#products = {
   # "laptop":{"price": 25000,
           #   "stock":5},
    ##"mouse":{"price": 500,
              #"stock":4},
    #"keyboard":{"price": 15000,
            #      "stock":2}
#}
    

#فقط محصولاتی چاپ بشه که قیمتش بیشتر از 1000 باشه
#for name , info in products.items():
   # if info["price"] > 1000:
        #print(name)

#قیمت بالای1000 و نمایش موجودی 
#for name , info in products.items():
   # if info["price"]>1000:
        #print(name, "price: ", info["price"], "  stock: ", info["stock"])

total = 0
#for name , info in products.items():
   # total+= info["price"]
    #print("-name :", name, " -price: ", total)


#دیکشنری با لیست
#admin = {
    #"name": "sara",
    #"age":21,
   # "grades": [16, 18, 19
#}
# اسم ادمین
#print(admin["name"])
#دو مین نمره
#print(admin["grades"][1])
#نمره 20 اضافه بشه
#admin["grades"].append(10)
#print(admin["grades"])
#admin["grades"][0]=19
#print(admin)
