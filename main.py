
from wsgiref.simple_server import make_server


def application(environ, start_response):
    status = '200 OK'

    path = environ.get('PATH_INFO', '/')

    if path == '/':
        response = 'Welcome to WSQL class home page'

    elif path == '/about':
        response = 'Welcome to WSQL class about page'

    elif path == '/contact':
        response = 'Welcome to WSQL class contact page'

    else:

        response = '404 Not Found'

    headers = [('Content-Type', 'text/plain; charset=utf-8')]

    start_response(status, headers)

    return [response.encode('utf-8')]


# if __name__ == '__main__':
    server = make_server(('localhost', 8000), application)

    print('Serving on port 8000.....')
    server.serve_forever()





#
# app = Flask(__name__)
#
#
# @app.route('/')
# def hello_world():
#     return 'Hello, World!'
#
# headers = [('Content-type', 'text/plain, charset=utf-8', )]
#     start_response(status, headers)
#     # return [b'wsgi class']
#     return [response.encode('utf-8')]


