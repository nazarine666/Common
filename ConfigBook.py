import wx

import ConfigPanel

class ConfigBook(wx.Notebook):
	def __init__(self,parent):
		super().__init__(parent,wx.ID_ANY)
		self.__pages = {}

	def AddConfigItem(self,section,label,configItem,options=None):
		sectionKey = section.lower()
		if (sectionKey in self.__pages):
			page = self.__pages[sectionKey]
		else:
			page = ConfigPanel.ConfigPanel(self)
			self.AddPage(page,section)
			self.__pages[sectionKey] = page

		ctrl = page.AddConfigItem(label,configItem,options)
		return ctrl

	def AddCustomConfigPanel(self,section,label,panel,options=None):
		sectionKey = section.lower()
		if (sectionKey in self.__pages):
			return False
		
		page = panel
		page.Reparent(self)
		self.AddPage(page,section)
		self.__pages[sectionKey] = page

		return True