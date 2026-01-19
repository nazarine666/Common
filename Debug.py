import inspect
import os
import sys
# This is the preferred debugger module
# function level
#	MIN = always debug this
#	MAX = only debug if debug level at max

DEBUG_LEVEL_MIN		= 0
DEBUG_LEVEL_MED		= 5
DEBUG_LEVEL_MAX		= 9

gblDebugModule = sys.modules[__name__]
gblDebugModule.gblDEBUG_INDENT_FACTOR				= 2
gblDebugModule.gblDEBUG_SHOW_FILENAME				= False
gblDebugModule.gblDEBUG_SHOW_LINENUMBER				= False
gblDebugModule.gblDEBUG_FORCE_PREFIX				= False
gblDebugModule.gblDEBUG_LEVEL						= DEBUG_LEVEL_MAX
gblDebugModule.gblALLOW_LINE_NUMBER_WITHOUT_PREFIX	= True
gblDebugModule.gblDEBUG_ON							= True
gblDebugModule.gblMODULES_ALLOWED					= []
gblDebugModule.gblCLASSES_ALLOWED					= []
gblDebugModule.gblFUNCTIONS_ALLOWED					= []
gblDebugModule.gblMETHODS_ALLOWED					= []
gblDebugModule.gblMODULES_DISALLOWED				= []
gblDebugModule.gblCLASSES_DISALLOWED				= []
gblDebugModule.gblFUNCTIONS_DISALLOWED				= []
gblDebugModule.gblMETHODS_DISALLOWED				= []
gblDebugModule.gblMIRROR_TO_CONSOLE					= False
gblDebugModule.gblCONFIG							= None
gblDebugModule.gblMODE								= 'w'
gblDebugModule.gblFILENAME							= None

def ExeFolderNewFilename(newFilename):
    executable = os.path.abspath(sys.argv[0])
    dirname,filename = os.path.split(executable)
    fullPath = os.path.join(dirname,newFilename)

    return fullPath

def DEBUG_FILENAME(filename):
	gblDebugModule.gblFILENAME = filename
	gblDebugModule.gblMODE = 'w'

def DEBUG_LOAD_CONFIG():
	if (gblDebugModule.gblCONFIG is None):
		return
	gblDebugModule.gblMODULES_DISALLOWED = gblDebugModule.gblCONFIG.ReadArray('/Debug/ModulesDisAllowed')
	gblDebugModule.gblCLASSES_DISALLOWED = gblDebugModule.gblCONFIG.ReadArray('/Debug/ClassesDisAllowed')
	gblDebugModule.gblFUNCTIONS_DISALLOWED = gblDebugModule.gblCONFIG.ReadArray('/Debug/FunctionsDisAllowed')
	gblDebugModule.gblMETHODS_DISALLOWED = gblDebugModule.gblCONFIG.ReadArray('/Debug/MethodsDisAllowed')
	gblDebugModule.gblMODULES_ALLOWED = gblDebugModule.gblCONFIG.ReadArray('/Debug/ModulesAllowed')
	gblDebugModule.gblCLASSES_ALLOWED = gblDebugModule.gblCONFIG.ReadArray('/Debug/ClassesAllowed')
	gblDebugModule.gblFUNCTIONS_ALLOWED = gblDebugModule.gblCONFIG.ReadArray('/Debug/FunctionsAllowed')
	gblDebugModule.gblMETHODS_ALLOWED = gblDebugModule.gblCONFIG.ReadArray('/Debug/MethodsAllowed')
	gblDebugModule.gblMIRROR_TO_CONSOLE = gblDebugModule.gblCONFIG.ReadBooleanValue('/Debug/MirrorToConsole',False)
	gblDebugModule.gblDEBUG_SHOW_FILENAME = gblDebugModule.gblCONFIG.ReadBooleanValue('/Debug/DebugShowFilename',False)
	gblDebugModule.gblDEBUG_SHOW_LINENUMBER = gblDebugModule.gblCONFIG.ReadBooleanValue('/Debug/DebugShowLineNumber',False)
	gblDebugModule.gblDEBUG_FORCE_PREFIX = gblDebugModule.gblCONFIG.ReadBooleanValue('/Debug/DebugForcePrefix',False)
	gblDebugModule.gblDEBUG_LEVEL = gblDebugModule.gblCONFIG.ReadIntegerValue('/Debug/DebugLevel',DEBUG_LEVEL_MAX)
	gblDebugModule.gblDEBUG_ON = gblDebugModule.gblCONFIG.ReadBooleanValue('/Debug/DebugOn',False)

