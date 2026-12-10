
class Solution:
    def canVisitAllRooms(self, rooms):
        vistited={0}
        stack=[0]

        while stack:
            room=stack.pop()
            for key in rooms[room]:
                if key not in vistited:
                    vistited.add(key)
                    stack.append(key)

        return len(vistited)==len(rooms)
