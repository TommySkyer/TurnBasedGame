# -*- coding: utf-8 -*-

import sys
import threading

'''
这里使用锁机制，当oThread1执行到self.m_Lock.acquire()时，获取到锁
当oThread2也执行到self.m_Lock.acquire()时，发现锁已经被获取了，那么oThread2会阻塞，直到oThread1释放了
这样就使得两个线程不会同时修改同一份数据，避免了线程不安全的情况
'''

class CTest():
	
	def __init__(self):
		self.m_Count = 0
		self.m_Lock = threading.Lock()
		
	def DoThreadAdd(self):
		self.m_Lock.acquire()		#线程获取到锁
		for _ in range(1000000):
			self.m_Count = self.m_Count + 1
		self.m_Lock.release()		#释放锁
		
	def DoTest(self):
		oThread1 = threading.Thread(target=self.DoThreadAdd)	#创建线程1执行DoThreadAdd方法
		oThread2 = threading.Thread(target=self.DoThreadAdd)
		oThread1.start()
		oThread2.start()
		
		oThread1.join()		#等待线程1执行完毕
		oThread2.join()		#等待线程2执行完毕
		print(self.m_Count)	#200w
		
		
CTest().DoTest()