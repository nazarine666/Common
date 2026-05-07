"""
Extended Dialogs used primarily for attaching an automatic config item to various controls so that changes get reflected automatically in a config file.
"""

import wx
import wx.lib.agw.pygauge as pygauge

import ConfigItem
import HistoryTracker
class ConfigTextCtrl(wx.TextCtrl):
    """
    Module doc
    """

    def __init__(self,configItem,parent,id=wx.ID_ANY,value="",pos=wx.DefaultPosition,size=wx.DefaultSize,style=0,validator=wx.DefaultValidator,name=""):
        """
        Method doc
        """
        super().__init__(parent,id,value,pos,size,style,validator,name)
        self.__configItem = configItem

        value = self.__configItem.ReadStringValue()
        self.SetValue(value)

        self.Bind(wx.EVT_TEXT,self.OnEVT_TEXT)

    def PropogateEvent(self,event):
        """
        Method doc
        """
        self.GetParent().AddPendingEvent(event)

    def OnEVT_TEXT(self,event):
        """
        Method doc
        """
        value = self.GetValue()
        self.__configItem.WriteStringValue(value)
        self.PropogateEvent(event)

class ConfigFilePickerCtrl(wx.FilePickerCtrl):
    def __init__(self,configItem,parent,id=wx.ID_ANY,path="",message="",wildcard="",pos=wx.DefaultPosition,size=wx.DefaultSize,style=wx.FLP_DEFAULT_STYLE,validator=wx.DefaultValidator,name=""):
        super().__init__(parent,id,path,message,wildcard,pos,size,style|wx.PB_USE_TEXTCTRL,validator,name)
        self.__configItem = configItem

        value = self.__configItem.ReadStringValue()
        self.SetPath(value)

        textCtrl = self.GetTextCtrl()
        textCtrl.DragAcceptFiles(True)
        textCtrl.Bind(wx.EVT_DROP_FILES,self.OnFileDropped)

        self.Bind(wx.EVT_FILEPICKER_CHANGED,self.OnEVT_FILEPICKER_CHANGED)

    def PropogateEvent(self,event):
        self.GetParent().AddPendingEvent(event)

    def OnEVT_FILEPICKER_CHANGED(self,event):
        value = self.GetPath()
        self.__configItem.WriteStringValue(value)
        self.PropogateEvent(event)

    def OnFileDropped(self,event):
        filenames = event.GetFiles()
        if (len(filenames) == 0):
            return
        filename = filenames[0]
        self.SetPath(filename)

    def SetConfigValue(self,value):
        self.__configItem.WriteStringValue(value)

    def SetPath(self,value):
        super().SetPath(value)
        self.SetConfigValue(value)

class ConfigDirPickerCtrl(wx.DirPickerCtrl):
    def __init__(self,configItem,parent,id=wx.ID_ANY,path="",message="",pos=wx.DefaultPosition,size=wx.DefaultSize,style=wx.DIRP_DEFAULT_STYLE,validator=wx.DefaultValidator,name=""):
        super().__init__(parent,id,path,message,pos,size,style|wx.PB_USE_TEXTCTRL,validator,name)
        self.__configItem = configItem

        value = self.__configItem.ReadStringValue()
        self.SetPath(value)
        
        self.Bind(wx.EVT_DIRPICKER_CHANGED,self.OnEVT_DIRPICKER_CHANGED)
        textCtrl = self.GetTextCtrl()
        textCtrl.DragAcceptFiles(True)
        textCtrl.Bind(wx.EVT_DROP_FILES,self.OnFileDropped)

    def PropogateEvent(self,event):
        self.GetParent().AddPendingEvent(event)

    def SetConfigValue(self,value):
        self.__configItem.WriteStringValue(value)

    def OnEVT_DIRPICKER_CHANGED(self,event):
        value = self.GetPath()
        self.SetConfigValue(value)
        self.PropogateEvent(event)

    def SetPath(self,value):
        super().SetPath(value)
        self.SetConfigValue(value)

    def OnFileDropped(self,event):
        filenames = event.GetFiles()
        if (len(filenames) == 0):
            return
        filename = filenames[0]
        self.SetPath(filename)

    def SetConfigItem(self,configItem):
        self.__configItem = configItem
        value = self.__configItem.ReadStringValue()
        self.SetPath(value)

