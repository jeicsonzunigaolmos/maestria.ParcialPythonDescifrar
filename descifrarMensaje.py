"""MY NAME IS MAXIMUS DECIMUS MERIDIUS COMMANDER OF THE ARMIES OF THE NORTH GENERAL OF THE FELIX LEGIONS AND LOYAL SERVANT TO THE TRUE EMPEROR MARCUS AURELIUS FATHER TO A MURDERED SON HUSBAND TO A MURDERED WIFE AND I WILL HAVE MY VENGEANCE IN THIS LIFE OR THE NEXT"""
#mynameismaximusdecimusmeridiuscommanderofthearmiesofthenorthgeneralofthefelixlegionsandloyalservanttothetrueemperormarcusaureliusfathertoamurderedsonhusbandtoamurderedwifeandiwillhavemyvengeanceinthislifeorthenext
#zchdzqtrzdytzirgqstzirzqltgtirsezzdhgqleanmqdlztqreanmqhelnmfqhqldueanmqaqutyuqftehrdhguecdurqlodhnnenmqnliqqzvqlelzdlsirdilqutiradnmqlnedzilgqlqgrehmirbdhgnedzilgqlqgktaqdhgtktuumdoqzcoqhfqdhsqthnmtrutaqelnmqhqyn
#--------------------------------------------------------------------------------------------
#construccion de abecedario
#--------------------------------------------------------------------------------------------
#acdefghi
#dsgqafmt
import itertools
#--------------------------------------------------------------------------------------------
def productoCartesiano(palabra,abecedario,mensajeCifrado):
  combinaciones=[]
  encontradas=[]
  for i in itertools.product(abecedario, repeat=len(palabra)):
    concatenar="".join(i)
    combinaciones.append(concatenar)
  for i in combinaciones:
    print("--->:",i)
    if i in mensajeCifrado:
      encontradas.append(mensajeCifrado.replace(i,"["+palabra+"]"))
  return encontradas
#--------------------------------------------------------------------------------------------
"""MY NAME IS MAXIMUS DECIMUS MERIDIUS COMMANDER OF THE ARMIES OF THE NORTH GENERAL OF THE FELIX LEGIONS AND LOYAL SERVANT TO THE TRUE EMPEROR MARCUS AURELIUS FATHER TO A MURDERED SON HUSBAND TO A MURDERED WIFE AND I WILL HAVE MY VENGEANCE IN THIS LIFE OR THE NEXT"""
palabras=["aeiou"]
abecedario=["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]
mensajeCifrado="zchdzqtrzdytzirgqstzirzqltgtirsezzdhgqleanmqdlztqreanmqhelnmfqhqldueanmqaqutyuqftehrdhguecdurqlodhnnenmqnliqqzvqlelzdlsirdilqutiradnmqlnedzilgqlqgrehmirbdhgnedzilgqlqgktaqdhgtktuumdoqzcoqhfqdhsqthnmtrutaqelnmqhqyn"
#--------------------------------------------------------------------------------------------
f=open('salida.txt','a')
for palabra in palabras:
  listaOpciones=productoCartesiano(palabra,abecedario,mensajeCifrado)
  for i in listaOpciones:
    f.write("-------------------------------------------------------")
    f.write("\n")
    f.write(i)
    f.write("\n")
f.close()
#--------------------------------------------------------------------------------------------