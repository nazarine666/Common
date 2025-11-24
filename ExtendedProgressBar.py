import wx
import wx.lib.agw.pygauge as pygauge

import HistoryTracker

FORMAT_TIME_ELAPSED = '{:TIME_ELAPSED:}'
FORMAT_TIME_REMAINING = '{:TIME_REMAINING:}'
class ExtendedProgressBar(wx.Panel):
    def __init__(self,parent,id=wx.ID_ANY,maxRange=100,updateIncrement=00,historyDuration=10000):
        super(ExtendedProgressBar,self).__init__(parent)
        self.updateIncrement = updateIncrement
        self.historyDuration = historyDuration

        self.gauge = pygauge.PyGauge(self,wx.ID_ANY)
        self.SetRange(maxRange)
        self.SetFormatString('')

        self.mainSizer = wx.BoxSizer(wx.VERTICAL)
        self.mainSizer.Add(self.gauge,0,wx.EXPAND|wx.ALL)
        self.SetSizerAndFit(self.mainSizer)

    def SetDrawValue(self,draw=True,drawPercent=True,font=None,colour=wx.BLACK,formatString = ''):
        self.SetFormatString(formatString)

    def SetBorderColour(self,colour):
        self.gauge.SetBorderColour(colour)

    def SetRange(self,maxRange):
        self.startTime = wx.DateTime.Now().GetValue()
        self.lastTimeUpdate = self.startTime
        self.lastTimeRemainingString = '??:??:??'
        self.maxRange = maxRange
        self.gauge.SetRange(maxRange)
        self.historyTracker = HistoryTracker.HistoryTracker(maxDuration=self.historyDuration)
        self.historyTracker.Add(0)

    def SetFormatString(self,formatString):
        self.formatString = formatString

    def SetValue(self,value):
        currentTime = wx.DateTime.Now().GetValue()
        elapsedTime = currentTime - self.lastTimeUpdate
        displayAllowed = False
        if (value == 1):
            displayAllowed = True
        if (value == self.maxRange):
            displayAllowed = True
        if (self.updateIncrement == 0):
            displayAllowed = True
        if (elapsedTime > self.updateIncrement):
            displayAllowed = True

        if (not displayAllowed):
            return
        self.lastTimeUpdate = currentTime
        self.historyTracker.Add(value)

        duration,firstValue,lastValue = self.historyTracker.GetHistory()

        timeTakenString = ''
        timeRemainingString = ''
        completed = lastValue - firstValue

        totalTime = currentTime - self.startTime

        timeTakenString = self.ConvertMillisecondsToString(totalTime)
        if (completed == 0):
            timeRemainingString = self.lastTimeRemainingString
        else:
            if (duration == 0):
                timeRemainingString = self.lastTimeRemainingString
            else:
                rate = float(duration) / float(completed)
                remaining = self.maxRange - value
                timeRemaining = rate * float(remaining)
                timeRemainingString = self.ConvertMillisecondsToString(timeRemaining)
                self.lastTimeRemainingString = timeRemainingString

        formatString = self.formatString
        formatString = formatString.replace(FORMAT_TIME_ELAPSED,timeTakenString)
        formatString = formatString.replace(FORMAT_TIME_REMAINING,timeRemainingString)
        self.gauge.SetDrawValue(draw=True,drawPercent=False,formatString = formatString)
        self.gauge.SetValue(value)
        self.gauge.Refresh()

    def ConvertMillisecondsToString(self,milliseconds):
        elapsedTime = milliseconds / 1000
        seconds = elapsedTime % 60
        hours = int(elapsedTime / 3600)
        elapsedTime = elapsedTime - (3600 * hours)
        minutes = int(elapsedTime / 60)
        elapsedTime = elapsedTime - (60 * minutes)
        seconds = elapsedTime

        result = '%02d:%02d:%02d' % (hours,minutes,seconds)

        return result

    def SetStatus(self,message):
        self.gauge.SetDrawValue(draw=True,drawPercent=False,formatString = message)
        self.gauge.Refresh()

