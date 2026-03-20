import sys
from collections import deque

def main():
    if len(sys.argv) != 3:
        print("Usage: %s <infile> <outfile>" % sys.argv[0])
        sys.exit(1)

    # movie data: mn[i] = name, mc[i] = list of actor ids
    mn = []
    mc = []

    # actor data: an[i] = name, am[i] = list of movie ids
    an = []
    am = []
    ai = {}  # actor name -> id

    def gid(s):
        if s in ai:
            return ai[s]
        x = len(an)
        ai[s] = x
        an.append(s)
        am.append([])
        return x

    f = open("cleaned_movielist.txt", "r")
    for line in f:
        t = line.split()
        if len(t) < 2:
            continue
        mid = len(mn)
        mn.append(t[0])
        ids = []
        i = 1
        while i < len(t):
            a = gid(t[i])
            ids.append(a)
            am[a].append(mid)
            i += 1
        mc.append(ids)
    f.close()

    n = len(an)

    fi = open(sys.argv[1], "r")
    fo = open(sys.argv[2], "w")

    for line in fi:
        t = line.split()
        if len(t) < 2:
            fo.write("Not present\n")
            continue

        if t[0] not in ai or t[1] not in ai:
            fo.write("Not present\n")
            continue

        src = ai[t[0]]
        dst = ai[t[1]]

        if src == dst:
            fo.write(an[src] + "\n")
            continue

        # bfs
        vis = [0] * n
        pa = [-1] * n   # parent actor
        pm = [-1] * n   # parent movie
        vis[src] = 1
        q = deque()
        q.append(src)
        ok = 0

        while len(q) > 0 and ok == 0:
            cur = q.popleft()
            j = 0
            while j < len(am[cur]) and ok == 0:
                mid = am[cur][j]
                k = 0
                while k < len(mc[mid]):
                    nb = mc[mid][k]
                    if vis[nb] == 0:
                        vis[nb] = 1
                        pa[nb] = cur
                        pm[nb] = mid
                        q.append(nb)
                        if nb == dst:
                            ok = 1
                            break
                    k += 1
                j += 1

        if ok == 0:
            fo.write("Not present\n")
            continue

        # reconstruct
        path = []
        cur = dst
        while cur != src:
            path.append((pm[cur], cur))
            cur = pa[cur]

        out = an[src]
        i = len(path) - 1
        while i >= 0:
            out += " -(" + mn[path[i][0]] + ")- " + an[path[i][1]]
            i -= 1
        fo.write(out + "\n")

    fi.close()
    fo.close()

if __name__ == "__main__":
    main()