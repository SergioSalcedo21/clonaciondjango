from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse

# Create your views here.

diccionario_horoscopos = {
        "aries": "Perderás tus llaves, pero encontrarás un taco extra en tu refri.",

        "tauro": "Un meme cambiará tu día más que cualquier motivador.",

        "geminis": "La señal del WiFi será tu mayor prueba esta semana.",

        "cancer": "Hoy brillarás... probablemente porque olvidaste apagar la estufa.",

        "leo": "Un desconocido te sonreirá, y sospecharás que quiere venderte seguros.",

        "virgo": "Harás una compra online y te arrepentirás al segundo 2.",

        "libra": "Tus plantas te juzgarán, pero sobrevivirán otro mes contigo.",

        "escorpio": "Tus chistes malos tendrán éxito… en el grupo equivocado.",

        "sagitario": "Recibirás un correo inesperado, pero será spam filosófico.",

        "capricornio": "Tus compañeros pensarán que sabes lo que haces, no los corrijas.",

        "acuario": "Tendrás un presentimiento... de que olvidaste algo en el súper.",

        "piscis": "El universo te dará señales, pero estarán en Comic Sans.",

        "ofiuco": None,
}

def index(request) :
    return HttpResponse("Hola Mundo!!!")

def aries (request) :
    return HttpResponse("Perderás tus llaves, pero encontraras un taco extra") #/ El request se puede llamar como sea. ej solicitud usuario

def tauro (request) :
    return HttpResponse("""
                        <h1>Tauro</h1>
                        <h2>Un meme cambiará tu día más que cualquier motivador.</h2>""")

# Atrapar error con try except
def horoscopo_por_signo(request, signo) :
    try :
        prediccion = diccionario_horoscopos[signo]
        return HttpResponse(f"Pediste el signo: {signo} y la prediccion es: {prediccion}")
    except : 
        return HttpResponseNotFound ("Ese signo no existe")

def horoscopo_por_signo_por_numero(request, signo) :
    try:
        keys_signos = list(diccionario_horoscopos.keys())

        if signo < 1 or signo > len(diccionario_horoscopos) :
            return HttpResponseNotFound ("El índice sale de los signos disponibles")
        else : 
            redirigir_signo = keys_signos[signo-1]
            #return HttpResponse(f"Quieres el signo {redirigir_signo}")
            #return HttpResponseRedirect(f"/horoscopo/{redirigir_signo}") # Redirección
            reverse_path = reverse("horoscopo_str", args=[redirigir_signo])
            return HttpResponseRedirect(reverse_path)

    except:
        return HttpResponseNotFound("Ocurrió un error")