class LabelledCtrl(wx.Panel):
    def __init__(self,parent,orientation = wx.HORIZONTAL,labelBeforeCtrl = True,id=wx.ID_ANY,position=wx.DefaultPosition,size=wx.DefaultSize,style=wx.TAB_TRAVERSAL,name=''):
        super().__init__(parent,id,position,size,style,name)
        self.__labelBeforeCtrl = labelBeforeCtrl

        self.__mainSizer = wx.BoxSizer(orientation)


    def SetCtrl(self,label,ctrl):
        self.__label = wx.StaticText(self,wx.ID_ANY,label)
        if (self.__labelBeforeCtrl):
            self.__mainSizer.Add(self.__label)
            self.__mainSizer.Add(ctrl,1,wx.EXPAND|wx.ALL)
        else:
            self.__mainSizer.Add(ctrl,1,wx.EXPAND|wx.ALL)
            self.__mainSizer.Add(self.__label)

        self.SetSizerAndFit(self.__mainSizer)

class LabelledCtrlGrid(wx.Panel):
    def __init__(self,parent,labelBeforeCtrl = True,id=wx.ID_ANY,position=wx.DefaultPosition,size=wx.DefaultSize,style=wx.TAB_TRAVERSAL,name=''):
        super().__init__(parent,id,position,size,style,name)
        self.__labels=[]
        self.__ctrls=[]

        self.__labelBeforeCtrl = labelBeforeCtrl
        self.__mainSizer = wx.FlexGridSizer(cols=2)
        if (self.__labelBeforeCtrl):
            self.__mainSizer.AddGrowableCol(1,1)
        else:
            self.__mainSizer.AddGrowableCol(0,1)

        self.__mainSizer.SetFlexibleDirection(wx.HORIZONTAL)

        self.__rowInfo=[]
        self.SetSizerAndFit(self.__mainSizer)

    def AddCtrl(self,label,ctrl):
        staticText = wx.StaticText(self,wx.ID_ANY,label)
        self.__labels.append(staticText)
        self.__ctrls.append(ctrl)
        if (self.__labelBeforeCtrl):
            self.__mainSizer.Add(staticText)
            self.__mainSizer.Add(ctrl,0,wx.ALL|wx.EXPAND)
            self.__rowInfo.append([staticText,ctrl,1])
        else:
            self.__mainSizer.Add(ctrl,0,wx.ALL|wx.EXPAND)
            self.__mainSizer.Add(staticText)
            self.__rowInfo.append([ctrl,staticText,0])

        #self.__mainSizer.AddStretchSpacer()

        self.SetSizerAndFit(self.__mainSizer)
        self.Layout()

    def SetLabel(self,rowIndex,label):
        labelCtrl = self.__labels[rowIndex]
        labelCtrl.SetLabel(label)

    def HideRow(self,rowIndex):
        labelCtrl = self.__labels[rowIndex]
        ctrl = self.__ctrls[rowIndex]

        labelCtrl.Hide()
        ctrl.Hide()

    def ShowRow(self,rowIndex):
        labelCtrl = self.__labels[rowIndex]
        ctrl = self.__ctrls[rowIndex]

        labelCtrl.Show()
        ctrl.Show()

    def AddSpacer(self,value):
        self.__mainSizer.AddSpacer(value)
        self.__mainSizer.AddSpacer(value)

    def GetRows(self):
        return self.__mainSizer.GetRows()

    def ClearRows(self):
        self.__mainSizer.Clear(delete_windows=True)
        self.__rowInfo = []
        self.__labels = []
        self.__ctrls = []

    def GetControlAtPosition(self,position):
        targetX = position.x
        targetY = position.y
        for rowIndex in range(len(self.__rowInfo)):
            row = self.__rowInfo[rowIndex]
            left = row[0]
            right = row[1]
            ctrlIndex = row[2]
            ctrl = row[ctrlIndex]
            leftPosition = left.GetPosition()
            rightPosition = right.GetPosition()
            rightSize = right.GetSize()

            leftX = leftPosition.x
            topY = leftPosition.y
            rightX = rightPosition.x + rightSize.GetWidth()
            bottomY = rightPosition.y + rightSize.GetHeight()
            #print('[%d,%d] [%d,%d]' % (leftX,topY,rightX,bottomY))
            if ((targetY >=topY) and (targetY < bottomY)):
                return ctrl

        return None



