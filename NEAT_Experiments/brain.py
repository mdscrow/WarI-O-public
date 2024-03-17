# controlls innovation numbers and speciation and the like, anything done outside of genomes

class Brain():
    def __init__(self):
        self.innovTracks = []
        self.totalGlobalInnov = 0

    def newConnectionInnov(self,connection):
        nodeData = connection.getConnectedNodes()
        if self.totalGlobalInnov == 0: # if the first ever connection
            self.totalGlobalInnov += 1
            self.innovTracks.append([nodeData, self.totalGlobalInnov])
            return self.totalGlobalInnov
        else: #if not the first ever connection
            for innov in self.innovTracks:
                if nodeData == innov[0]: #checks if the nodeData matches an previouslt defined innovations
                    return innov[1] # if so it returns that innovation number, ending the function and allowing the connection to update accordingly
                # as the method would have returned by now if there was an existing match we now now to add a new innovation
                self.totalGlobalInnov += 1
                self.innovTracks.append([nodeData, self.totalGlobalInnov])
                return self.totalGlobalInnov
            

        