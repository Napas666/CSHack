import math, threading, time, os

# ── AIM ───────────────────────────────────────────────────
class Aim:
    on = False; fov = 30.; smooth = 3.; head = True

    def __init__(self, m): self.m = m; threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        while True:
            if self.on and self.m.ok:
                try: self._tick()
                except: pass
            time.sleep(0.008)

    def _tick(self):
        ca = self.m.angles(); src = self.m.my_pos(); bots = self.m.bots()
        best = None; best_d = self.fov
        for _, pos, _ in bots:
            t = (pos[0], pos[1], pos[2] + (64. if self.head else 0.))
            dx,dy,dz = t[0]-src[0], t[1]-src[1], t[2]-src[2]
            ta = (-math.degrees(math.atan2(dz, math.hypot(dx,dy))),
                   math.degrees(math.atan2(dy, dx)))
            d = math.hypot(_n(ca[0]-ta[0]), _n(ca[1]-ta[1]))
            if d < best_d: best_d, best = d, ta
        if best:
            self.m.set_angles(ca[0] + _n(best[0]-ca[0])/self.smooth,
                              ca[1] + _n(best[1]-ca[1])/self.smooth)

# ── BHOP ──────────────────────────────────────────────────
class Hop:
    on = False

    def __init__(self, m): self.m = m; self._air = False; threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        while True:
            if self.on and self.m.ok:
                try: self._tick()
                except: pass
            time.sleep(0.005)

    def _tick(self):
        try: import win32api, win32con
        except: return
        gnd = self.m.on_ground()
        if self._air and gnd:
            win32api.keybd_event(win32con.VK_SPACE, 0, 0, 0)
            time.sleep(0.013)
            win32api.keybd_event(win32con.VK_SPACE, 0, win32con.KEYEVENTF_KEYUP, 0)
        self._air = not gnd

# ── ESP ───────────────────────────────────────────────────
class ESP:
    on = False; pen = False; snap = False; w = h = 0

    def __init__(self, m): self.m = m; threading.Thread(target=self._loop, daemon=True).start()

    def _loop(self):
        try: import pygame, win32gui, win32con, win32api
        except: return
        pygame.init(); pygame.font.init()
        hw = 0
        for _ in range(30):
            for t in ("Counter-Strike","Half-Life"):
                hw = win32gui.FindWindow(None, t)
                if hw: break
            if hw: break
            time.sleep(1)
        if not hw: return
        rc = win32gui.GetWindowRect(hw)
        self.w, self.h = rc[2]-rc[0], rc[3]-rc[1]
        os.environ['SDL_VIDEO_WINDOW_POS'] = f"{rc[0]},{rc[1]}"
        sc = pygame.display.set_mode((self.w,self.h), pygame.NOFRAME|pygame.SRCALPHA)
        pygame.display.set_caption("ov")
        ow = pygame.display.get_wm_info()['window']
        ex = win32gui.GetWindowLong(ow, win32con.GWL_EXSTYLE)
        win32gui.SetWindowLong(ow, win32con.GWL_EXSTYLE, ex|win32con.WS_EX_LAYERED|win32con.WS_EX_TRANSPARENT|win32con.WS_EX_TOPMOST)
        win32gui.SetLayeredWindowAttributes(ow, win32api.RGB(0,0,0), 0, win32con.LWA_COLORKEY)
        win32gui.SetWindowPos(ow, win32con.HWND_TOPMOST, rc[0], rc[1], self.w, self.h, 0)
        fnt = pygame.font.SysFont("Arial", 11, bold=True)
        clk = pygame.time.Clock()
        while True:
            for e in pygame.event.get():
                if e.type == pygame.QUIT: return
            sc.fill((0,0,0))
            if self.on and self.m.ok: self._draw(sc, fnt, pygame)
            pygame.display.flip(); clk.tick(60)

    def _draw(self, sc, fnt, pg):
        mp = self.m.my_pos(); ang = self.m.angles()
        for _, pos, name in self.m.bots():
            rel = (pos[0]-mp[0], pos[1]-mp[1], pos[2]-mp[2]+36)
            pr = _w2s(rel, ang, self.w, self.h)
            if not pr: continue
            sx, sy, dist = pr
            col = (255,80,80,200) if dist<250 else (60,255,120,200) if (self.pen and dist<500) else (255,200,50,200)
            bh = max(18, int(1600/max(dist,1))); bw = max(10,bh//2)
            x1,y1 = sx-bw//2, sy-bh
            s = pg.Surface((bw,bh), pg.SRCALPHA); s.fill((*col[:3],30))
            pg.draw.rect(s, col, (0,0,bw,bh), 2); sc.blit(s,(x1,y1))
            sc.blit(fnt.render(name[:12],True,(220,220,220)),(x1,sy+2))
            if self.snap: pg.draw.line(sc,(180,60,255),(self.w//2,self.h),(sx,sy),1)

# ── Прицел ────────────────────────────────────────────────
class Sight:
    on=False; size=10; thick=2; gap=4; dot=True; outline=True; color=(0,255,80)

    def draw(self, sc, cx, cy):
        try: import pygame as pg
        except: return
        if not self.on: return
        s,t,g,c = self.size,self.thick,self.gap,self.color; oc=(0,0,0)
        def L(a,b,x,y,col,w): pg.draw.line(sc,col,(a,b),(x,y),w)
        if self.outline:
            L(cx-s-g,cy,cx-g,cy,oc,t+2); L(cx+g,cy,cx+s+g,cy,oc,t+2)
            L(cx,cy-s-g,cx,cy-g,oc,t+2); L(cx,cy+g,cx,cy+s+g,oc,t+2)
        L(cx-s-g,cy,cx-g,cy,c,t); L(cx+g,cy,cx+s+g,cy,c,t)
        L(cx,cy-s-g,cx,cy-g,c,t); L(cx,cy+g,cx,cy+s+g,c,t)
        if self.dot:
            if self.outline: pg.draw.circle(sc,oc,(cx,cy),t)
            pg.draw.circle(sc,c,(cx,cy),max(1,t-1))

# ── helpers ───────────────────────────────────────────────
def _n(a):
    while a>180: a-=360
    while a<-180: a+=360
    return a

def _w2s(rel, ang, sw, sh):
    import math
    p,y = math.radians(ang[0]), math.radians(ang[1])
    cp,sp,cy,sy = math.cos(p),math.sin(p),math.cos(y),math.sin(y)
    fwd=(cp*cy,cp*sy,-sp); right=(sy,-cy,0); up=(sp*cy,sp*sy,cp)
    dx,dy,dz = rel
    f=dx*fwd[0]+dy*fwd[1]+dz*fwd[2]
    r=dx*right[0]+dy*right[1]+dz*right[2]
    u=dx*up[0]+dy*up[1]+dz*up[2]
    if f<0.1: return None
    sc=sw/(2*math.tan(math.radians(45)))
    sx,sy_=int(sw/2+r/f*sc),int(sh/2-u/f*sc)
    if -300<sx<sw+300 and -300<sy_<sh+300: return sx,sy_,f
    return None