def DEBUG_CONFIG(config):
	gblDebugModule.gblCONFIG = config
	DEBUG_LOAD_CONFIG()

def DEBUG_ALL_MODULES():
	gblDebugModule.gblMODULES_ALLOWED					=[]
	gblDebugModule.gblMODULES_DISALLOWED				=[]

def DEBUG_ALLOWED_MODULE(moduleName):
	gblDebugModule.gblMODULES_ALLOWED.append(moduleName)

def DEBUG_DISALLOWED_MODULE(moduleName):
	gblDebugModule.gblMODULES_DISALLOWED.append(moduleName)

def DEBUG_ALL_METHODS():
	gblDebugModule.gblMETHODS_ALLOWED					=[]
	gblDebugModule.gblMETHODS_DISALLOWED				=[]

def DEBUG_ALLOWED_METHOD(className,methodName):
	gblDebugModule.gblMETHODS_ALLOWED.append('%s::%s' % (className,methodName))

def DEBUG_DISALLOWED_METHOD(className,methodName):
	gblDebugModule.gblMETHODS_DISALLOWED.append('%s::%s' % (className,methodName))

def DEBUG_ALL_CLASSES():
	gblDebugModule.gblCLASSES_ALLOWED						=[]
	gblDebugModule.gblCLASSES_DISALLOWED					=[]

def DEBUG_ALLOWED_CLASS(className):
	gblDebugModule.gblCLASSES_ALLOWED.append(className)

def DEBUG_DISALLOWED_CLASS(className):
	gblDebugModule.gblCLASSES_DISALLOWED.append(className)

def DEBUG_ALL_FUNCTIONS():
	gblDebugModule.gblFUNCTIONS_ALLOWED						=[]
	gblDebugModule.gblFUNCTIONS_DISALLOWED					=[]

def DEBUG_ALLOWED_FUNCTION(functionName):
	gblDebugModule.gblFUNCTIONS_ALLOWED.append(functionName)

def DEBUG_DISALLOWED_FUNCTION(functionName):
	gblDebugModule.gblFUNCTIONS_DISALLOWED.append(functionName)

def DEBUG_ON():
	gblDebugModule.gblDEBUG_ON = True

def DEBUG_OFF():
	gblDebugModule.gblDEBUG_ON = True

def DEBUG_ALLOW_LINE_NUMBER_WITHOUT_PREFIX():
	gblDebugModule.gblALLOW_LINE_NUMBER_WITHOUT_PREFIX = True

def DEBUG_DISALLOW_LINE_NUMBER_WITHOUT_PREFIX():
	gblDebugModule.gblALLOW_LINE_NUMBER_WITHOUT_PREFIX = False

def DEBUG_SHOW_LINENUMBER():
	gblDebugModule.gblDEBUG_SHOW_LINENUMBER = True

def DEBUG_HIDE_LINENUMBER():
	gblDebugModule.gblDEBUG_SHOW_LINENUMBER = False

def DEBUG_SHOW_FILENAME():
	gblDebugModule.gblDEBUG_SHOW_FILENAME = True

def DEBUG_HIDE_FILENAME():
	gblDebugModule.gblDEBUG_SHOW_FILENAME = False

def DEBUG_INDENT_FACTOR(value):
	gblDebugModule.gblDEBUG_INDENT_FACTOR = value

def DEBUG_SET_LEVEL(level):
	gblDebugModule.gblDEBUG_LEVEL = level

def DEBUG_SET_LEVEL_MIN():
	DEBUG_SET_LEVEL(DEBUG_LEVEL_MIN)
def DEBUG_SET_LEVEL_MED():
	DEBUG_SET_LEVEL(DEBUG_LEVEL_MED)
def DEBUG_SET_LEVEL_MAX():
	DEBUG_SET_LEVEL(DEBUG_LEVEL_MAX)

def AllowLineNumberWithoutPrefix():
	if (gblDebugModule.gblALLOW_LINE_NUMBER_WITHOUT_PREFIX):
		return True
	else:
		return False

def IsDebugAllowed():
	return gblDebugModule.gblDEBUG_ON

