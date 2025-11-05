# # n1
# list1=[]
# print(list1)

# # n2
# for a in range(1,6,1):
#     print(a)
   
# list2=[1,2,3,4,5,] 
# print(list2)

# #  n3
# list3=["Islombek","Anvar","Bexruz","Saidakbar","Saidansaf","Azizbek"]
# print(list3.index("Bexruz"))

# # n4

# list4=["Islombek","Anvar","Bexruz","Saidakbar","Saidansaf"]
# print(list4.append("Azizbek"))

# # n5

# list5=[1,2,3,4,5,6,7,8,9]



# # n6

# list6=["Islombek","Anvar","Bexruz","Saidakbar","Saidansaf"]
# print(list6.remove("Bexruz"))

# # n7

# list7=["Islombek","Anvar","Bexruz","Saidakbar","Saidansaf","Aizbek"]
# print(len(list7))

# # n8

# list8=["Islombek","Anvar","Bexruz","Saidakbar","Saidansaf","Aizbek"]
# print(list8.reverse())

# # n9
# list9=[1,65,325,63,12,2,3,4]
# print(list9.sort())


# # n10

# list10=[1,2,3,4,5,3,53,65,4,57,76,5,65,645,5,575,6,4,5]
# print(list10.count(5))

# # n11

# list666=int=input("1-sonni kiriting")
# list666=int=input("2-sonni kiriting")
# list666=int=input("3-sonni kiriting")
# list666=int=input("4-sonni kiriting")
# list666=int=input("5-sonni kiriting")
# list666=[1,2,3,4,5]
# print(list666)



# #n12 

# list1=[45,34,12,22,21,80,234,38]
# eng_kottasi=list1[0]
# eng_kichkinasi=list1[0]
# for qol in list1:
#     if qol<=eng_kichkinasi:
#         eng_kichkinasi=qol

#     if qol>=eng_kottasi:
#         eng_kottasi=qol

# print(eng_kottasi,eng_kichkinasi) 

# # n13

# list18=[574+53+45+35+65+765+234]
# print(sum(list18))

# # n14

# list19=["Azizbek","Anvar","Bexruz","Shaxlom"]
# print(list19.copy())
# print(list19.append("Islom"))
# print(list19)

# # n15

# list99=["Azizbek","Islombek","Anvar","Bexruz"]
# list55=["Shaxlom","Sevara","Salima","Abdulhamid"]
# print(list99+list55)

# #16

# list66=["Shaxlom","Sevara","Salima","Islom","Anvar","bexruz"]
# print(list66.index("bexruz"))


# # n17

# sonlar = [66, 55, 44, 33, 22]


# son = 44


# if son in sonlar:
#     print(f"{son} ro‘yxatda mavjud.")
# else:
#     print(f"{son} ro‘yxatda mavjud emas.")
    
#     # n18
    
    
# list00=[15**2],[12**2],[13**2]
# print(list00)

# # n19

# list98=["Shaxlom","Sevara","Salima","Islom","Anvar","bexruz"]
# print(list98.index("bexruz"))
# print(list98)

# # n20
# list777=["bexruz","anvar","otabek","waxlom"]




# # n21

# son_royxati=(1,2,3,4,6,5,7,6,8,9,11,54,33)
# # toq_sonlar=1,3,5,7,9,11,33
# # juvt_sonlar=2,4,6,6,8,54
# toq_sonlar=son_royxati[0]
# juft_sonlar=son_royxati[0]
# for qol in son_royxati :
#     if qol<=toq_sonlar :
#         toq_sonlar=qol
    
#     if qol>=juft_sonlar :
#         juft_sonlar=qol
        
# print(toq_sonlar,juft_sonlar)        
    
    
#     #n22
    
# # list234=["Azizbek","Anvar","Islombek","Bexruz","Otabek","Saidakbar","Saidansaf","Bexruz"]
# # print(set(list234))



