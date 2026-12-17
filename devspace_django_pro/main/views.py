from django.shortcuts import render
def home(request):
 return render(request,"main/home.html",{"tracks":[("01","Python asoslari","Sintaksis, o'zgaruvchilar va mantiqiy fikrlash.","STARTER","⌘"),("02","Django web","Web-saytlar, URL, view, template va database.","BACKEND","◈"),("03","Frontend dizayn","HTML, CSS va responsive interfeyslar.","DESIGN","✳")]})
