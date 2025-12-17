from spyne import Application, rpc, ServiceBase, Unicode, Integer
from spyne.protocol.soap import Soap11
from spyne.server.wsgi import WsgiApplication

class UserService(ServiceBase):

    @rpc(Unicode, Unicode, Unicode ,Integer, _returns=Unicode)
    def processUser(ctx, name, dob, city ,randomNumber):
        return f"Hello {name}, DOB: {dob}, City: {city}, Number: {randomNumber} processed successfully"

application = Application(
    [UserService],
    'http://example.com/userservice',
    in_protocol=Soap11(validator='lxml'),
    out_protocol=Soap11()
)

wsgi_application = WsgiApplication(application)

if __name__ == '__main__':
    from wsgiref.simple_server import make_server
    server = make_server('127.0.0.1', 8000, wsgi_application)
    print("SOAP Server running at http://127.0.0.1:8000")
    server.serve_forever()
