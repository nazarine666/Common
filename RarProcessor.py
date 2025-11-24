import subprocess

def RunProcess(process,parameters):
	processParameters = [process] + parameters
	print(processParameters)
	proc = subprocess.Popen(processParameters,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
	output = []
	while (True):
		try:
			line = proc.stdout.readline()
			line = line.decode()
		except Exception as e:
			line = 'text decode error [%s]' % (str(e))

		if (line == ''):
			break
		output.append(line.strip())

	return output

def GetListing(filename):
	output = RunProcess('unrar.exe',
			[
				'la',
				filename
			]
			)

	detail = False
	directories = []
	filenames = []
	print(str(output))
	for line in output:
		if (line.startswith('-')):
			detail = not detail
			continue

		if (detail):
			components = line.split(None,4)

			print(str(components))
			if (len(components) != 5):
				continue
			attributes			= components[0]
			uncompressedSize	= components[1]
			fileDate			= components[2]
			fileTime			= components[3]
			fullPath			= components[4]

			if (len(attributes) != 7):
				continue
			if ('D' in attributes):
				directories.append(fullPath)
			else:
				filenames.append(fullPath)

	return filenames

def Extract(rarFilename,sourceFilename,destinationFolder):
	output = RunProcess('unrar.exe',
				[
					'e',
					'-o+',
					rarFilename,
					sourceFilename,
					destinationFolder
				]
			)

	return output

