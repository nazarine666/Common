import wx

import ExtendedDialogs
import ConfigItem

class ConfigPanel(wx.Panel):
	def __init__(self,parent):
		super().__init__(parent,wx.ID_ANY)

		self.CreateScreen()

	def CreateScreen(self):
		self.__grid = ExtendedDialogs.LabelledCtrlGrid(self)

		self.__mainSizer = wx.BoxSizer(wx.VERTICAL)
		self.__mainSizer.Add(self.__grid,1,wx.EXPAND|wx.ALL)

		self.SetSizerAndFit(self.__mainSizer)

	def AddConfigItem(self,label,configItem,options=None):
		ctrl = None
		parent = self.__grid

		variableType = configItem.GetVariableType()
		if (variableType == ConfigItem.TYPE_STRING):
			ctrl = ExtendedDialogs.ConfigTextCtrl(configItem,parent)
		elif (variableType == ConfigItem.TYPE_INTEGER):
			ctrl = ExtendedDialogs.ConfigTextCtrl(configItem,parent)
		elif (variableType == ConfigItem.TYPE_BOOLEAN):
			ctrl = ExtendedDialogs.ConfigCheckBox(configItem,parent)
		elif (variableType == ConfigItem.TYPE_FILE):
			message = ''
			wildcard = ''
			if (not options is None):
				key = 'message'
				if (key in options):
					message = options[key]
				key = 'wildcard'
				if (key in options):
					wildcard = options[key]
			ctrl = ExtendedDialogs.ConfigFilePickerCtrl(configItem,parent,wx.ID_ANY,message,wildcard)
		elif (variableType == ConfigItem.TYPE_DIRECTORY):
			message = ''
			if (not options is None):
				key = 'message'
				if (key in options):
					message = options[key]
			ctrl = ExtendedDialogs.ConfigDirPickerCtrl(configItem,parent,wx.ID_ANY,message)
		elif (variableType == ConfigItem.TYPE_FLOAT):
			ctrl = ExtendedDialogs.ConfigTextCtrl(configItem,parent)

		if (ctrl is None):
			print('NONE %s' %(str(variableType)))
		
		#print('ctrl %s' %(ctrl.GetSizer().GetMinSize()))
		self.__grid.AddCtrl(label,ctrl)
		idealSize = self.__mainSizer.GetMinSize()
		self.__grid.SetMinSize(idealSize)

		self.Layout()
		self.GetParent().SendSizeEvent()

		return ctrl
