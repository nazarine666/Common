import math
import wx

class ExtendedImage(wx.Image):
	def DrawLine(self,x,y,x2,y2,r,g,b):
		diffX = abs(x2-x)
		diffY = abs(y2-y)

		if diffX > diffY:
			diff = diffX
		else:
			diff = diffY

		dx = float(x2 - x) / float(diff)
		dy = float(y2 - y) / float(diff)

		x = float(x)
		y = float(y)
		for interval in range(diff):
			self.SetRGB(int(x),int(y),r,g,b)
			x = x + dx
			y = y + dy

	def DrawLineList(self,coordinates,r,g,b,closeLoop=False):
		lastX = None
		lastY = None
		for coordinate in coordinates:
			x = coordinate[0]
			y = coordinate[1]
			if (not lastX is None):
				self.DrawLine(lastX,lastY,x,y,r,g,b)

			lastX = x
			lastY = y

		if (closeLoop):
			coordinate = coordinates[0]
			firstX = coordinate[0]
			firstY = coordinate[1]
			self.DrawLine(x,y,firstX,firstY,r,g,b)


	def DrawRectangle(self,x,y,width,height,r,g,b):
		x2 = x + (width - 1)
		y2 = y + (height - 1)
		coordinates =	[
							[x,y],
							[x2,y],
							[x2,y2],
							[x,y2]
						]
		self.DrawLineList(coordinates,r,g,b,closeLoop=True)

	def DrawSquare(self,x,y,length,r,g,b):
		self.DrawRectangle(x,y,length,length,r,g,b)

	def DrawFilledRectangle(self,x,y,width,height,r,g,b):
		while ((width >0) and (height > 0)):
			self.DrawRectangle(x,y,width,height,r,g,b)
			width = width - 2
			height = height - 2
			x = x + 1
			y = y + 1


	def DrawFilledSquare(self,x,y,length,r,g,b):
		self.DrawFilledRectangle(x,y,length,length,r,g,b)

	def DrawFilledCircle(self,x,y,radius,r,g,b):
		while (radius > 0):
			self.DrawCircle(x,y,radius,r,g,b)
			radius = radius - 1

	def CalculateAngleInterval(self,radius):

		angle = float(45.0 / float(radius))
		return angle

	def DrawArc(self,cx,cy,radius,startAngle,endAngle,r,g,b):
		startAngle = startAngle
		endAngle = endAngle
		angleInterval = self.CalculateAngleInterval(radius)
		angle = startAngle
		while angle < endAngle:
			radian = math.radians(angle)
			x = cx + int(math.sin(radian) * float(radius))
			y = cy + int(math.cos(radian) * float(radius) * -1.0)
			angle = angle + angleInterval
			self.SetRGB(x,y,r,g,b)

	def DrawCircle(self,cx,cy,radius,r,g,b):
		self.DrawArc(cx,cy,radius,0.0,360.0,r,g,b)

