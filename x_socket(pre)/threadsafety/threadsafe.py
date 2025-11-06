# -*- coding: utf-8 -*-

import sys
import threading

'''
线程oThread1和oThread2在并发执行时，共同访问了m_Count属性。
那么有可能出现oThread1和oThread2刚读取到m_Count的值，比如是100，oThread2先完成了+1运算，将m_Count的值改成101
而oThread1过一会得到执行结果m_Count=100+1=101,再对m_Count进行赋值，即101
可见本应为101+1=102的m_Count，错误的得到101
这就是线程访问共同数据时，造成不安全的情况
'''

class CTest():
	
	def __init__(self):
		self.m_Count = 0
		
	def DoThreadAdd(self):
		for _ in range(1000000):
			self.m_Count = self.m_Count + 1
		
	def DoTest(self):
		oThread1 = threading.Thread(target=self.DoThreadAdd)	#创建线程1执行DoThreadAdd方法
		oThread2 = threading.Thread(target=self.DoThreadAdd)
		oThread1.start()
		oThread2.start()
		
		oThread1.join()		#等待线程1执行完毕
		oThread2.join()		#等待线程2执行完毕
		print(self.m_Count)	#执行结果小于200w
		
		
CTest().DoTest()