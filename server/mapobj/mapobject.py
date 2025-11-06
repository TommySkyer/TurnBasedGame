# -*- coding: utf-8 -*-
from . import mapdata
from . import mapunit

import war

class CMap(object):
	
	def __init__(self):
		self.m_UnitIdx = 0	
		self.m_MapUnit = {}
		self.m_Block = []	#二维数组
		
	def Init(self):
		self.m_Block = mapdata.BLOCK
		
	def NewUnitIdx(self):
		self.m_UnitIdx += 1
		return self.m_UnitIdx
	
	def GetUnit(self, iUnitIdx):
		return self.m_MapUnit.get(iUnitIdx, None)
	
	def NewPlayerUnit(self, iPlayer):
		iUnitIdx = self.NewUnitIdx()
		oUnit = mapunit.CPlayerUnit(self, iUnitIdx)
		self.m_MapUnit[iUnitIdx] = oUnit
		return oUnit
	
	def PlayerEnter(self, oPlayer):
		oUnit = self.GetUnit(oPlayer.m_MapUnitIdx)
		if not oUnit:
			oUnit = self.NewPlayerUnit(oPlayer.m_ID)
			oUnit.Config(oPlayer.m_ID, oPlayer.m_BirthPos)
			oUnit.Load(oPlayer.m_CacheUnitData)
			oPlayer.SetMapUnitIdx(oUnit.m_UnitIdx)
		for oUnit in self.m_MapUnit.values():
			oUnit.Refresh()
		
	def IsBlock(self, tPos):
		iWidth, iHight = tPos
		return self.m_Block[iHight][iWidth]
		
	def UnitMove(self, iUnitIdx, tMovePos):
		oUnit = self.GetUnit(iUnitIdx)
		if not oUnit:
			return
		if self.IsBlock(tMovePos) or tMovePos == oUnit.m_Pos:
			return
		oUnit.Move(tMovePos)
		
	def EnterFight(self, oPlayer, iFightUnitIdx):
		oTarget = self.GetUnit(iFightUnitIdx)
		oPlayerUnit = self.GetUnit(oPlayer.m_MapUnitIdx)
		if not oTarget or not oPlayerUnit:
			return
		if not isinstance(oTarget,mapunit.CPlayerUnit):
			return
		#if abs(oTarget.m_Pos[0]-oPlayerUnit.m_Pos[0]) + abs(oTarget.m_Pos[1]-oPlayerUnit.m_Pos[1]) != 1:
		#	return
		try:
			oWar = war.NewWar()
			oWar.Config(oPlayerUnit, oTarget)
			oWar.WarStart()
		except Exception as e:
			print(e)
