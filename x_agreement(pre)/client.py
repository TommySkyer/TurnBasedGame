import socket
import marshal


class CClient():
    def __init__(self):
        self.m_IP = "127.0.0.1"
        self.m_Port = 8888
        self.m_MaxSize = 1024

    def run(self):
        self.m_Socket = socket.socket()
        self.m_Socket.connect((self.m_IP, self.m_Port))

        # 准备要发送的数据，这里使用marshal模块将数据序列化为字节流
        # 
        # 这里学习协议，1 表示 "向服务器全体玩家发送消息"  后面是消息的具体值

        lstPack = [1, "hello world"]

        # 序列化数据
        sPack = marshal.dumps(lstPack)

        print("客户端 启动，发送数据:", sPack)

        self.m_Socket.sendall(sPack)

oClient = CClient()
oClient.run()     
