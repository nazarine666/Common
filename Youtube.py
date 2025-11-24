import pprint

def SafeDictGet(dictionary,key,default=None):
    try:
        value = dictionary[key]
    except Exception as e:
        value = default

    return value

def DurationStrToSeconds(durationStr):
    if (durationStr is None):
        return 0
    components = durationStr.split(':')
    if (len(components) != 2):
        return 0
    try:
        seconds = int(durationStr[1])
        minutes = int(durationStr[0])

        duration = (minutes * 60 ) + seconds
    except Exception as e:
        duration = 0

    return 0

class YoutubeArtist(object):
    def __init__(self):
        self.__id = None
        self.__name = None

    def __str__(self):
        text = str(self.GetName())
        return text

    def ParseFromYTMusicAPI(self,artist):
        self.__id = SafeDictGet(artist,'id')
        self.__name = SafeDictGet(artist,'name')

    def GetName(self):
        return (self.__name)

    def GetID(self):
        return (self.__id)

class YoutubeTrack(object):
    def __init__(self):
        self.__videoID = None
        self.__setVideoID = None
        self.__artists = []
        self.__title = None
        self.__duration = 0
        self.__thumbnails = []
    def __str__(self):
        lines = []
        lines.append('VID=[%s]' % (str(self.GetVideoID())))
        lines.append('SVID=[%s]' % (str(self.GetSetVideoID())))
        lines.append('title=[%s]' % (str(self.GetTitle())))
        lines.append('artists=[%s]' % (str(self.GetArtist())))
        lines.append('duration=[%s]' % (str(self.GetDuration())))

        text = ' '.join(lines)
        return text
    def GetVideoID(self):
        return self.__videoID

    def GetSetVideoID(self):
        return self.__setVideoID

    def GetTitle(self):
        return self.__title

    def GetDuration(self):
        return self.__duration

    def GetArtist(self,index=0):
        if (index > len(self.__artists)):
            return None
        return self.__artists[index]

    def GetArtistCount(self):
        return len(self.__artists)

    def GetThumbnail(self,index=0):
        if (index > len(self.__thumbnails)):
            return None
        return self.__thumbnails[index]

    def GetThumbnailCount(self):
        return len(self.__thumbnails)

    def ParseFromYTMusicAPI(self,track):
        self.__videoID = SafeDictGet(track,'videoId')
        self.__setVideoID = SafeDictGet(track,'setVideoId')
        ytArtists = SafeDictGet(track,'artists',[])
        for ytArtist in ytArtists:
            artist = YoutubeArtist()
            artist.ParseFromYTMusicAPI(ytArtist)
            self.__artists.append(artist)
        self.__title = SafeDictGet(track,'title')
        self.__duration = SafeDictGet(track,'duration_seconds')
        self.__thumbnails = SafeDictGet(track,'thumbnails',[])

class YoutubePlaylist(object):
    def __init__(self):
        self.__ytTracks = []
        self.__title = None
        self.__playlistID = None

    def __str__(self):
        lines = []
        lines.append('ID = [%s]' % (str(self.__playlistID)))
        lines.append('title = [%s]' % (str(self.__title)))
        for track in self.__ytTracks:
            lines.append('  %s' % (str(track)))

        text = '\n'.join(lines)

        return text

    def ParseSummaryFromYTMusicAPI(self,playlist):
        print('Entering Summary')
        print('================')
        #pp = pprint.PrettyPrinter(indent=2)
        #pp.pprint(playlist)
        self.__title = SafeDictGet(playlist,'title')
        self.__playlistID = SafeDictGet(playlist,'playlistId')
        print(self.__title)
        print('Leaving Summary')

    def ParseDetailFromYTMusicAPI(self,playlist):
        print('Entering Detail')
        print(self.__title)
        #if (self.GetTitle() == 'Sync'):
        #    pp = pprint.PrettyPrinter(indent=2)
        #    pp.pprint(playlist)
        tracks = SafeDictGet(playlist,'tracks',[])
        print('Track:%d' % (len(tracks)))
        print('trackCount %d' % SafeDictGet(playlist,'trackCount',0))
        for track in tracks:
            ytTrack = YoutubeTrack()
            ytTrack.ParseFromYTMusicAPI(track)
            self.__ytTracks.append(ytTrack)
        print('Leaving Detail')
        print('--------------')

    def GetTrackCount(self):
        return len(self.__ytTracks)

    def GetTrack(self,index):
        return self.__ytTracks[index]

    def GetTitle(self):
        return (self.__title)

    def GetID(self):
        return (self.__playlistID)
