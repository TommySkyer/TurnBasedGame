import socket
import marshal
import importlib

class CServer(object):
	
	def __init__(self):
		self.m_RecvPackInfo = []
		self.m_Socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
		self.m_Socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
		self.m_Socket.bind(("127.0.0.1", 8888))
		self.m_Socket.listen(5)
		self.m_MaxSize = 1024
		
	def Start(self):
		while True:
			oLink, tAddress = self.m_Socket.accept()
			sData = oLink.recv(self.m_MaxSize)
			lstPack = marshal.loads(sData)
			
			#记录列表
			self.m_RecvPackInfo = lstPack 
			g_CommandMgr.OnCommand(self)
	
	#截取数据的第一个元素  例[1,"Hello"] -> 1
	def UnpackHead(self):
		if not self.m_RecvPackInfo:
			return None
		return self.m_RecvPackInfo.pop(0)

class CCommandManager():
	def __init__(self):
		self.InitCommand()
	
	def InitCommand(self):
		self.m_CommandDict = {
			#1对应test模块的BrocastMsg方法
			1 : ("action", "BroadcastMsg"),
		}

	def OnCommand(self, oLink):
		#截取列表中的第一个元素
		iProtocol = oLink.UnpackHead()
		if not iProtocol in self.m_CommandDict:
			return 
		sImport, sFunc = self.m_CommandDict[iProtocol]
		
		#根据文件名导入对应的模块
		oModule = importlib.import_module(sImport)
		
		#在模块中找到对应方法
		oFunc = getattr(oModule, sFunc, None)
		if not oFunc:
			return
		
		#调用方法
		oFunc(oLink)
	
g_CommandMgr = CCommandManager()
CServer().Start()