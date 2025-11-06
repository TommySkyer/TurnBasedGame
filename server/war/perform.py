# -*- coding: utf-8 -*-
from pubcore import RandomList
from .defines import *

class CPerform(object):
	
	def __init__(self, oWarrior):
		self.m_Warrior = oWarrior
		
	def Perform(self):
		pass
	
	
class CBaseAttack(CPerform):
	
	def Perform(self):
		lstEnemy = self.m_Warrior.GetEnemy()
		lstEnemy = [oEnemy for oEnemy in lstEnemy if oEnemy.IsAlive()]
		if not lstEnemy:
			return
		oTarget = RandomList(lstEnemy)
		iDamage = self.m_Warrior.m_Att - oTarget.m_Def
		iReadDamage = min(oTarget.m_HP, iDamage)
		oTarget.m_HP = oTarget.m_HP-iReadDamage
		
		oWar = self.m_Warrior.m_War
		oReport = oWar.m_Report
		oReport.AddMsg(MSG_ATTACK, self.m_Warrior.Name(), self.m_Warrior.m_Pos, oTarget.Name(), oTarget.m_Pos, iReadDamage)
		
		
		