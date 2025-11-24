import os
import sys
import inspect

gblDebugModule = sys.modules[__name__]
gblDebugModule.gbllDebugEnabled     = None
gblDebugModule.gblDebugLevel       = 0
gblDebugModule.gblDebugFileMode    = 'w'
gblDebugModule.gblLastTraceContext    = []
gblDebugModule.gblClassDebugEnabled = {}
gblDebugModule.gblOffCompletely = False

DEBUG_LEVEL_ZERO                        = 0
DEBUG_LEVEL_MIN                         = 1
DEBUG_LEVEL_FUNCTION_BOUNDARY           = 1
DEBUG_LEVEL_FUNCTION_CONTENTS_MIN       = 2
DEBUG_LEVEL_FUNCTION_CONTENTS_MEDIUM    = 3
DEBUG_LEVEL_FUNCTION_CONTENTS_MAX       = 4
DEBUG_LEVEL_MAX                         = 4


def DebugOn():
    gblDebugModule.gblDebugEnabled = True

def DebugOff():
    gblDebugModule.gblDebugEnabled = False

def DebugOffCompletely():
    gblDebugModule.gblOffCompletely = True

def DebugOnClass(className):
    gblDebugModule.gblClassDebugEnabled[className] = True

def DebugOffClass(className):
    gblDebugModule.gblClassDebugEnabled[className] = False

def SetDebugLevel(value):
    gblDebugModule.gblDebugLevel = value

def SetDebugLevelZero():
    SetDebugLevel(DEBUG_LEVEL_ZERO)

def SetDebugLevelMin():
    SetDebugLevel(DEBUG_LEVEL_MIN)

def SetDebugLevelFunction():
    SetDebugLevel(DEBUG_LEVEL_FUNCTION_BOUNDARY)

def SetDebugLevelContentsMin():
    SetDebugLevel(DEBUG_LEVEL_FUNCTION_CONTENTS_MIN)

def SetDebugLevelContentsMedium():
    SetDebugLevel(DEBUG_LEVEL_FUNCTION_CONTENTS_MEDIUM)

def SetDebugLevelContentsMax():
    SetDebugLevel(DEBUG_LEVEL_FUNCTION_CONTENTS_MAX)

def SetDebugLevelMax():
    SetDebugLevel(DEBUG_LEVEL_MAX)

def IsDebugLevelAllowed(level):
    if (gblDebugModule.gblOffCompletely):
        return
    if (level > gblDebugLevel):
        return False

    return True

def IsClassDebugAllowed(className,notSetResult):
    if (gblDebugModule.gblOffCompletely):
        return False
    if (className in gblDebugModule.gblClassDebugEnabled):
        return gblDebugModule.gblClassDebugEnabled[className]

    return notSetResult

def IsDebugAllowed(level,className):
    if (gblDebugModule.gblOffCompletely):
        return False
    if (level > gblDebugLevel):
        return False


    if (gblDebugModule.gblDebugEnabled):
        # Globally allowed - so assume class is too,

        if (IsClassDebugAllowed(className,True)):
            return True
        # but if class is not allowed then we drop to here and so debug is not allowed
        return False

    # Global Debug is not allowed
    # so only allow overriding if explicit stating is True
    # so if not set then False
    if (IsClassDebugAllowed(className,False)):
        return True

    return False

def GetClassNameFromFrame(frame):
    try:
        class_name = frame.f_locals['self'].__class__.__name__
    except KeyError:
        class_name = None

    if (class_name is None):
        class_name = ''
    return class_name

def GetFilenameFromFrame(frame):
    return frame.f_code.co_filename

def GetLinenumberFromFrame(frame):
    return frame.f_code.co_filename
    
def GetFunctionFromFrame(frame):
    return frame.f_code.co_filename

def WriteTraceContext(fp,currentContext,newContext):
    currentContextLen = len(currentContext)
    for contextIndex in range(len(newContext)):
        display = True
        if (contextIndex < currentContextLen):
            if (currentContext[contextIndex ] == newContext[contextIndex]):
                display = False

        if (display):
            indent = '\t' * contextIndex
            fp.write('%s%s\n' % (indent,newContext[contextIndex]))

