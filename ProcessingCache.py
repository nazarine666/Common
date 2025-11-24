import sys
import os
import pickle

import ConfigFile

KEY_PATH='/Cache'
class ProcessingCache(object):
    def __init__(self,filename='ProcessingCache.xml'):
        self.__cache = ConfigFile.ConfigFile(filename)

    def KeyFullPath(self,key):
        fullPath = '%s/%s/Data' % (KEY_PATH,self.__cache.SafeTag(key))
        return fullPath

    def ContextFullPath(self,key):
        fullPath = '%s/%s/Context' % (KEY_PATH,self.__cache.SafeTag(key))
        return fullPath
    def Context2FullPath(self,key):
        fullPath = '%s/%s/Context2' % (KEY_PATH,self.__cache.SafeTag(key))
        return fullPath

    def IsObjectCached(self,key):
        fullPath = self.KeyFullPath(key)
        contents = self.__cache.ReadStringValue(fullPath,default=None,readOnly=True)
        if (contents is None):
            return False
        
        return True

    def ObjectFromCache(self,key):
        fullPath = self.KeyFullPath(key)
        contents = self.__cache.ReadStringValue(fullPath,default=None,readOnly=True)
        if (contents is None):
            return None

        value = bytes().fromhex(contents)
        result = pickle.loads(value)

        return result

    def ObjectToCache(self,key,obj,context,context2=None):
        contents = pickle.dumps(obj)
        value = contents.hex()
        fullPath = self.ContextFullPath(key)
        self.__cache.WriteStringValue(fullPath,context)
        if (context2 is not None):
            fullPath = self.Context2FullPath(key)
            self.__cache.WriteStringValue(fullPath,context2)
        fullPath = self.KeyFullPath(key)
        self.__cache.WriteStringValue(fullPath,value)

    def DeleteEntry(self,key):
        key = self.__cache.SafeTag(key)
        self.__cache.DeleteKey(KEY_PATH,key)
