from Debug import *
import ConfigFile


class DisplayClass(object):
	def __init__(self):
		DEBUG_ENTRY()
		self.message = 'shaun'
		DEBUG_LEAVE()

	def Display(self):
		DEBUG_ENTRY()
		DEBUG_MIN(self.message)
		DEBUG_LEAVE()

class TestClass(object):
	def __init__(self):
		DEBUG_ENTRY()
		self.dc=DisplayClass()

		DEBUG_LEAVE()

	def TestClassFunctionInner(self,value):
		DEBUG_ENTRY()
		if (value == 0):
			DEBUG_MED('breakout')
			self.dc.Display()

			DEBUG_LEAVE()
			return

		DEBUG_MAX('value %d' % (value))
		self.TestClassFunctionInner(value - 1)
		DEBUG_LEAVE()

	def TestClassFunctionOuter(self,value):
		DEBUG_ENTRY()
		self.TestClassFunctionInner(value)
		DEBUG_LEAVE()

class TestOuterClass(TestClass):
	def __init__(self):
		DEBUG_ENTRY()
		super().__init__()
		DEBUG_LEAVE()

def TestFunctionInner(value):
	DEBUG_ENTRY()
	if (value == 0):
		DEBUG_MED('breakout')
		DEBUG_LEAVE()
		return

	DEBUG_MAX('value %d' % (value))
	TestFunctionInner(value - 1)
	DEBUG_LEAVE()

def TestFunctionOuter(value):
	DEBUG_ENTRY()
	TestFunctionInner(value)
	DEBUG_LEAVE()

def main():
	DEBUG_SET_LEVEL_MIN()
	DEBUG_DISALLOW_LINE_NUMBER_WITHOUT_PREFIX()
	DEBUG_ENTRY()

	DEBUG('',level=DEBUG_LEVEL_MIN)
	DEBUG('Normal Class Test',level=DEBUG_LEVEL_MIN)
	c = TestClass()
	c.TestClassFunctionOuter(2)

	DEBUG('',level=DEBUG_LEVEL_MIN)
	DEBUG('Inherited Class Test',level=DEBUG_LEVEL_MIN)
	c = TestOuterClass()
	c.TestClassFunctionOuter(2)

	DEBUG('',level=DEBUG_LEVEL_MIN)
	DEBUG('Function Test',level=DEBUG_LEVEL_MIN)
	TestFunctionOuter(2)
	DEBUG_LEAVE()

if __name__ == '__main__':
	configFile = ConfigFile.ConfigFile()
	DEBUG_CONFIG(configFile)
	DEBUG_ENTRY()
	main()
	DEBUG_LEAVE()

