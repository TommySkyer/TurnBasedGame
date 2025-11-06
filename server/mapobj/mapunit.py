# -*- coding: utf-8 -*-

'''
地图上的物件
'''
from pubdefines import TupleTime
from . import astar
from pubcore import Functor
from .defines import UNIT_PLAYER

import pubglobalmanager
import timecontrol

class CMapUnit(object):
	
	m_Type = UNIT_PLAYER
	m_MoveTime = 0.4				#移动一格所需的时间
	
	def __init__(self, oMap, iUnitIdx):
		self.m_Map = oMap
		self.m_UnitIdx = iUnitIdx
		self.m_Pos = (0, 0)			#坐标
		self.m_Owner = 0
		
		self.m_Moving = 0			#是否在移动中
		self.m_MovePath = []		#移动坐标路径  如[(1,1), (2,1), (3,1)]
		self.m_MovePathIdx = 0		#走到了路径第X序号的坐标
		self.m_StepStart = (0, 0)	#从坐标出发的时间
		self.m_NewMovePos = None	#移动过程中，改变目的地
		
	def Config(self, iUnitIdx, tPos):
		self.m_UnitIdx = iUnitIdx
		self.m_Pos = tPos
		
	def Save(self):
		data = {}
		data["Pos"] = self.m_Pos
		return data
	
	def Load(self, data):
		if not data:
			return
		self.m_Pos = data["Pos"]
		
	def Name(self):
		return ""
		
	def Refresh(self):
		oSocketManager = pubglobalmanager.GetGlobalManager("socketmgr")
		oCommand = pubglobalmanager.GetGlobalManager("commandctrl")
		lstPackInfo = self.GetPackInfo()
		for iSocket in oSocketManager.GetAllSocket():
			oCommand.S2CRefreshMapUnit(iSocket, lstPackInfo)
	
	def GetPackInfo(self):
		return []
	
	def Move(self, tMovePos):
		oAStar = astar.AStar(self.m_Map.m_Block, self.m_Pos, tMovePos)
		lstPath = oAStar.start()
		if not lstPath:
			return
		if not self.m_Moving:
			self.m_Moving = 1
			self.m_StepStart = TupleTime()
			self.m_MovePathIdx = 0
			self.m_MovePath = lstPath
			oCB = Functor(UnitMoveStep, self.m_UnitIdx)
			timecontrol.Call_Out(oCB, self.m_MoveTime, "Move%s" % self.m_UnitIdx)
			self.Refresh()
		else:
			self.m_NewMovePos = tMovePos
			
	def MoveStepDone(self):
		self.m_MovePathIdx += 1
		self.m_Pos = self.m_MovePath[self.m_MovePathIdx]
		if not self.m_NewMovePos:
			if self.m_MovePathIdx >= len(self.m_MovePath)-1:
				self.ClearMove()
				self.Refresh()
				return
			tNextPos = self.m_MovePath[self.m_MovePathIdx+1]
			if self.m_Map.IsBlock(tNextPos):
				self.ClearMove()
				self.Refresh()
				return
			self.m_StepStart = TupleTime()
			oCB = Functor(UnitMoveStep, self.m_UnitIdx)
			timecontrol.Call_Out(oCB, self.m_MoveTime, "Move%s" % self.m_UnitIdx)
			self.Refresh()
		else:
			self.m_Moving = 1
			oAStar = astar.AStar(self.m_Map.m_Block, self.m_Pos, self.m_NewMovePos)
			lstPath = oAStar.start()
			if not lstPath:
				self.ClearMove()
				self.Refresh()
				return
			self.m_StepStart = TupleTime()
			self.m_MovePathIdx = 0
			self.m_MovePath = lstPath
			self.m_NewMovePos = None
			oCB = Functor(UnitMoveStep, self.m_UnitIdx)
			timecontrol.Call_Out(oCB, self.m_MoveTime, "Move%s" % self.m_UnitIdx)
			self.Refresh()
			
	def ClearMove(self):
		self.m_Moving = 0
		self.m_StepStart = (0, 0)
		self.m_MovePathIdx = 0
		self.m_MovePath = []
		self.m_NewMovePos = None
		
	def Release(self):
		self.m_Map = None
	
		
class CPlayerUnit(CMapUnit):
	
	m_Type = UNIT_PLAYER
	
	def Config(self, iPlayer, tPos):
		self.m_Owner = iPlayer
		self.m_Pos = tPos
		
	def Name(self):
		return "玩家%s" % self.m_Owner
		
	def GetPackInfo(self):
		return [self.m_UnitIdx, self.m_Type, self.m_Pos, self.m_Owner, self.m_Moving, 
			self.m_StepStart, self.m_MovePathIdx, self.m_MovePath]
		
		
def UnitMoveStep(iUnitIdx):
	oMap = pubglobalmanager.GetGlobalManager("map")
	oUnit = oMap.GetUnit(iUnitIdx)
	if not oUnit:
		return
	oUnit.MoveStepDone()
	