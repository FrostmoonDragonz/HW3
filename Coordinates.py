import math
class Coord: 
  
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def move(self, dx, dy):
        self.x = self.x +dx
        self.y = self.y +dy
        
    
    def distance(self, other):
        dx = self.x -  other.x
        dy = self.y - other.y

        return math.sqrt(dx**2+dy**2)
    def __str__(self):
        return f'X: {self.x} \tY: {self.y}'
            
        
        
temp1= Coord(1, 2)
temp1.move(1, -1)
print(temp1)

temp2 = Coord(0,0)

print(temp1.distance(temp2))