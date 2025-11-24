import copy
import time

class HistoryItem:
    def __init__(self,item,currentTime):
        self.item = copy.deepcopy(item)
        self.itemTime = currentTime

    def GetItem(self):
        return copy.deepcopy(self.item)

    def GetTime(self):
        return self.itemTime

class HistoryTracker:
    def __init__(self,maxItemCount=10,maxDuration=None):
        self.maxHistoryItemCount = maxItemCount
        self.maxHistoryDuration = maxDuration
        self.historyItems = []

    def Add(self,item):
        currentTime = time.time_ns() // 1000000
        historyItem = HistoryItem(item,currentTime)
        self.historyItems.append(historyItem)
        self.Expire()

    def Expire(self):
        if (not self.maxHistoryItemCount is None):
            self.ExpireHistoryItemCount()
        if (not self.maxHistoryDuration is None):
            self.ExpireHistoryItemDuration()

    def ExpireHistoryItemCount(self):
        historyItemCount = len(self.historyItems)
        while (historyItemCount > self.maxHistoryItemCount):
            self.historyItems.pop(0)
            historyItemCount = historyItemCount - 1

    def ExpireHistoryItemDuration(self):
        historyItemCount = len(self.historyItems)
        latestTime = self.historyItems[historyItemCount - 1].GetTime()
        while True:
            historyItemCount = len(self.historyItems)
            if (historyItemCount == 1):
                break
            oldestTime = self.historyItems[0].GetTime()
            duration = latestTime - oldestTime
            if (duration > self.maxHistoryDuration):
                self.historyItems.pop(0)
            else:
                break

    def FindAgedItem(self,maxAge):
        itemCount = len(self.historyItems)
        lastItem = self.historyItems[itemCount - 1]
        lastItemTime = lastItem.GetTime()
        itemIndex = itemCount - 2
        while (itemIndex >= 0):
            currentItem = self.historyItems[itemIndex]
            currentItemTime = currentItem.GetTime()
            duration = abs(lastItemTime - currentItemTime)
            if (duration > maxAge):
                return currentItem
            itemIndex = itemIndex - 1

        return self.historyItems[0]

    def GetHistory(self,maxAge=None):
        itemCount = len(self.historyItems)
        firstHistoryItem = self.historyItems[0]
        lastHistoryItem = self.historyItems[itemCount-1]
        if (not maxAge is None):
            firstHistoryItem = self.FindAgedItem(maxAge)
        duration = lastHistoryItem.GetTime() - firstHistoryItem.GetTime()

        firstItem = firstHistoryItem.GetItem()
        lastItem = lastHistoryItem.GetItem()
        #print('duration:%d\n%s\n%s' % (duration,str(firstItem),str(lastItem)))

        return duration, firstItem, lastItem

