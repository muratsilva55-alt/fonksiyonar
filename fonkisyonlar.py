from colorama import Back,Fore,Style
import fontstyle
def topla(sayi1,sayi2):
    global sonuc
    sonuc=sayi1+sayi2
    return sonuc
def cıkart(sayi1,sayi2):
    global sonuc
    sonuc=sayi1-sayi2
    return sonuc
def carp(sayi1,sayi2):
    global sonuc
    sonuc=sayi1*sayi2
    return sonuc
def bol(sayi1,sayi2):
    global sonuc
    sonuc=sayi1/sayi2
    return sonuc

#ANA PROGRAM

text = fontstyle.apply(
    '1. sayı', 'bold/Italic/red/INVERSE/2UNDERLINE/GREEN_BG')
sayi1=int(input(text))
text2 = fontstyle.apply(
    '2. sayı', 'bold/Italic/red/INVERSE/2UNDERLINE/GREEN_BG')

sayi2=int(input(text2))

islem=input(Back.LIGHTCYAN_EX+Fore.RED+"""MENÜ
===============================
1.topla
2.cıkart
3.carp
4.bol
===============================""")

if islem=="1":
    topla(sayi1,sayi2)
    print(Fore.BLACK,sonuc)
elif islem=="2":
    cıkart(sayi1,sayi2)
    print(Fore.BLACK,sonuc)
elif islem=="3":
    carp(sayi1,sayi2)
    print(Fore.BLACK,sonuc)
elif islem=="4":
    bol(sayi1,sayi2)
    print(Fore.BLACK,sonuc)
else:
    print("yanlış bu")