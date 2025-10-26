import socket

class CServer():
    def __init__(self):
        self.m_IP = "127.0.0.1"
        self.m_Port = 8888
        self.m_MaxSize = 1024
        self.m_Socket = None

    def run(self):
        print("Server Start")
        # 创建套接字对象
        oSocket = socket.socket()

        # 设置端口可复用
        oSocket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        # 绑定并监听对应端口
        oSocket.bind((self.m_IP, self.m_Port))

        # 最多等待5个连接，超过后拒绝连接
        oSocket.listen(5)

        self.m_Socket = oSocket

        while True:
            print("服务端启动：等待客户端连接")
            # 调用accept()方法, 这里会一直阻塞、直到客户端连接了该端口
            # 然后生成oLink，oLink也是socket对象，它是本次某个客户端连接到服务器的实体
            oLink, oAddr = oSocket.accept()

            sMsg = oLink.recv(self.m_MaxSize)
            print("收到客户端消息 %s" % sMsg)

            sReply = sMsg + b" OK"
            #服务器向客户端发送sReply
            oLink.sendall(sReply)

            #通信完成，关闭连接
            oLink.close()

            #继续while True循环体，等待下一个客户端连接



oServer = CServer()
oServer.run()