# unique_elements=list(set(list10))
# print("Takrorlanmagan elementlar")




# def my_sorted(list1):
#     list2=list1.sort()
#     retrun(list1)
    
# print(my_sorted([15,343,43,52,64,86,2]))    



# def aziz(son1: int,son2: int,son3: int)->float:
#     average=(son1+son2+son3)/3
#     return average

# a,b,c=int(input("1-sonni kiriting")),int(input("2-sonni kiriting")),int(input("3-sonni kiriting"))

# print(aziz(a,b,c))

# text54=input("xoxlagan gapingizni yozing!")
# print(len(text54))

# # def fak(a):
# #     natija=1
# #     for i in range(1, a +1):
# #         natija *=i 
# #         return natija
# # son_royxati1=int=input("Son kiriting")
# # print("faktorial:",fak(son_royxati1))
    




# #Listdagi eng kotta va eng kichik sonni toping

# list1=[12,43,53,74,84,42,75,73,84,25,1,4,2,7,5,74,35,53]
# juftli=list1[0]
# juftsiz=list1[0]
# for tel in list1:
#     if tel<=juftsiz:
#         juftsiz=tel

#     if tel>=juftli:
#         eng_kottasi=tel

# print(juftli,juftsiz)


# def palindrommi(pal1):
#     pal1=pal1.lower().replace(" ", "")
#     return pal1 == pal1[::-1]
# print(palindrommi("nok"))
# print(palindrommi("grusha"))  
# print(palindrommi("bu palinadromi?"))


# text2="azizbek"
# text1="anvar"
# text3="islom"


# print(text2.capitalize(),text1.capitalize(),text3.capitalize())


# def eng_kota_element(text65):
#     return max(text65.values())
# print(eng_kota_element({"a":8,"b":7,"c":9}))


# def alyowa(royxat):
#     return list(set(royxat))
# print(alyowa([1,1,2,2,3,3,4,4,5,5,6,6]))


# list76=input("2-xoxlagan bita sozni bir neci marta yoziwingiz mukmun!")
# print(list76.count)



# list32=["azizbek","anvar","islom","otabek"]
# list33=["saidansaf","saidakbar","bexruz","waxlo","sevara"]
# print(list32+list33)

# list1=[-324,-53,53,64,732,-63,62,74,83,73,75,26,-43,-43,74,474,-73,-64]
# musbat_sonlar=[]
# for son in list1:
#     if son>0:
#         musbat_sonlar.append(son)   
# print(musbat_sonlar)


# list87=[23,63,45346,53,867,84]
# sonlar_yigindisi=0
# for son4 in list87:
#     sonlar_yigindisi+=son4  
# print(sonlar_yigindisi)

# # n21

# matn=input("yana bir marta matn kiriting")
# print(matn.count)


# print('n22')
# def kesishma(lst1: list, lst2: list):
#     return list(set(lst1).intersection(set(lst2)))
# list88=[645,47,347,1758,853,48,27]
# list89=[654,656,262,824,33,4743,7]
# print(kesishma(list88,list89))

# print('n23')
# def tub(j: int) -> bool:
#     if j <= 1:
#         return False
#     for i in range(2, j):
#         if j % i == 0:
#             return False
#     return True

# print(tub(12))
# print(tub(3))
# print(tub(2))

# print('n25')
# def ism_sorovchi(gap: str):
#     return




#1
def sonlarni_ortaca_qiymati(*args):
    kopayuvci = 1
    for son1 in args:
        kopayuvci *= son1
    return kopayuvci 
print(sonlarni_ortaca_qiymati(7,6,5))
    
def tanishtiruv(**kwargs):
    for it in kwargs.keys():
        print(f"--{kwargs[it]}")
        
print(tanishtiruv(ism="Azizbek",Familya="Abduraximov",yow="14", hobiy="cs1.6"))

# 3



    
        
    
        
    