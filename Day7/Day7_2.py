from collections import deque

from Day7_1 import load_data

betweens, vectors, knowns = load_data("data.txt")
unvisited = betweens+vectors+knowns

X = [x for x in unvisited if x['name']=="X"][0]
path = [X['name']]
unvisited.remove(X)
queue = deque(X['frm'])
while True:
    current = queue.popleft()
    path.append(current['name'])
    if current in betweens:
        pass
    if current in vectors:
        if current['frm'] not in path:
            path.append(current['frm'])
if X in vectors:
    dupes = [x for x in vectors if x['name']!=X["name"] and x['vect']==X["vect"] and x['frm']==X["frm"]]
if X in betweens:

