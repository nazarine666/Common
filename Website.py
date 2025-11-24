import os
import sys
import requests
import string
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from urllib.parse import urlparse
import hashlib
import pathlib
import time

from Debugger import *

class Website(object):
    def __init__(self,url):
        DebugFunctionEntry()
        self.baseURL = url
        DebugFunctionLeave()

    def SoupText(self,text):
        DebugFunctionEntry()
        soup = BeautifulSoup(text,'html.parser')
        DebugFunctionLeave()
        return soup

    def SoupPage(self,page):
        soup = self.SoupText(page.content)
        return soup

    def CacheFilename(self,url):
        DebugFunctionEntryVariable(url)
        hashDigits = hashlib.sha256(url.encode()).hexdigest()
        cacheFilename = hashDigits + '.dat'
        DebugFunctionLeaveVariable(cacheFilename)
        return cacheFilename

    def CacheFullPath(self,url):
        DebugFunctionEntryVariable(url)
        executable = os.path.abspath(sys.argv[0])
        basePath = os.path.dirname(executable)
        filename = self.CacheFilename(url)
        urlDetails = urlparse(self.baseURL)
        cacheFullPath = os.path.join(basePath,'Cache',urlDetails.hostname,filename)

        DebugFunctionLeaveVariable(cacheFullPath)
        return cacheFullPath

    def CreateCacheFolder(self,cacheFullPath):
        DebugFunctionEntryVariable(cacheFullPath)
        path = os.path.dirname(cacheFullPath)

        DebugFunctionContentsMaxVariable('path',path)
        pathlib.Path(path).mkdir(parents=True,exist_ok=True)
        DebugFunctionLeave()

    def GetPageFromCache(self,url,cacheExpiry):
        DebugFunctionEntryVariable(url)
        if (cacheExpiry == 0):
            return None

        cacheFilename = self.CacheFullPath(url)

        contents = None
        try:
            DebugFunctionContentsMin('Getting Mod time')
            currentTime = int(time.time())
            DebugFunctionContentsMaxVariable('currentTime     ',currentTime)
            modificationTime = int(os.path.getmtime(cacheFilename))
            DebugFunctionContentsMaxVariable('modificationTime',modificationTime)
            expiryTime = modificationTime + cacheExpiry
            DebugFunctionContentsMaxVariable('expiryTime      ',expiryTime)
            if (expiryTime > currentTime):
                DebugFunctionContentsMin('page not expired')
                #fp = open(cacheFilename,'r',encoding='utf-8')
                fp = open(cacheFilename,'rb')
                contents = fp.read()
                fp.close()
                contents.strip()
        except OSError:
            DebugFunctionContentsMin('cache file not found')
            contents = None

        DebugFunctionLeave()
        return contents

    def StorePageInCache(self,url,pageContents):
        DebugFunctionEntryVariable(url)
        cacheFilename = self.CacheFullPath(url)
        DebugFunctionContentsMaxVariable('cacheFilename',cacheFilename)
        self.CreateCacheFolder(cacheFilename)
        #fp = open(cacheFilename,'w',encoding='utf-8')
        fp = open(cacheFilename,'wb')
        fp.write(pageContents)
        fp.close()

        DebugFunctionLeave()

    def GetPage(self,url,cacheExpiry=0):
        DebugFunctionEntryVariable(url)
        cacheExpired = False
        pageContents = self.GetPageFromCache(url,cacheExpiry)
        #DebugFunctionContentsMaxVariable'pageContents',pageContents)
        if (pageContents is None):
            cacheExpired = True

        if (cacheExpired):
            DebugFunctionContentsMin('cache expiry')
            response = requests.get(url)
            if (response is None):
                return None
            DebugFunctionContentsMinVariable('response',response)
            if (response.status_code == 200):
                pageContents = response.content.decode('utf-8')
            else:
                pageContents = ''

        soup = self.SoupText(pageContents)
        display = soup.prettify()
        DebugFunctionContentsMaxVariable('Page',display)

        if ((cacheExpiry > 0) and (cacheExpired)):
            self.StorePageInCache(url,pageContents.encode('utf-8'))

        DebugFunctionLeave()
        return pageContents

    def JoinFolder(self,folder):
        DebugFunctionEntryVariable(folder)
        if (not folder.endswith('/')):
            folder = folder + '/'

        url = urljoin(self.baseURL,folder)

        DebugFunctionLeaveVariable(url)
        return url
