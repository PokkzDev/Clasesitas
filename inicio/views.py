from django.shortcuts import render

def index(request):
    clientes = [
        {'nombre': 'Brad Pitt', 'descripcion': 'Papi Ricky', 'foto': 'bradpitt.jpg'},
        {'nombre': 'Geralt of Rivia', 'descripcion': 'The Witcher', 'foto': 'geraltofrivia.jpg'},
        {'nombre': 'Paul Rudd', 'descripcion': 'Ant Man', 'foto': 'paulrudd.jpg'},
        
    ]

    data = {
        'Clientes': clientes,
    }
    return render(request, 'inicio/index.html', data )