def IsDebugLevelAllowed(level):
	if (level <= gblDebugModule.gblDEBUG_LEVEL):
		return True
	return False

def IsDebugClassAllowed(className):
	if (className is None):
		return True

	if (className in gblDebugModule.gblCLASSES_DISALLOWED):
		return False

	if (len(gblDebugModule.gblCLASSES_ALLOWED) == 0):
		return True
	if (className in gblDebugModule.gblCLASSES_ALLOWED):
		return True
	return False

def IsDebugFunctionAllowed(functionName):
	if (functionName in gblDebugModule.gblFUNCTIONS_DISALLOWED):
		return False

	if (len(gblDebugModule.gblFUNCTIONS_ALLOWED) == 0):
		return True
	if (functionName in gblDebugModule.gblFUNCTIONS_ALLOWED):
		return True
	return False

def IsDebugMethodAllowed(className,method):
	if className is None:
		return IsDebugFunctionAllowed(method)

	search = '%s::%s' % (className,method)

	if (search in gblDebugModule.gblMETHODS_DISALLOWED):
		return False

	if (len(gblDebugModule.gblMETHODS_ALLOWED) == 0):
		return True

	if (search in gblDebugModule.gblMETHODS_ALLOWED):
		return True
	return False

def IsDebugModuleAllowed(moduleName):
	if (moduleName in gblDebugModule.gblMODULES_DISALLOWED):
		return False

	if (len(gblDebugModule.gblMODULES_ALLOWED) == 0):
		return True
	if (moduleName in gblDebugModule.gblMODULES_ALLOWED):
		return True
	return False

def IsDebugFunction(filename,functionName):
	#print('IsDebugFunction [%s] [%s]' % (filename,functionName))
	if ((filename == 'Debug.py') and (functionName.startswith('DEBUG'))):
		return True

	return False

def GetLastStackFrame(stack):
	stackCount = len(stack)
	stackIndex = stackCount - 1
	while (stackIndex >= 0):
		stackFrame = stack[stackIndex]
		filename		= stackFrame[1]
		linenumber		= stackFrame[2]
		functionName	= stackFrame[3]
		if IsDebugFunction(filename,functionName):
			stackIndex = stackIndex - 1

		return stackFrame,stackIndex

	return None,0
		
def DEBUG(message,printPrefix = False,level=DEBUG_LEVEL_MAX):
	if (not IsDebugAllowed()):
		return

	if (not IsDebugLevelAllowed(level)):
		return

	outerFrames = inspect.getouterframes(inspect.currentframe())
	frameCount = len(outerFrames)
	for frameIndex in range(frameCount):
		frameInfo = outerFrames[frameIndex]
		fullPath		= frameInfo[1]
		lineNumber		= frameInfo[2]
		functionName	= frameInfo[3]
		Path,filename = os.path.split(fullPath)
		basename,extension = os.path.splitext(filename)

		if (not IsDebugModuleAllowed(basename)):
			return

		if (IsDebugFunction(filename,functionName)):
			continue
		if (gblDebugModule.gblDEBUG_SHOW_FILENAME):
			debugFilename = '%s:' % (filename)
		else:
			debugFilename = ''
		if (gblDebugModule.gblDEBUG_SHOW_LINENUMBER):
			debugLineNumber = '(%d)' % (lineNumber)
		else:
			debugLineNumber = ''
		frame = sys._getframe(frameIndex+0)
		try:
			className = frame.f_locals['self'].__class__.__name__
		except KeyError:
			className = None

		if (className is None):
			functionPrint = functionName
		else:
			functionPrint = '%s::%s' % (className,functionName)

		if (not IsDebugClassAllowed(className)):
			return

		if (not IsDebugMethodAllowed(className,functionName)):
			return

		if (printPrefix):
			indentCount = (frameCount - frameIndex) - 1
		else:
			indentCount = (1 + (frameCount - frameIndex)) - 1

		indent = ' ' * indentCount * gblDebugModule.gblDEBUG_INDENT_FACTOR
		forcePrefix = gblDebugModule.gblDEBUG_FORCE_PREFIX
		if (printPrefix or forcePrefix):
			output = '%s%s%s%s:%s' % (indent,debugFilename,debugLineNumber,functionPrint,message)
			outputNoMessage = '%s%s%s%s:%s' % (indent,debugFilename,debugLineNumber,functionPrint,'Unicode err')
		else:
			if AllowLineNumberWithoutPrefix():
				output = '%s%s%s' % (indent,debugLineNumber,message)
				outputNoMessage = '%s%s%s' % (indent,debugLineNumber,'Unicode err')
			else:
				output = '%s%s' % (indent,message)
				outputNoMessage = '%s%s' % (indent,'Unicode err')
		if (gblDebugModule.gblFILENAME is None):
			DEBUG_FILENAME(ExeFolderNewFilename('debug.txt'))
		fp = open(gblDebugModule.gblFILENAME,gblDebugModule.gblMODE)
		try:
			fp.write(output)
		except UnicodeEncodeError as e:
			fp.write(outputNoMessage)
		fp.write('\n')
		fp.close()
		gblDebugModule.gblMODE = 'a'
		if (gblDebugModule.gblMIRROR_TO_CONSOLE):
			try:
				print(output)
			except UnicodeEncodeError as e:
				print(outputNoMessage)
		return

