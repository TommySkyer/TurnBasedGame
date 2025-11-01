# -*- coding: utf-8 -*-
#client socket instance

import pubdefines
import threading
import pubglobalmanager
import struct
import json
import commandctrl

from . import defines

class CLink(threading.Thread):
	def __init__(self, uid, oSocket, ip, port):
		threading.Thread.__init__(self)
		self.m_ID = uid
		self.m_oSocket = oSocket
		self.m_IP = ip
		self.m_Port = port
		self.m_MaxSize = 1024
		self.start()
	
	def run(self):
		while True:		#子线程不断等待接收数据
			sData = self.m_oSocket.recv(self.m_MaxSize)
			self.Recv(sData)

	def Recv(self, sData):
		self.m_sData += sData
		print("收到数据 %s" % sData)

	def Send(self, sData):
		self.m_oSocket.sendall(sData)
