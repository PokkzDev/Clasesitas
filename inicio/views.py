from django.shortcuts import render

def index(request):

    #Lista que retorna clientes y los envia a la plantilla de index.html SOlamente en caso que usen carousel, o que quieran retoran datos a la vista.
    clientes = [
        {'nombre': 'Brad Pitt', 'descripcion': 'Papi Ricky', 'foto': 'bradpitt.jpg'},
        {'nombre': 'Geralt of Rivia', 'descripcion': 'The Witcher', 'foto': 'geraltofrivia.jpg'},
        {'nombre': 'Paul Rudd', 'descripcion': 'Ant Man', 'foto': 'paulrudd.jpg'},
        
    ]

    data = {
        'Clientes': clientes,
    }
    return render(request, 'inicio/index.html', data )