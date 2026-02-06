import ConfigFile
TYPE_STRING = 0
TYPE_INTEGER = 1
TYPE_BOOLEAN = 2
TYPE_FILE = 3
TYPE_DIRECTORY = 4
TYPE_FLOAT = 5
class ConfigItem(object):
    def __init__(self,configFile,path,name,defaultValue=None,variableType = TYPE_STRING):
        self.configFile = configFile
        self.path = path
        self.name = name
        self.defaultValue = defaultValue
        self.variableType = variableType

    def GetVariableType(self):
        return self.variableType

    def ReadStringValue(self):
        return self.configFile.ReadStringValue(self.path,self.defaultValue)

    def WriteStringValue(self,value):
        return self.configFile.WriteStringValue(self.path,value)

    def ReadIntegerValue(self):
        return self.configFile.ReadIntegerValue(self.path,self.defaultValue)

    def ReadFloatValue(self):
        return self.configFile.ReadFloatValue(self.path,self.defaultValue)

    def WriteIntegerValue(self,value):
        return self.configFile.WriteIntegerValue(self.path,value)

    def ReadBooleanValue(self):
        value = self.ReadStringValue()
        if type(value) is bool:
            return value
        if (value.lower() == 'true'):
            return True
        if (value.lower() == 'yes'):
            return True
        if (value == '1'):
            return True
        return False

    def WriteBooleanValue(self,value):
        self.WriteIntegerValue(value)

    def Read(self):
        if (self.IsStringType()):
            return self.ReadStringValue()
        result = self.ReadIntegerValue()
        if (self.variableType == TYPE_BOOLEAN):
            return bool(result)
        return result

    def Write(self,value):
        if (self.IsStringType()):
            return self.WriteStringValue(value)
        if (self.variableType == TYPE_BOOLEAN):
            value = int(value)
        result = self.WriteIntegerValue(value)
        return result

    def GetName(self):
        return self.name

    def GetPath(self):
        return self.path

    def IsStringType(self):
        if (self.variableType in [TYPE_STRING,TYPE_FILE,TYPE_DIRECTORY]):
            return True

        return False

    def IsFloat(self):
        if (self.variableType == TYPE_FLOAT):
            return True

        return False

    def IsInteger(self):
        if (self.variableType == TYPE_INTEGER):
            return True

        return False

    def IsString(self):
        if (self.variableType == TYPE_STRING):
            return True

        return False

    def IsBoolean(self):
        if (self.variableType == TYPE_BOOLEAN):
            return True

        return False

    def IsFile(self):
        if (self.variableType == TYPE_FILE):
            return True

        return False

    def IsDirectory(self):
        if (self.variableType == TYPE_DIRECTORY):
            return True

        return False
