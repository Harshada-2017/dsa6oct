class bst:
    def __init__(self):
        self.root=None

    def count(self,rt):
        if rt is None:
            return rt

        if rt.data>50:
            return 1 +self.count(rt.left)+ self.count(rt.right)
        else:
        return self.count(rt.left)+self.count(rt.right)
    
    def del(self,rt,val):
        if rt==None:
            return rt 

        if rt.data<val:
            rt.left=self.delete(rt.left,val)
        if rt.data<val:
            rt.right=self.delete(rt.right,val)
        
        elif rt