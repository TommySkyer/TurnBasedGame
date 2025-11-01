# -*- coding: utf-8 -*-
from . import link

import traceback
import socket

'''
这里仅提供服务端代码，使用多线程实现并发发送/接收数据
首先执行初始化，得到socket管理器，它管理着当前所有的连接对象
oManager = CSocketManger()
oManger.Start()

当accept()执行完毕，新连接产生时，我们使用CSocketManager管理器将这个连接oLink保存起来，
后续如果需要向这个连接发送数据，那么执行oLink.sendall()即可
而oLink本身继承于threading.Thread，oLink生成时会创建一个子线程，其在while循环中不断等待接收数据，不受主线程干扰。
如果主线程需要向客户端发送消息，那么可以从管理器找到指定的客户端连接oSocket，然后执行oSocket.sendall()即可
这样就达到并发的接收和发送数据

'''

class CSocketManager(object):
	
	def __init__(self):
		self.m_UID = 0		#socket编号
		self.m_Socket = None
		self.m_dItem = {}

	#产生新的客户端索引
	def NewUID(self):
		self.m_UID += 1
		return self.m_UID

	def Start(self):
		self.m_Socket = socket.socket()
		self.m_Socket.bind(("127.0.0.1", 6666))
		self.m_Socket.listen(5)
		
		while True:
			sockobj, address = self.m_Socket.accept()	#接入一个新连接
			iUID = self.NewUID()
			ip, port = address
			self.NewItem(iUID, sockobj, ip, port)
	
	def NewItem(self, iUID, sockobj, ip, port):
		oLink = link.CLink(iUID, sockobj, ip, port)	#管理连接对象，同时使用多线程不断等待执行recv(),等待接收连接数据
		self.m_dItem[iUID] = oLink