class ConfigChoice(wx.Choice):
    def __init__(self,configItem,parent,id=wx.ID_ANY,pos=wx.DefaultPosition,size=wx.DefaultSize,choices=[],style=0,validator=wx.DefaultValidator,name=""):
        super().__init__(parent,id,pos,size,choices,style,validator,name)
        self.__configItem = configItem

        value = self.__configItem.ReadStringValue()
        choices = self.GetChoices()
        try:
            selectionIndex = choices.index(value)
        except ValueError as e:
            selectionIndex = -1
        
        if (selectionIndex != -1):
            self.SetSelection(selectionIndex)

        self.Bind(wx.EVT_CHOICE,self.OnEVT_CHOICE)

    def GetChoices(self):
        choices = []
        for choiceIndex in range(self.GetCount()):
            choice = self.GetString(choiceIndex)
            choices.append(choice)

        return choices

    def PropogateEvent(self,event):
        self.GetParent().AddPendingEvent(event)

    def OnEVT_CHOICE(self,event):
        selectionIndex = self.GetSelection()
        choices = self.GetChoices()
        if (selectionIndex >= 0) and (selectionIndex < len(choices)):
            self.__configItem.WriteStringValue(choices[selectionIndex])
        self.PropogateEvent(event)

class ConfigSpinCtrl(wx.SpinCtrl):
    def __init__(self,configItem,parent,id=wx.ID_ANY,value="",pos=wx.DefaultPosition,size=wx.DefaultSize,style=wx.SP_ARROW_KEYS,min=0,max=100,initial=0,name='wxSpinCtrl'):
        super().__init__(parent,id,value,pos,size,style,min,max,initial,name)
        self.__configItem = configItem

        configValue = self.__configItem.ReadIntegerValue()
        if (configValue is None):
            configValue = value

        if (configValue == ''):
            configValue = 0

        self.SetValue(configValue)

        self.Bind(wx.EVT_SPINCTRL,self.OnEVT_SPINCTRL)

    def PropogateEvent(self,event):
        self.GetParent().AddPendingEvent(event)

    def OnEVT_SPINCTRL(self,event):
        value = self.GetValue()
        self.__configItem.WriteIntegerValue(value)
        self.PropogateEvent(event)

PROGRESSBAR_TIME_ELAPSED    ='$$ELAPSED$$'
PROGRESSBAR_TIME_REMAIN     ='$$REMAIN$$'
PROGRESSBAR_CONTEXT         ='$$CONTEXT$$'
PROGRESSBAR_CONTEXT2        ='$$CONTEXT2$$'
PROGRESSBAR_CONTEXT3        ='$$CONTEXT3$$'
PROGRESSBAR_VALUE           ='$$VALUE$$'
PROGRESSBAR_TOTAL           ='$$TOTAL$$'

