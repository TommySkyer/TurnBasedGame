# -*- coding: utf-8 -*-
import threading
import struct

'''
tcp本身是基于流式传输的，意味着客户端每次执行recv()接收到的流，不一定是完整的数据，可能需要等待第二次recv()拼凑出完整的数据。
这里通过在每次发送的串前添加4字节的串长度，来切割连续的流成为单独的串
'''

class CLink(threading.Thread):
	def __init__(self, uid, oSocket, ip, port):
		threading.Thread.__init__(self)
		self.m_ID = uid
		self.m_oSocket = oSocket
		self.m_IP = ip
		self.m_Port = port
		self.m_MaxSize = 1024
		self.m_sData = ""		#缓存已接收的流
		self.start()

	def run(self):
		while True:
			sData = self.m_oSocket.recv(self.m_MaxSize)
			self.Recv(sData)
			
	def Send(self, dData):
		iSize = len(sData)
		iTotalSize = iSize + 4
		sSize = struct.pack("i", iTotalSize)			#将串的长度转换成byte类型
		sTotalStr = sSize + sData						#将串的长度添加到串的前4个字节

		iCount = (iTotalSize - 1)//self.m_MaxSize +1 	#如果串的长度超过最大限制，则拆分成多个串
		for i in range(iCount):
			iBegin = self.m_MaxSize * i
			iEnd = iBegin + self.m_MaxSize
			sSubSend = sTotalStr[iBegin:iEnd]
			self.m_oSocket.sendall(sSubSend)

	def Recv(self, sData):
		self.m_sData += sData
		while True:
			iLen = len(self.m_sData)
			if iLen < 4:				
				return
			sSize = self.m_sData[:4]				#流的前4字节，解析出的数字代表了流的长度
			iSize = struct.unpack("i", sSize)[0]
			if iSize > iLen:						#未发完，继续等待
				return
			sPack = self.m_sData[4:iSize]			#取下前4字节
			self.m_sData = self.m_sData[iSize:]		#按照长度截取流
			print("收到数据 %s" % sData)
			

