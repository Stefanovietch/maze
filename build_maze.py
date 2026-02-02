import msvcrt
import os
import random
import numpy as np

def get_directions(maze,x,y,path):
    directions = []
    if abs(maze[x][y+1]) != 1:
        if maze[x][y+2] < path: directions.append([0,1])
        elif maze[x][y+1] == 0: maze[x][y+1] = (-1 if random.getrandbits(1) else path+1)
    if maze[x][y-1] != -1 and maze[x][y-1] != 1:
        if maze[x][y-2] < path: directions.append([0,-1])
        elif maze[x][y-1] == 0: maze[x][y-1] = (-1 if random.getrandbits(1) else path+1)
    if maze[x+1][y] != -1 and maze[x+1][y] != 1:
        if maze[x+2][y] < path: directions.append([1,0])
        elif maze[x+1][y] == 0: maze[x+1][y] = (-1 if random.getrandbits(1) else path+1)
    if maze[x-1][y] != -1 and maze[x-1][y] != 1:
        if maze[x-2][y] < path: directions.append([-1,0])
        elif maze[x-1][y] == 0: maze[x-1][y] = (-1 if random.getrandbits(1) else path+1)
    return directions

def build_maze(size):
    size = size*2+1
    new_maze = [[0]*size]*size
    new_maze = np.array(new_maze)
    x = 1
    y = 1
    path = size*size
    new_maze[x][y] = path

    for i in range(2, size-2, 2):
        for j in range(2, size-2, 2):
            new_maze[i][j] = -1

    new_maze[:, 0] = -1
    new_maze[-1, :] = -1
    new_maze[:, -1] = -1
    new_maze[0, :] = -1
    directions = [[1,0],[0,1]]
    while 0 in new_maze:
        while len(directions) > 0:
            direction = directions[random.randint(0,len(directions)-1)]

            x += direction[0]
            y += direction[1]
            path-=1
            new_maze[x][y] = path
            x += direction[0]
            y += direction[1]
            path-=1
            new_maze[x][y] = path

            directions = get_directions(new_maze,x,y,path)

        x, y = np.unravel_index(np.argmax(new_maze),new_maze.shape)
        directions = get_directions(new_maze,x,y,path)
        if len(directions) == 0:
            new_maze[x,y] = 1
            if new_maze[x][y+1] != -1: new_maze[x][y+1] = 1
            if new_maze[x][y-1] != -1: new_maze[x][y-1] = 1
            if new_maze[x+1][y] != -1: new_maze[x+1][y] = 1
            if new_maze[x-1][y] != -1: new_maze[x-1][y] = 1

    final_maze = np.array([[True]*size]*size)
    for xi in range(size):
        for yi in range(size):
            final_maze[xi][yi] = (True if new_maze[xi][yi] > 0 else False)
    final_maze[-1][-2] = True

    return final_maze

def get_key():
    while True:
        key = ord(msvcrt.getch())
        if key == 224: #Special keys (arrows, f keys, ins, del, etc.)
            key = ord(msvcrt.getch())
            if key == 80: #Down arrow
                return 'down'
            elif key == 72: #Up arrow
                return 'up'
            elif key == 77: #Right arrow
                return 'right'
            elif key == 75: #Left arrow
                return 'left'
            else:
                break
        elif key == 115:
            return 'save'
        else:
            break

size = 5
maze = build_maze(size)
exit_save = False
try:
    with open('maze_save_data.bnr','rb') as f:
        data = f.read()
        level = int(data[0])
        x = int(data[1])
        y = int(data[2])
        for i in range(size*2):
            for j in range(size*2):
                maze[i][j] = data[3+i*(size*2+1)+j] == 49
        print(maze)
except:
    level = 1
    x = y = 1

print('Use arrow keys to move. Press s to quit and save')
while level <= 6:
    print(f'Level {level}:')
    while not (y == size*2 and x == size*2-1):
        up, right, down, left = maze[y-1][x], maze[y][x+1], maze[y+1][x], maze[y][x-1]
        print(f"x {'U' if up else 'x'} x\n{'L' if left else 'x'} o {'R' if right else 'x'}\nx {'D' if down else 'x'} x\n-----")
        match get_key():
            case 'up':
                if up: y-=1
                else: print('Direction blocked')
            case 'left':
                if left: x-=1
                else: print('Direction blocked')
            case 'right':
                if right: x+=1
                else: print('Direction blocked')
            case 'down':
                if down: y+=1
                else: print('Direction blocked')
            case 'save':
                exit_save = True
                break
            case _: print('Not an input')
    if exit_save:
        break
    print('Level Complete!')
    level += 1
    maze = build_maze(size)
    x = y = 1

if level > 6:
    print('Challenge complete!')
    with open('maze_save_data.bnr','wb') as f:
        f.flush()
        f.close()
    os.remove('maze_save_data.bnr')
else:
    with open('maze_save_data.bnr','wb') as f:
        f.flush()
        f.write(level.to_bytes())
        f.write(x.to_bytes())
        f.write(y.to_bytes())
        for row in maze:
            for element in row:
                f.write((b'1' if element else b'0'))