class ProgressBar(wx.Panel):
    def __init__(self,parent,id=wx.ID_ANY,maxRange=100,minDelta=0,historyCount=100,historyDuration = 10000,useCancelButton=False):
        super(ProgressBar,self).__init__(parent)
        self.__maxRange = maxRange
        self.__minDelta = minDelta
        self.__historyCount = historyCount
        self.__historyDuration = historyDuration
        self.__lastUpdatedTime  = wx.DateTime.Now().GetValue()
        self.__startTime        = self.__lastUpdatedTime

        self.__gauge = pygauge.PyGauge(self,wx.ID_ANY)
        self.SetRange(maxRange)
        self.SetFormat('')
        self.SetContext('')
        self.SetContext2('')
        self.SetContext3('')
        self.SetFinishText(None)


        self.__isCancelled = False
        self.__cancelButton = wx.Button(self,wx.ID_ANY,'Cancel')
        self.__cancelButton.Bind(wx.EVT_BUTTON,self.OnCancel)

        self.__mainSizer = wx.BoxSizer(wx.HORIZONTAL)
        self.__mainSizer.Add(self.__gauge,1,wx.EXPAND|wx.ALL)
        self.__mainSizer.Add(self.__cancelButton)

        self.SetSizerAndFit(self.__mainSizer)

    def SetFinishText(self,finishText):
        self.__finishText = finishText

    def ConstructFormat(self,formatComponents):
        newFormat = ' '.join(formatComponents)
        self.SetFormat(newFormat)
        return newFormat

    def OnCancel(self,event):
        self.__isCancelled = True

    def IsCancelled(self):
        return self.__isCancelled

    def SetRange(self,value):
        self.__maxRange = value
        self.__gauge.SetRange(value)

    def SetFormat(self,formatString):
        self.__formatString = formatString

    def SetContext(self,context):
        self.__context = context

    def SetContext2(self,context):
        self.__context2 = context

    def SetContext3(self,context):
        self.__context3 = context

    def Start(self):
        self.__isCancelled = False
        self.lastTimeRemainingString = '??:??:??'
        self.__history = HistoryTracker.HistoryTracker(maxItemCount = self.__historyCount,maxDuration = self.__historyDuration)
        self.__history.Add(0)
        self.__lastUpdatedTime  = wx.DateTime.Now().GetValue()
        self.__startTime        = self.__lastUpdatedTime
        self.Draw(0)

    def SetStatus(self,value):
        self.__gauge.SetDrawValue(draw=True,drawPercent=False,formatString = value)
        self.__gauge.Refresh()
        wx.Yield()

    def Finish(self):
        if (self.__finishText is None):
            self.Draw(self.__maxRange)
            return

        self.__gauge.SetDrawValue(draw=True,drawPercent=False,formatString = self.__finishText)
        self.__gauge.SetValue(self.__maxRange)
        self.__gauge.Refresh()
        wx.Yield()

    def SetValue(self,value,checkDelta=True):
        if (value == 0):
            self.Start()
            return
        if (value == self.__maxRange):
            self.Finish()
            return

        currentTime = wx.DateTime.Now().GetValue()
        deltaTime = currentTime - self.__lastUpdatedTime

        if (checkDelta):
            if (deltaTime < self.__minDelta):
                return

        self.__lastUpdatedTime = currentTime

        self.Draw(value)

    def Draw(self,value):
        currentTime = wx.DateTime.Now().GetValue()
        elapsedTime = currentTime - self.__startTime
        elapsedTimeString = self.ConvertMillisecondsToString(elapsedTime)

        self.__history.Add(value)
        historyDuration,historyFirstValue,historyLastValue = self.__history.GetHistory()

        completed = historyLastValue - historyFirstValue
        if (completed == 0):
            # No progress made
            timeRemainingString = self.lastTimeRemainingString
        else:
            rate = float(historyDuration)/float(completed)
            remainingValue = self.__maxRange - value
            timeRemaining = rate * float(remainingValue)
            timeRemainingString = self.ConvertMillisecondsToString(timeRemaining)
            self.lastTimeRemainingString = timeRemainingString

        formatString = self.__formatString
        formatString = formatString.replace(PROGRESSBAR_TIME_ELAPSED,elapsedTimeString)
        formatString = formatString.replace(PROGRESSBAR_TIME_REMAIN,timeRemainingString)
        formatString = formatString.replace(PROGRESSBAR_CONTEXT,self.__context)
        formatString = formatString.replace(PROGRESSBAR_CONTEXT2,self.__context2)
        formatString = formatString.replace(PROGRESSBAR_CONTEXT3,self.__context3)
        formatString = formatString.replace(PROGRESSBAR_VALUE,str(value))
        formatString = formatString.replace(PROGRESSBAR_TOTAL,str(self.__maxRange))
        self.__gauge.SetDrawValue(draw=True,drawPercent=False,formatString = formatString)
        self.__gauge.SetValue(value)
        self.__gauge.Refresh()
        wx.Yield()

    def ConvertMillisecondsToString(self,milliseconds):
        elapsedTime = milliseconds / 1000

        hours = int(elapsedTime / 3600)
        elapsedTime = elapsedTime - (hours * 3600)

        minutes = int(elapsedTime / 60)
        elapsedTime = elapsedTime - (minutes * 60)

        seconds = elapsedTime

        result = '%02d:%02d:%02d' % (hours,minutes,seconds)

        return result

