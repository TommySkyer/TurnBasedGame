def BroadcastMsg(oLink):
	sMsg = oLink.UnpackHead()
	print("执行者执行: 执行对全服广播消息 : %s" % sMsg)