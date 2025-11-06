# -*- coding: utf-8 -*-

import dbctrl.saveobject
import pubglobalmanager
import warreport.report

class CPlayer(dbctrl.saveobject.CSaveData):
	
	m_BirthPos = (1, 1)
	
	def __init__(self, iPlayer):
		super(CPlayer, self).__init__(iPlayer)
		self.m_SocketID = -1		#连接的编号
		self.m_MapUnitIdx = -1		#地图上小人编号
		self.m_ReportMgr = warreport.report.CReportMgr(iPlayer)
		self.m_CacheUnitData = {}	#地图上小人的数据
		
	def GetKey(self):
		return "player_%s" % self.m_ID
	
	def Load(self, dData):
		if not dData:
			return
		super(CPlayer, self).Load(dData)
		self.m_ReportMgr.Load(dData["Report"])
		self.m_CacheUnitData = dData["Unit"]
		
	def Save(self):
		dData = super(CPlayer, self).Save()
		dData["Report"] = self.m_ReportMgr.Save()
		
		oMap = pubglobalmanager.GetGlobalManager("map")
		oUnit = oMap.GetUnit(self.m_MapUnitIdx)
		dData["Unit"] = oUnit.Save() if oUnit else {}
		return dData

	def SetSocketID(self, iID):
		self.m_SocketID = iID
		
	def SetMapUnitIdx(self, iIdx):
		self.m_MapUnitIdx = iIdx
		
	def New(self):
		super(CPlayer, self).New()
		self.Set("NewFlag", 1)
		
	def IsNew(self):
		return self.Query("NewFlag", 0)
		
	def NewCreate(self, sPwd):
		self.Set("Pwd", sPwd)
		self.Set("Name", "玩家%s"%self.m_ID)
		
	def Name(self):
		return self.Query("Name", "")

	def RealLogin(self):
		oMap = pubglobalmanager.GetGlobalManager("map")
		oMap.PlayerEnter(self)
		self.Delete("NewFlag")
		
		oCommand = pubglobalmanager.GetGlobalManager("commandctrl")
		oCommand.S2CLoginSuc(self.m_SocketID)
		

#登录成功前的协议，内存无玩家对象
def LoginCommand(oLink):
	iSubProtocol = oLink.UnpackHead()
	if iSubProtocol == 1:
		LoginCheck(oLink)

#登录成功后的协议，内存有玩家对象
def GameCommand(oLink):
	iPlayerID = oLink.GetPlayerID()
	oObjManager = pubglobalmanager.GetGlobalManager("saveobjmanager")
	oPlayer = oObjManager.GetItem(iPlayerID)
	if not oPlayer:
		return
	iSubProtocol = oLink.UnpackHead()
	if iSubProtocol == 1:
		PlayerMove(oPlayer, oLink)
	elif iSubProtocol == 2:
		EnterFight(oPlayer, oLink)
	
def PlayerMove(oPlayer, oLink):
	x = oLink.UnpackHead()
	y = oLink.UnpackHead()
	oMap = pubglobalmanager.GetGlobalManager("map")
	oMap.UnitMove(oPlayer.m_MapUnitIdx, (x,y))
	
def EnterFight(oPlayer, oLink):
	iFightUnitIdx = oLink.UnpackHead()
	oMap = pubglobalmanager.GetGlobalManager("map")
	oMap.EnterFight(oPlayer, iFightUnitIdx)
	
def LoginCheck(oLink):
	#oPlayer对象的管理器
	oObjManager = pubglobalmanager.GetGlobalManager("saveobjmanager")
	sPlayerID = oLink.UnpackHead()
	sClientPwd = oLink.UnpackHead()
	iPlayerID = int(sPlayerID)
	oPlayer = oObjManager.GetItem(iPlayerID)
	if not oPlayer:						
		oPlayer = CPlayer(iPlayerID)
		oPlayer.Init()	
	
    #该账号无历史数据，即第一次创建账号
	if oPlayer.IsNew():
        #执行初始化逻辑，比如设置sClientPwd为该账号初始密码
		oPlayer.NewCreate(sClientPwd)
        
        #一些登录相关变量的设置
		oPlayer.SetSocketID(oLink.m_ID)
		oLink.SetPlayerID(iPlayerID)
        
        #执行登录后续流程比如 刷新数据等
		oPlayer.RealLogin()				
		return
	
    #该账号有历史数据，即旧账号，需要校验密码
	sPwd = oPlayer.Query("Pwd")			
	if sPwd != sClientPwd:
		return
	oPlayer.SetSocketID(oLink.m_ID)
	oLink.SetPlayerID(iPlayerID)
    #执行登录后续流程比如 刷新数据等
	oPlayer.RealLogin()	