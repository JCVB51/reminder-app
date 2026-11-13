from livereload import Server

from app import create_app


app = create_app()

if __name__ == '__main__':
    server = Server(app.wsgi_app)

    server.watch('app/static/*.css')
    server.watch('app/static/*.js')
    server.watch('app/templates/*.html')

    server.serve()