def DEBUG_MIN(message,printPrefix = False):
	DEBUG(message,printPrefix,level=DEBUG_LEVEL_MIN)

def DEBUG_MED(message,printPrefix = False):
	DEBUG(message,printPrefix,level=DEBUG_LEVEL_MED)

def DEBUG_MAX(message,printPrefix = False):
	DEBUG(message,printPrefix,level=DEBUG_LEVEL_MAX)

def DEBUG_VARIABLE(key,value,level = DEBUG_LEVEL_MAX):
	DEBUG('%s=[%s]' % (key,value),printPrefix = False,level=level)

def DEBUG_VARIABLE_MIN(key,value):
	level = DEBUG_LEVEL_MIN
	DEBUG('%s=[%s]' % (key,value),printPrefix = False,level=level)

def DEBUG_VARIABLE_MED(key,value):
	level = DEBUG_LEVEL_MED
	DEBUG('%s=[%s]' % (key,value),printPrefix = False,level=level)

def DEBUG_VARIABLE_MAX(key,value):
	level = DEBUG_LEVEL_MAX
	DEBUG('%s=[%s]' % (key,value),printPrefix = False,level=level)

def DEBUG_ENTRY(level=DEBUG_LEVEL_MIN):
	DEBUG(message='Entry',printPrefix = True,level=level)

def DEBUG_ENTRY_MESSAGE(message,level=DEBUG_LEVEL_MIN):
	DEBUG(message='Entry:%s' % (str(message)),printPrefix = True,level=level)

def DEBUG_LEAVE(level=DEBUG_LEVEL_MIN):
	DEBUG(message='Leave',printPrefix = True,level=level)

def DEBUG_LEAVE_MESSAGE(message,level=DEBUG_LEVEL_MIN):
	DEBUG(message='Leave:%s' % (str(message)),printPrefix = True,level=level)

def DEBUG_ENTRY_MED(level=DEBUG_LEVEL_MED):
	DEBUG(message='Entry',printPrefix = True,level=level)

def DEBUG_ENTRY_MESSAGE_MED(message,level=DEBUG_LEVEL_MED):
	DEBUG(message='Entry:%s' % (str(message)),printPrefix = True,level=level)

def DEBUG_LEAVE_MED(level=DEBUG_LEVEL_MED):
	DEBUG(message='Leave',printPrefix = True,level=level)

def DEBUG_LEAVE_MESSAGE_MED(message,level=DEBUG_LEVEL_MED):
	DEBUG(message='Leave:%s' % (str(message)),printPrefix = True,level=level)

def DEBUG_ENTRY_MAX(level=DEBUG_LEVEL_MAX):
	DEBUG(message='Entry',printPrefix = True,level=level)

def DEBUG_ENTRY_MESSAGE_MAX(message,level=DEBUG_LEVEL_MAX):
	DEBUG(message='Entry:%s' % (str(message)),printPrefix = True,level=level)

def DEBUG_LEAVE_MAX(level=DEBUG_LEVEL_MAX):
	DEBUG(message='Leave',printPrefix = True,level=level)

def DEBUG_LEAVE_MESSAGE_MAX(message,level=DEBUG_LEVEL_MAX):
	DEBUG(message='Leave:%s' % (str(message)),printPrefix = True,level=level)
