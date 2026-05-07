import wx

import ConfigBook
class ConfigBookDialog(wx.Dialog):
	def __init__(self,parent,title='Configuration'):
		style = wx.CAPTION|wx.RESIZE_BORDER|wx.MAXIMIZE_BOX|wx.SYSTEM_MENU
		super().__init__(parent,wx.ID_ANY,title=title,style=style)

		self.__configBook = ConfigBook.ConfigBook(self)
		
		mainSizer = wx.BoxSizer(wx.VERTICAL)
		mainSizer.Add(self.__configBook,1,wx.EXPAND|wx.ALL,5)

		buttons = self.CreateButtonSizer(wx.OK)
		mainSizer.Add(buttons,0,wx.EXPAND|wx.ALL,5)
		self.SetSizerAndFit(mainSizer)
		self.SetSize(self.GetSizer().GetMinSize())

	def GetConfigBook(self):
		return self.__configBook

	def AddConfigItem(self,section,label,configItem,options=None):
		book = self.GetConfigBook()
		result =  book.AddConfigItem(section,label,configItem,options)
		book.InvalidateBestSize()
		self.GetSizer().Layout()
		self.Fit()

		return result

	def AddCustomConfigPanel(self,section,label,panel,options=None):
		book = self.GetConfigBook()
		result =  book.AddCustomConfigPanel(section,label,panel,options)
		if (not result):
			return result
		
		book.InvalidateBestSize()
		self.GetSizer().Layout()
		self.Fit()

		return result


	def ShowModal(self):
		configBook = self.GetConfigBook()
		page = configBook.GetCurrentPage()
		if (page):
			page.InvalidateBestSize()
			page.Layout()

		configBook.InvalidateBestSize()

		sizer = self.GetSizer()
		sizer.Layout()
		self.Fit()

		return super().ShowModal()