class ProgressBarGroup(wx.Panel):
    def __init__(self,parent,id=wx.ID_ANY,maxRange=[100],minDelta=0,historyCount=100,historyDuration = 10000,useCancelButton=False):
        super(ProgressBarGroup,self).__init__(parent)
        self.__progressBars = []
        self.__mainSizer = wx.BoxSizer(wx.VERTICAL)
        for progressIndex in range(len(maxRange)):
            progressBar = ProgressBar(self,wx.ID_ANY,maxRange[progressIndex],minDelta,historyCount,historyDuration,useCancelButton)
            self.__mainSizer.Add(progressBar,0,wx.EXPAND|wx.ALL)
            self.__progressBars.append(progressBar)

        self.SetSizerAndFit(self.__mainSizer)

    def ConstructFormat(self,barNumber,formatComponents):
        return self.__progressBars[barNumber].ConstructFormat(formatComponents)

    def IsCancelled(self,barNumber = None):
        if (barNumber is None):
            for progressBar in self.__progressBars:
                if (progressBar.IsCancelled()):
                    return True
            return False

        return self.__progressBars[barNumber].IsCancelled()

    def SetRange(self,barNumber,value):
        self.__progressBars[barNumber].SetRange(value)

    def SetFormat(self,barNumber,formatString):
        self.__progressBars[barNumber].SetFormat(formatString)

    def SetContext(self,barNumber,context):
        self.__progressBars[barNumber].SetContext(context)

    def SetContext2(self,barNumber,context):
        self.__progressBars[barNumber].SetContext2(context)

    def SetContext3(self,barNumber,context):
        self.__progressBars[barNumber].SetContext3(context)

    def Start(self,barNumber=None):
        if (barNumber is None):
            for progressBar in self.__progressBars:
                progressBar.Start()
            return
        self.__progressBars[barNumber].Start()

    def Finish(self,barNumber=None):
        if (barNumber is None):
            for progressBar in self.__progressBars:
                progressBar.Finish()
            return
        self.__progressBars[barNumber].Finish()

    def SetValue(self,barNumber,value,checkDelta=True):
        self.__progressBars[barNumber].SetValue(value,checkDelta)

    def SetFinishText(self,barNumber,finishText):
        if (barNumber is None):
            for progressBar in self.__progressBars:
                progressBar.SetFinishText(finishText)
            return
        self.__progressBars[barNumber].SetFinishText(finishText)

    def SetStatus(self,barNumber,value):
        if (barNumber is None):
            for progressBar in self.__progressBars:
                progressBar.SetStatus(value)
            return
        self.__progressBars[barNumber].SetStatus(value)

class ConfigCheckBox(wx.CheckBox):
    def __init__(self,configItem,parent,id=wx.ID_ANY,label="",pos=wx.DefaultPosition,size=wx.DefaultSize,style=0,validator=wx.DefaultValidator,name=""):
        super().__init__(parent,id,label,pos,size,style,validator,name)
        self.__configItem = configItem

        value = self.__configItem.ReadBooleanValue()
        self.SetValue(value)
        
        self.Bind(wx.EVT_CHECKBOX,self.OnEVT_CHECKBOX)

    def PropogateEvent(self,event):
        self.GetParent().AddPendingEvent(event)

    def SetConfigValue(self,value):
        self.__configItem.WriteStringValue(str(value))

    def OnEVT_CHECKBOX(self,event):
        value = self.GetValue()
        self.SetConfigValue(value)
        self.PropogateEvent(event)

    def SetValue(self,value):
        super().SetValue(value)
        self.SetConfigValue(value)

    def SetConfigItem(self,configItem):
        self.__configItem = configItem
        value = self.__configItem.ReadBooleanValue()
        self.SetPath(value)

