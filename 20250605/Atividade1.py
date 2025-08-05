letra = str(input("Digite a letra ou símbolo que você quer verificar: ")).lower()
if letra in ("a", "e", "i", "o", "u"):
    print("A Letra digitada é vogal!")
elif letra in "b,c,d,f,g,h,j,k,l,m,n,p,q,r,s,t,v,w,x,y,z":
    print("A letra digitada é consoante")
else:
    print("A letra digitada é símbolo")
