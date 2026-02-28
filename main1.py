class tinga:
    def __init__(self):
        print("Constructor")
    def __del__(self):
            print("Destructor")
def create():
    s=tinga()
    return s
    
s1=create()