def CopyTraceContext(traceContext):
    gblDebugModule.gblLastTraceContext    = []
    for context in traceContext:
        gblDebugModule.gblLastTraceContext.append(context)

def Debug(level,value):

    if (not IsDebugLevelAllowed(level)):
        return

    frame = inspect.currentframe()
    #stack = inspect.stack()
    frame = inspect.currentframe()
    info = inspect.getframeinfo(frame)
    debugModuleFilename = info[0]
    outerframes = inspect.getouterframes(frame)
    executable = os.path.abspath(sys.argv[0])
    path = os.path.dirname(executable)
    filename = 'debug.txt'
    mode = gblDebugModule.gblDebugFileMode
    fullPath = os.path.join(path,filename)

    fp = open(fullPath,mode,encoding='utf-8')
    #fp.write('debugModuleFilename [%s]\n' %(debugModuleFilename))
    traceContext = []
    thisClassName = None
    for outerframe in outerframes:
        frame = outerframe[0]
        info = inspect.getframeinfo(frame)
        className = str(GetClassNameFromFrame(frame))
        lineNumber = frame.f_lineno
        functionName = info[2]
        moduleFilename = info[0].replace('\\\\','\\')

        #fp.write('moduleFilename [%s]\n' %(moduleFilename))
        if (moduleFilename == debugModuleFilename):
            #fp.write('skipping\n')
            continue
        if className == '':
            traceName = '%s()' % (functionName)
        else:
            traceName = '%s::%s()' % (className,functionName)

        if (thisClassName is None):
            thisClassName = className
        traceContext.insert(0,traceName)
        #fp.write('%s\n' % (str(info)))
    #fp.write('%s\n' % (str(traceContext)))
    #fp.write('%s\n' % (str(value)))
    #print('this = [%s]\n' % (thisClassName))
    #print('traceContext = [%s]\n' %(str(traceContext)))
    if (not IsDebugAllowed(level,thisClassName)):
        return
    WriteTraceContext(fp,gblDebugModule.gblLastTraceContext,traceContext)
    fp.write('%s%s\n' % ('\t' * len(traceContext),str(value)))
    fp.close()
    CopyTraceContext(traceContext)

    gblDebugModule.gblDebugFileMode = 'a'

def DebugVariable(level,name,value):
    Debug(level,'%s=[%s]' % (name,str(value)))

def DebugFunctionEntry():
    Debug(DEBUG_LEVEL_FUNCTION_BOUNDARY,'Enter')

def DebugFunctionEntryVariable(value):
    DebugVariable(DEBUG_LEVEL_FUNCTION_BOUNDARY,'Enter',value)

def DebugFunctionLeave():
    Debug(DEBUG_LEVEL_FUNCTION_BOUNDARY,'Leave')

def DebugFunctionLeaveVariable(value):
    DebugVariable(DEBUG_LEVEL_FUNCTION_BOUNDARY,'Leave',value)

def DebugFunctionContentsMin(value):
    Debug(DEBUG_LEVEL_FUNCTION_CONTENTS_MIN,value)

def DebugFunctionContentsMinVariable(variable,value):
    DebugVariable(DEBUG_LEVEL_FUNCTION_CONTENTS_MIN,variable,value)

def DebugFunctionContentsMedium(value):
    Debug(DEBUG_LEVEL_FUNCTION_CONTENTS_MEDIUM,value)

def DebugFunctionContentsMediumVariable(variable,value):
    DebugVariable(DEBUG_LEVEL_FUNCTION_CONTENTS_MEDIUM,variable,value)

def DebugFunctionContentsMax(value):
    Debug(DEBUG_LEVEL_FUNCTION_CONTENTS_MAX,value)

def DebugFunctionContentsMaxVariable(variable,value):
    DebugVariable(DEBUG_LEVEL_FUNCTION_CONTENTS_MAX,variable,value)
