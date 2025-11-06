import socket

class CClient():
    def __init__(self):
        self.m_IP = "127.0.0.1"
        self.m_Port = 8888
        self.m_MaxSize = 1024
    def run(self):
        self.m_Socket = socket.socket()
        print("客户端 启动")
        self.m_Socket.connect((self.m_IP, self.m_Port))

        # 调用sendall()方法，向服务器发送数据
        sPack = b"Hello Socket Server"
        self.m_Socket.sendall(sPack)

        # 调用recv()方法，接收服务器返回的数据
        sReply = self.m_Socket.recv(self.m_MaxSize)
        print("客户端收到消息", sReply)
        self.m_Socket.close()



oClient = CClient()
oClient.run()
