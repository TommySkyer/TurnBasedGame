# -*- coding: utf-8 -*-

from .perform import CBaseAttack

class CWarrior(object):
	
	def __init__(self, iSide, iPos):
		self.m_Side = iSide		# 0进攻方 1防守方
		self.m_Pos = iPos		# 1 2 3号位置
		self.m_Perform = []
		
	def Config(self, oWar, sOwnerName):
		self.m_War = oWar
		self.m_OwnerName = sOwnerName
		self.m_Att = 1	#攻击
		self.m_Def = 0	#防御
		self.m_Speed = 1#行动速度
		self.m_HP = 3	#生命值
		self.m_HPMax = 3
		
		oBaseAttack = CBaseAttack(self)
		self.m_Perform.append(oBaseAttack)
		
	def Name(self):
		return "%s的%s号位" % (self.m_OwnerName, self.m_Pos%3)
		
	def IsAlive(self):
		return self.m_HP > 0
	
	def Action(self):
		for oPerform in self.m_Perform:
			oPerform.Perform()
			
	def GetEnemy(self):
		lstEnemy = []
		for oEnemy in self.m_War.m_Warrior:
			if oEnemy.m_Side == self.m_Side:
				continue
			lstEnemy.append(oEnemy)
		return lstEnemy
	
	def Release(self):
		self.m_War = None
		self.m_Perform = []