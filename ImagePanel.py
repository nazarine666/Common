import wx
import requests
from io import StringIO
from io import BytesIO

class ImagePanel(wx.Panel):
    def __init__(self,parent,filename = None):
        super(ImagePanel,self).__init__(parent)
        wx.InitAllImageHandlers()
        self.image = wx.Image(1,1)

        bitmap = wx.Bitmap(self.image)
        self.imageCtrl = wx.StaticBitmap(self,wx.ID_ANY,bitmap)
        self.imageCtrl.SetBackgroundColour(wx.Colour(0,0,255))
        sizer = wx.BoxSizer(wx.VERTICAL)
        sizer.Add(self.imageCtrl,1,wx.EXPAND|wx.ALL)
        self.Bind(wx.EVT_SIZE,self.OnPanelResize)
        if (not filename is None):
            self.LoadFromFile(filename)
        self.SetSizer(sizer)

    def OnPanelResize(self,ev):
        imageSize = self.image.GetSize()
        panelSize = self.GetSize()
        imageWidth = imageSize[0]
        imageHeight = imageSize[1]
        panelWidth = panelSize[0]
        panelHeight = panelSize[1]

        if (panelWidth == 0):
            return
        if (panelHeight == 0):
            return
        widthRatio = panelWidth/imageWidth
        heightRatio = panelHeight/imageHeight

        if (widthRatio > heightRatio):
            ratio = heightRatio
        else:
            ratio = widthRatio

        newWidth = int(imageWidth * ratio)
        newHeight = int(imageHeight * ratio)
        if ((newWidth == 0) or (newHeight == 0)):
                return
        scaledImage = self.image.Scale(newWidth,newHeight)
        bitmap = wx.Bitmap(scaledImage)
        self.imageCtrl.SetBitmap(bitmap)
        self.Refresh()

    def SetImage(self,newImage):
        self.image = newImage
        bitmap = wx.Bitmap(newImage)
        self.imageCtrl.SetBitmap(bitmap)
        # If i don't set the min width i cannot
        # shrink the image lower than the image size for some reason
        # sizers are confusing me (as they always do)
        self.SetMinSize(wx.Size(1,1))
        self.OnPanelResize(None)

    def LoadFromFile(self,filename):
        newImage = wx.Image(filename,wx.BITMAP_TYPE_ANY)
        self.SetImage(newImage)

    def LoadFromURL(self,url):
        data = None
        request = requests.get(url,allow_redirects=True)

        imageData = request.content
        inputStream = BytesIO(imageData)
        downloadedImage = wx.Image(inputStream)


        self.SetImage(downloadedImage)