class ConfigSplitterWindow(wx.SplitterWindow):
    def __init__(self,configItem,parent):
        super().__init__(parent,wx.ID_ANY)
        self.SetConfigItem(configItem)
        self.__isReady = False

        self.Bind(wx.EVT_SPLITTER_SASH_POS_CHANGED,self.OnSashChanged)

    def OnSashChanged(self,event):
        if not self.__isReady:
            event.Skip()
            return
        currentSashPosition = self.GetSashPosition()
        self.__configItem.WriteIntegerValue(currentSashPosition)
        print('Sash position changed to %d' % (currentSashPosition))

    def SetSubWindowsVerticalSplit(self,window1,window2):
        self.SetSubWindows(window1,window2,True)

    def SetSubWindowsHorizontalSplit(self,window1,window2):
        self.SetSubWindows(window1,window2,False)

    def SetSubWindows(self,window1,window2,verticalSplit):
        window1.Reparent(self)
        window2.Reparent(self)

        sashPosition = self.__configItem.ReadIntegerValue()
        if sashPosition is None:
            sashPosition = 0
        print('Sash position read from config: %d' % (sashPosition))

        if (verticalSplit):
            self.SplitVertically(window1,window2,sashPosition)
        else:
            self.SplitHorizontally(window1,window2,sashPosition)

        print('Sash position set to %d' % (self.GetSashPosition()))

        def MakeReady():
            self.SetSashPosition(sashPosition)
            self.__isReady = True

        wx.CallAfter(MakeReady)

    def SetConfigItem(self,configItem):
        self.__configItem = configItem

class ArrayFileDropTarget(wx.FileDropTarget):
    def __init__(self, text_ctrl, save_callback):
        super().__init__()
        self.text_ctrl = text_ctrl
        self.save_callback = save_callback

    def OnDropFiles(self, x, y, filenames):
        if filenames:
            self.text_ctrl.SetValue(filenames[0])
            if self.save_callback:
                self.save_callback()
            return True
        return False

