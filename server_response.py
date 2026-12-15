
def app(environ, start_response):
    start_response('200 OK', [('Content-Type', 'text/html')])
    return [b'Hello World!']

if __name__ == '__main__':
    try:
        from wsgiref.simple_server import make_server
        httpd = make_server('', 3333, app)
        print('serving at port', httpd.server_port)
        httpd.serve_forever()
    except KeyboardInterrupt:
        print('Goodbye!')
