import os
import sys
import xml.etree.ElementTree as ET

from Debugger import *

class ConfigFile(object):
    def __init__(self,filename = None,path = None,newExtension='xml',autoCommit = True,rootNodeName='root'):
        DebugFunctionEntry()
        self.autoCommit = autoCommit;
        self.rootNodeName = rootNodeName
        executable = os.path.abspath(sys.argv[0])
        if (path is None):
            path = os.path.dirname(executable)
        if (filename is None):
            filename = os.path.basename(executable)

        filename,extension = os.path.splitext(filename)
        self.configFilename = os.path.join(path,'%s.%s' % (filename,newExtension))

        self.Load()
        DebugFunctionLeave()

    def Save(self):
        DebugFunctionEntry()
        try:
            ET.indent(self.configTree)
        except:
            pass
        self.configTree.write(self.configFilename,short_empty_elements=False)
        #fp = open(self.configFilename,'w')
        #fp.write(ET.tostring(self.configTree,pretty_print=True))
        #fp.close()
        DebugFunctionLeave()

    def Load(self):
        DebugFunctionEntry()
        treeCreated = False
        try:
            self.configTree = ET.parse(self.configFilename)
        except IOError:
            self.configTree = ET.ElementTree(ET.Element(self.rootNodeName))
            treeCreated = True

        if (treeCreated and self.autoCommit):
            self.Save()
        DebugFunctionLeave()

    def FindElement(self,path,readOnly = False):
        DebugFunctionEntryVariable(path)
        components = path.split('/')
        components.pop(0)
        rootNode = self.configTree.getroot()
        parentNode = rootNode
        nodeFound = None
        while (len(components)>0):
            component = components[0]
            childNode = parentNode.find(component)
            if (childNode is None):
                if (readOnly):
                    nodeFound = None
                    break
                childNode = ET.SubElement(parentNode,component)
                parentNode = childNode
            else:
                parentNode  = childNode

            nodeFound = parentNode
            components.pop(0)

        DebugFunctionLeave()
        return nodeFound

    def WriteStringValue(self,path,value):
        DebugFunctionEntryVariable('[%s] = [%s]' %(path,value))
        node = self.FindElement(path)
        node.text=str(value)

        if (self.autoCommit):
            self.Save()
        DebugFunctionLeave()

    def ReadStringValue(self,path,default=None,readOnly=False):
        DebugFunctionEntryVariable(path)
        #value = self.configTree.find(path)
        value = self.FindElement(path,readOnly=readOnly)
        #value = node.text

        defaultUsed = False
        if (not value is None):
            value = value.text

        if (value is None):
            value = default
            defaultUsed = True
                
        if (defaultUsed):
            if (not readOnly):
                self.WriteStringValue(path,value)

        DebugFunctionLeaveVariable(value)
        return value

    def ReadIntegerValue(self,path,default=None,readOnly=False):
        value = self.ReadStringValue(path,default,readOnly)
        if (value is None):
            return default

        try:
            value = int(value)
        except ValueError:
            value = None

        return value

    def ReadFloatValue(self,path,default=None,readOnly=False):
        value = self.ReadStringValue(path,default,readOnly)
        if (value is None):
            return default

        try:
            value = float(value)
        except ValueError:
            value = None

        return value

    def ReadBooleanValue(self,path,default=None,readOnly=False):
        value = self.ReadStringValue(path,default,readOnly)
        if (value is None):
            return default

        value = str(value)
        if (value.lower() == 'true'):
            return True

        if (value.lower() == 'false'):
            return False

        try:
            value = bool(value)
        except ValueError:
            value = None

        return value
    def WriteIntegerValue(self,path,value):
        self.WriteStringValue(path,str(value))

    def WriteArray(self,path,key,values):
        DebugFunctionEntryVariable('[%s][%s] = [%s]' %(path,key,str(values)))
        rootNode = self.FindElement(path)
        for childNode in list(rootNode):
            rootNode.remove(childNode)
        for value in values:
            childNode = ET.SubElement(rootNode,key)
            if (type(value) is dict):
                for dictKey in value.keys():
                    subChildNode = ET.SubElement(childNode,dictKey)
                    subChildNode.text = str(value[dictKey])
            else:
                childNode.text = str(value)

        if (self.autoCommit):
            self.Save()
        DebugFunctionLeave()

    def UpdateArray(self,path,key,values):
        currentList = self.ReadArray(path)
        for item in values:
            if (not item in currentList):
                currentList.append(item)

        self.WriteArray(path,key,currentList)

    def ReadArray(self,path):
        DebugFunctionEntryVariable(path)
        results = []
        rootNode = self.FindElement(path)
        if (rootNode is None):
            return results

        for childNode in list(rootNode):
            if (len(childNode) == 0):
                results.append(childNode.text)
            else:
                values = {}
                for subChildNode in list(childNode):
                    tag = subChildNode.tag
                    value = subChildNode.text
                    values[tag]=value
                results.append(values)

        DebugFunctionLeave()
        return results

    def ReadArrayWithTags(self,path):
        DebugFunctionEntryVariable(path)
        results = {}
        rootNode = self.FindElement(path)
        if (rootNode is None):
            return results

        for childNode in list(rootNode):
            if (len(childNode) == 0):
                tag = childNode.tag
                text = childNode.text
                results[tag] = text

        DebugFunctionLeave()
        return results
    def GetRootKeys(self):
        rootNode = self.configTree.getroot()
        results = []
        for childNode in list(rootNode):
            results.append(childNode.tag)

        return results

    def GetParentNode(self,path):
        parentPath,trail = os.path.split(path)
        node = self.FindElement(parentPath,readOnly=True)
        return node

    def DeletePath(self,path):
        nodeToDelete = self.FindElement(path,readOnly=True)
        parentNode = self.GetParentNode(path)
        parentNode.remove(nodeToDelete)
        if (self.autoCommit):
            self.Save()

    def DeleteKey(self,path,key):
        rootNode = self.FindElement(path,readOnly=True)
        if (rootNode is None):
            return
        for childNode in rootNode:
            if (childNode.tag == key):
                rootNode.remove(childNode)
                break
        if (self.autoCommit):
            self.Save()

    '''
    def GetArrayNode(self,path,requiredIndex):
        DebugFunctionEntryVariable(path)
        nodeFound = None

        rootNode = self.FindElement(path)
        if (rootNode is None):
            return nodeFound

        nodeIndex = 0
        for childNode in list(rootNode):
            if (len(childNode) == 0):
                if (requiredIndex == nodeIndex):
                    nodeFound = childNode
                    break
                nodeIndex = nodeIndex + 1
            else:
                for subChildNode in list (childNode):
                    if (requiredIndex == nodeIndex):
                        nodeFound = subChildNode
                        break
                    nodeIndex = nodeIndex + 1
            if (nodeIndex > requiredIndex):
                break

        DebugFunctionLeave()
        return nodeFound
    '''

    def IsValidXMLCharacter(self,ch):
        if (ch >= 'A' and (ch <= 'Z')):
            return True
        if (ch >= 'a' and (ch <= 'z')):
            return True
        if (ch >= '0' and (ch <= '9')):
            return True
        if (ch in '_'):
            return True

        return False

    def SafeTag(self,name):
        tag = ''
        for ch in name:
            if (self.IsValidXMLCharacter(ch)):
                tag = '%s%c' % (tag,ch)
            else:
                tag = '%s%X' % (tag,ord(ch))

        if ((tag[0] >= '0') and (tag[0] <= '9')):
            tag = '_' + tag
        return tag