class ConfigArrayEditorPanel(wx.Panel):
    def __init__(self, parent, configFile, rootPath, itemPath, title=""):
        super().__init__(parent, wx.ID_ANY)
        
        self.configFile = configFile
        self.rootPath = rootPath
        self.itemPath = itemPath
        
        self.textCtrls = []
        self.selectedCtrl = None
        
        self.InitUI(title)
        self.LoadData()

    def InitUI(self, title):
        mainSizer = wx.BoxSizer(wx.VERTICAL)
        
        if title:
            titleLabel = wx.StaticText(self, label=title)
            font = titleLabel.GetFont()
            font.SetWeight(wx.FONTWEIGHT_BOLD)
            titleLabel.SetFont(font)
            mainSizer.Add(titleLabel, 0, wx.ALL, 5)
            
        contentSizer = wx.BoxSizer(wx.HORIZONTAL)
        
        # Left side: scrolled window for the list of text controls
        self.scrollPanel = wx.ScrolledWindow(self, wx.ID_ANY, style=wx.VSCROLL | wx.BORDER_SUNKEN)
        self.scrollPanel.SetScrollRate(5, 5)
        self.scrollPanel.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOW))
        
        self.listSizer = wx.BoxSizer(wx.VERTICAL)
        self.scrollPanel.SetSizer(self.listSizer)
        
        contentSizer.Add(self.scrollPanel, 1, wx.EXPAND | wx.ALL, 5)
        
        # Right side: control buttons
        btnSizer = wx.BoxSizer(wx.VERTICAL)
        self.btnNew = wx.Button(self, label="New")
        self.btnDelete = wx.Button(self, label="Delete")
        self.btnMoveUp = wx.Button(self, label="Move Up")
        self.btnMoveDown = wx.Button(self, label="Move Down")
        self.btnBrowse = wx.Button(self, label="Browse...")
        
        btnSizer.Add(self.btnNew, 0, wx.EXPAND | wx.BOTTOM, 5)
        btnSizer.Add(self.btnDelete, 0, wx.EXPAND | wx.BOTTOM, 5)
        btnSizer.Add(self.btnMoveUp, 0, wx.EXPAND | wx.BOTTOM, 5)
        btnSizer.Add(self.btnMoveDown, 0, wx.EXPAND | wx.BOTTOM, 5)
        btnSizer.Add(self.btnBrowse, 0, wx.EXPAND | wx.BOTTOM, 5)
        
        contentSizer.Add(btnSizer, 0, wx.ALIGN_TOP | wx.ALL, 5)
        
        mainSizer.Add(contentSizer, 1, wx.EXPAND | wx.ALL, 0)
        self.SetSizer(mainSizer)
        
        # Bind events
        self.btnNew.Bind(wx.EVT_BUTTON, self.OnNew)
        self.btnDelete.Bind(wx.EVT_BUTTON, self.OnDelete)
        self.btnMoveUp.Bind(wx.EVT_BUTTON, self.OnMoveUp)
        self.btnMoveDown.Bind(wx.EVT_BUTTON, self.OnMoveDown)
        self.btnBrowse.Bind(wx.EVT_BUTTON, self.OnBrowse)
        
        self.scrollPanel.Bind(wx.EVT_LEFT_DOWN, self.OnScrollPanelClick)
        
        self.UpdateButtons()

    def LoadData(self):
        items = self.configFile.ReadArray(self.rootPath)
            
        if items:
            for item in items:
                # Accommodate dictionary array formatting per ConfigFile's ReadArray
                if isinstance(item, dict):
                    val = item.get(self.itemPath, "")
                else:
                    val = str(item)
                self.AddTextCtrl(val)

    def SaveData(self):
        new_items = []
        for ctrl in self.textCtrls:
            val = ctrl.GetValue().strip()
            if val:
                new_items.append(val)
                
        # WriteArray handles saving according to self.configFile.autoCommit parameter
        self.configFile.WriteArray(self.rootPath, self.itemPath, new_items)

    def AddTextCtrl(self, value="", focus=False):
        container = wx.Panel(self.scrollPanel)
        container.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOW))
        
        ctrl = wx.TextCtrl(container, value=value, style=wx.BORDER_NONE | wx.TE_PROCESS_ENTER)
        
        # Enable drag and drop for paths
        dt = ArrayFileDropTarget(ctrl, self.SaveData)
        ctrl.SetDropTarget(dt)
        
        ctrl.Bind(wx.EVT_SET_FOCUS, self.OnCtrlFocus)
        ctrl.Bind(wx.EVT_KILL_FOCUS, self.OnCtrlKillFocus)
        ctrl.Bind(wx.EVT_TEXT_ENTER, self.OnCtrlEnter)
        ctrl.Bind(wx.EVT_TEXT, self.OnCtrlText)
        
        self.textCtrls.append(ctrl)
        ctrl.container = container
        
        csizer = wx.BoxSizer(wx.HORIZONTAL)
        csizer.Add(ctrl, 1, wx.EXPAND | wx.ALL, 2)
        container.SetSizer(csizer)
        
        # Click passthrough for the parent container panel
        container.Bind(wx.EVT_LEFT_DOWN, lambda evt, c=ctrl: self.OnContainerClick(evt, c))
        
        self.listSizer.Add(container, 0, wx.EXPAND | wx.BOTTOM, 1)
        
        self.scrollPanel.Layout()
        self.scrollPanel.FitInside()
        
        if focus:
            ctrl.SetFocus()
            self.SelectCtrl(ctrl)
            
        self.UpdateButtons()
        self.SaveData()

    def OnContainerClick(self, event, ctrl):
        ctrl.SetFocus()
        self.SelectCtrl(ctrl)
        event.Skip()

    def SelectCtrl(self, ctrl):
        if self.selectedCtrl and self.selectedCtrl != ctrl:
            try:
                self.selectedCtrl.container.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_WINDOW))
                self.selectedCtrl.container.Refresh()
            except RuntimeError:
                pass 
            
        self.selectedCtrl = ctrl
        if self.selectedCtrl:
            self.selectedCtrl.container.SetBackgroundColour(wx.SystemSettings.GetColour(wx.SYS_COLOUR_HIGHLIGHT))
            self.selectedCtrl.container.Refresh()
            
        self.UpdateButtons()

    def OnCtrlFocus(self, event):
        ctrl = event.GetEventObject()
        self.SelectCtrl(ctrl)
        event.Skip()

    def OnCtrlKillFocus(self, event):
        event.Skip()

    def OnCtrlEnter(self, event):
        ctrl = event.GetEventObject()
        idx = self.textCtrls.index(ctrl)
        if idx == len(self.textCtrls) - 1:
            self.AddTextCtrl(focus=True)
        else:
            self.textCtrls[idx + 1].SetFocus()
        event.Skip()

    def OnCtrlText(self, event):
        self.SaveData()
        event.Skip()

    def OnScrollPanelClick(self, event):
        self.SelectCtrl(None)
        self.scrollPanel.SetFocus()
        event.Skip()

    def OnNew(self, event):
        self.AddTextCtrl(focus=True)

    def OnDelete(self, event):
        if not self.selectedCtrl:
            return
            
        idx = self.textCtrls.index(self.selectedCtrl)
        container = self.selectedCtrl.container
        
        self.textCtrls.remove(self.selectedCtrl)
        self.listSizer.Detach(container)
        container.Destroy()
        
        self.selectedCtrl = None
        
        if self.textCtrls:
            new_idx = min(idx, len(self.textCtrls) - 1)
            self.textCtrls[new_idx].SetFocus()
            self.SelectCtrl(self.textCtrls[new_idx])
            
        self.scrollPanel.Layout()
        self.scrollPanel.FitInside()
        self.UpdateButtons()
        self.SaveData()

    def OnMoveUp(self, event):
        if not self.selectedCtrl:
            return
            
        idx = self.textCtrls.index(self.selectedCtrl)
        if idx > 0:
            val1 = self.textCtrls[idx].GetValue()
            val2 = self.textCtrls[idx - 1].GetValue()
            
            self.textCtrls[idx - 1].SetValue(val1)
            self.textCtrls[idx].SetValue(val2)
            
            self.SelectCtrl(self.textCtrls[idx - 1])
            self.textCtrls[idx - 1].SetFocus()
            self.SaveData()

    def OnMoveDown(self, event):
        if not self.selectedCtrl:
            return
            
        idx = self.textCtrls.index(self.selectedCtrl)
        if idx < len(self.textCtrls) - 1:
            val1 = self.textCtrls[idx].GetValue()
            val2 = self.textCtrls[idx + 1].GetValue()
            
            self.textCtrls[idx + 1].SetValue(val1)
            self.textCtrls[idx].SetValue(val2)
            
            self.SelectCtrl(self.textCtrls[idx + 1])
            self.textCtrls[idx + 1].SetFocus()
            self.SaveData()

    def OnBrowse(self, event):
        if not self.selectedCtrl:
            self.AddTextCtrl(focus=True)
            
        dlg = wx.DirDialog(self, "Choose a directory:", style=wx.DD_DEFAULT_STYLE | wx.DD_DIR_MUST_EXIST)
        if dlg.ShowModal() == wx.ID_OK:
            self.selectedCtrl.SetValue(dlg.GetPath())
            self.SaveData()
        dlg.Destroy()

    def UpdateButtons(self):
        has_sel = self.selectedCtrl is not None
        idx = self.textCtrls.index(self.selectedCtrl) if has_sel else -1
        
        self.btnDelete.Enable(has_sel)
        self.btnMoveUp.Enable(has_sel and idx > 0)
        self.btnMoveDown.Enable(has_sel and idx < len(self.textCtrls) - 1)
