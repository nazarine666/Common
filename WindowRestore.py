import wx
import tkinter as tk



def WindowOpened(window,configFile,rootKey=None):
    rootKey = GetBaseKey(rootKey,configFile)

    x = configFile.ReadIntegerValue(GetItemKey(rootKey,'X'),default=None)
    y = configFile.ReadIntegerValue(GetItemKey(rootKey,'Y'),default=None)
    width = configFile.ReadIntegerValue(GetItemKey(rootKey,'Width'),default=None)
    height = configFile.ReadIntegerValue(GetItemKey(rootKey,'Height'),default=None)

    if (x is not None and y is not None):
        window.SetPosition(wx.Point(x,y))

    if (width is not None and height is not None):
        window.SetSize(wx.Size(width,height))

def WindowClosed(window,configFile,rootKey=None):
    rootKey = GetBaseKey(rootKey,configFile)
    position = window.GetPosition()
    size = window.GetSize()

    x = position.x
    y = position.y
    width = size.GetWidth()
    height = size.GetHeight()

    print('rootKey = %s' % (rootKey))
    configFile.WriteIntegerValue(GetItemKey(rootKey,'X'),x)
    configFile.WriteIntegerValue(GetItemKey(rootKey,'Y'),y)
    configFile.WriteIntegerValue(GetItemKey(rootKey,'Width'),width)
    configFile.WriteIntegerValue(GetItemKey(rootKey,'Height'),height)

def GetItemKey(rootKey,itemKey):
    result = '%s/%s' % (rootKey,itemKey)

    return result

def GetBaseKey(rootKey,configFile):
    if (rootKey is None):
        rootKey = '/'
    else:
        rootKey = '/%s/' % (rootKey)

    monitorLayout = configFile.SafeTag(GetMonitorLayout())
    configKey = '%sMonitorLayout_%s' % (rootKey,monitorLayout)

    return configKey

def GetMonitorLayout():
    monitorDetails = []
    root = tk.Tk()
    screen_width = root.winfo_vrootwidth()
    screen_height = root.winfo_vrootheight()
    resolution = '%dx%d' % (screen_width,screen_height)
    name = 'Unknown'
    position = '0x0'
    monitorDetail = '%s_%s_%s' % (name,resolution,position)
    monitorDetails.append(monitorDetail)

    result = '_'.join(monitorDetails)
    return result