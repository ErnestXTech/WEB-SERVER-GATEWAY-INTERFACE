
from wsgiref.simple_server import make_server
from pyramid.config import Configurator



def home(request):
     Response = 'Welcome to pyramid home page'
     return Response
def student(request):
    Response ='Welcome to pyramid student page'
    return Response
def about(request):
    Response = 'Welcome to about page'
    return Response


# if __name__ == '__main__':

    with Configurator() as config:
        config.add_route('home', '/')
        config.add_route('student', '/student')
        config.add_route('about', '/about')
        config.add_view(home, route_name='home')
        config.add_view(student, route_name='student')
        config.add_view(about, route_name='about')
        app = config.make_wsgi_app()

    server = make_server('localhost', 8000, app)
    print('Serving on http://localhost:8000/')
    server.serve_forever()
