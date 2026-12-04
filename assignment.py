# You can remove 'pass' if you written code in the function
# Do NOT use .append() or .pop() inside Enqueue() and Dequeue() - move the pointers yourself.

# Exercise 1
Queue = []
for x in range(5):
    Queue.append(-1)
HeadPointer = -1
TailPointer = -1
NumberItems = 0


def IsEmpty():
    global NumberItems
    if NumberItems == 0:
        return True
    return False


def IsFull():
    global NumberItems
    if NumberItems == 5:
        return True
    return False


# Exercise 2
def Enqueue(Data):
    global Queue, HeadPointer, TailPointer, NumberItems
    if NumberItems == 5:
        return False
    if NumberItems == 0:
        HeadPointer = 0
        TailPointer = 0
    else:
        TailPointer = TailPointer + 1
        if TailPointer == 5:
            TailPointer = 0
    Queue[TailPointer] = Data
    NumberItems = NumberItems + 1
    return True


# Exercise 3
def Dequeue():
    global Queue, HeadPointer, TailPointer, NumberItems
    if NumberItems == 0:
        return -1
    DataToReturn = Queue[HeadPointer]
    HeadPointer = HeadPointer + 1
    if HeadPointer == 5:
        HeadPointer = 0
    NumberItems = NumberItems - 1
    if NumberItems == 0:
        HeadPointer = -1
        TailPointer = -1
    return DataToReturn


# Exercise 4
def Peek():
    global Queue, HeadPointer, TailPointer
    if IsEmpty() == True:
        return -1
    return Queue[HeadPointer]


def ShowQueue():
    global Queue, HeadPointer, TailPointer, NumberItems
    String = ""
    if IsEmpty() == True:
        return String
    Index = HeadPointer
    for x in range(NumberItems):
        String = String + str(Queue[Index]) + " "
        Index = Index + 1
        if Index == 5:
            Index = 0
    return String.strip()


# Exercise 5
def Playlist(Songs, Plays):
    global Queue, HeadPointer, TailPointer, NumberItems
    Queue = []
    for x in range(5):
        Queue.append(-1)
    HeadPointer = -1
    TailPointer = -1
    NumberItems = 0
    for Song in Songs:
        Enqueue(Song)
    PlayedSongs = []
    for x in range(Plays):
        CurrentSong = Dequeue()
        if CurrentSong == -1:
            break
        PlayedSongs.append(CurrentSong)
        Enqueue(CurrentSong)
    return PlayedSongs
