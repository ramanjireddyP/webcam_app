from filestack import Client
class Fileshare:
    def __init__(self,filepath,api_key="AcVQJ9vDuSSKIGGOhkhUjz"):
        self.filepath = filepath
        self.api_key = api_key
    def generate(self):
        client=Client(self.api_key)
        file=client.upload(filepath=self.filepath)
        return file.url

