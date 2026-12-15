from datetime import datetime


class LoggingMiddleware:

  def __init__(self, app):
    self.app = app

  def __call__(self, environ, start_response):
    method = environ.get('REQUEST_METHOD', 'GET')
    path = environ.get('PATH_INFO', '/')
    timestamp = datetime.now()
    print(f'{method} {path} [{timestamp}]')
    return self.app(environ, start_response)
