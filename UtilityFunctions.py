import os
import sys
import datetime

import HistoryTracker

def ListDirectory(rootFolder,validationFunction = None):
    contents = os.listdir(rootFolder)
    dirnames    = []
    filenames   = []

    for content in contents:
        fullPath = os.path.join(rootFolder,content)
        if (os.path.isdir(fullPath)):
            dirnames.append(content)
        else:
            if (validationFunction is None):
                filenames.append(content)
            else:
                if (validationFunction(fullPath)):
                    filenames.append(content)

    return (rootFolder,dirnames,filenames)

def WalkDirectory(rootFolder,validationFunction = None):
    root,dirs,files = ListDirectory(rootFolder,validationFunction)
    fullPaths = []
    for filename in sorted(files):
        fullPath = os.path.join(root,filename)
        fullPaths.append(fullPath)

    for dirname in sorted(dirs):
        fullPath = os.path.join(root,dirname)
        fullPaths = fullPaths + WalkDirectory(fullPath,validationFunction)

    return fullPaths

def ExeFolderNewFilename(newFilename):
    executable = os.path.abspath(sys.argv[0])
    dirname,filename = os.path.split(executable)
    fullPath = os.path.join(dirname,newFilename)

    return fullPath

def FilenameExtension(fullPath):
    path,filename = os.path.split(fullPath)
    basename,extension = os.path.splitext(filename)
    if (len(extension) == 0):
        return extension
    if (extension[0] == '.'):
        extension = extension[1:]

    return extension

def ExeFolderNewExtension(newExtension):
    executable = os.path.abspath(sys.argv[0])
    fullPath = FullPathNewExtension(executable,newExtension)
    return fullPath

def FullPathNewExtension(originalFullPath,newExtension):
    dirname,filename = os.path.split(originalFullPath)
    basename,extension = os.path.splitext(filename)

    fullPath = os.path.join(dirname,'%s.%s' % (basename,newExtension))

    return fullPath



def HumanVolume(value,unit='Bytes'):
    limits =	[
					[5000000000,'GB',1000000000],
					[5000000,'MB',1000000],
					[5000,'KB',1000],
                ]
    result =  '%d %s' % (value,unit)
    for limit in limits:
        limitValue = limit[0]
        limitUnit = limit[1]
        limitDiv = limit[2]
        if (value > limitValue):
            result = '%.2f %s' % (float(value)/float(limitDiv),limitUnit)
            break

    return result

def SafeFilename(filename,defaultReplacement='',customReplacements={}):
    invalidChars = '<>:"/\\|?*'
    replacements = {}
    for ch in invalidChars:
        if ch in customReplacements:
            replacements[ch]=customReplacements[ch]
        else:
            replacements[ch]=defaultReplacement

    for ch in replacements:
        filename = filename.replace(ch,replacements[ch])

    return filename

class ProgressTracker(object):
    def __init__(self,updateMilliSeconds=100,historyCount=100,historyDuration=10000):
        self.__updateDelta = float(updateMilliSeconds)/1000.0
        self.__historyCount = historyCount
        self.__historyDuration = historyDuration

    def DeltaToSeconds(self,delta):
        seconds = float((delta.days*86400)+delta.seconds) + (float(delta.microseconds) / 1000000.0)
        return seconds

    def Start(self):
        self.__initialTime      = datetime.datetime.now()
        self.__lastProgressTime = None
        self.__lastTime         = None
        self.__history = HistoryTracker.HistoryTracker(maxItemCount = self.__historyCount,maxDuration = self.__historyDuration)

    def Set(self,value):
        currentTime = datetime.datetime.now()
        updateRequired = False
        if (self.__lastTime is None):
            updateRequired = True
        else:
            delta = currentTime - self.__lastTime
            deltaSeconds = self.DeltaToSeconds(delta)
            if (deltaSeconds > self.__updateDelta):
                updateRequired = True

        if (not updateRequired):
            return
        self.__lastTime = currentTime
        self.__history.Add(value)

    def Progress(self,maxValue,checkDelta=False):
        currentTime = datetime.datetime.now()
        if (self.__lastProgressTime is None):
            self.__lastProgressTime = currentTime

        if (checkDelta):
            delta = currentTime - self.__lastProgressTime
            deltaSeconds = self.DeltaToSeconds(delta)
            if (deltaSeconds < self.__updateDelta):
                return None
            self.__lastProgressTime = currentTime

        duration,firstValue,lastValue = self.__history.GetHistory()
        completed = lastValue - firstValue
        if (completed == 0):
            return None

        elapsedTime = currentTime - self.__initialTime

        duration = float(duration) / 1000.0
        rate = float(duration)/float(completed)
        remainingValue = maxValue - lastValue
        timeRemaining = rate * float(remainingValue)
        #debug='remainValue %d rate %f timeLeft %f' % (remainingValue,rate,timeRemaining)
        remainingDelta = datetime.timedelta(seconds=timeRemaining)
        #debug = 'dur %d, first %d last %d comp %d remV %d remS %.2f (%s)' % (duration,firstValue,lastValue,completed,remainingValue,timeRemaining,str(remainingDelta))
        endTime = currentTime + remainingDelta
        percentage = float(lastValue)/float(maxValue)

        retVal = {
                'initial':self.__initialTime,
                'current':currentTime,
                'elapsed':elapsedTime,
                'end':endTime,
                'remaining':remainingDelta,
                'percentage':percentage
                }
        return retVal





