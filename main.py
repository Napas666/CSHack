import customtkinter as ctk
from tkinter import colorchooser
from mem  import Mem
from hack import Aim, Hop, ESP, Sight

ctk.set_appearance_mode("dark")
AC="#c850ff"; BG="#0d0d0d"; C1="#161616"; C2="#1a1a1a"

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("CS 1.6"); self.geometry("340x680"); self.resizable(False,False); self.configure(fg_color=BG)
        self.m=Mem(); self.aim=Aim(self.m); self.hop=Hop(self.m); self.esp=ESP(self.m); self.sight=Sight()
        self._ui(); self._tick()

    def _ui(self):
        h=ctk.CTkFrame(self,fg_color=C1,corner_radius=0,height=50); h.pack(fill="x")
        ctk.CTkLabel(h,text="CS 1.6 TRAINER",font=("Arial",15,"bold"),text_color=AC).pack(side="left",padx=14,pady=12)
        self._dot=ctk.CTkLabel(h,text="●",font=("Arial",18),text_color="#f44"); self._dot.pack(side="right",padx=12)
        self._sl=ctk.CTkLabel(h,text="NOT ATTACHED",font=("Arial",10),text_color="#555"); self._sl.pack(side="right")

        ctk.CTkButton(self,text="ATTACH TO CS 1.6",command=self._attach,
                      fg_color="#1e1040",hover_color="#2e1860",border_color=AC,border_width=1,
                      font=("Arial",12,"bold"),height=36,corner_radius=8).pack(fill="x",padx=14,pady=(10,0))

        self._dbg=ctk.CTkLabel(self,text="pitch=--.--  yaw=--.--  bots=--",font=("Courier",10),text_color="#333")
        self._dbg.pack(pady=2)

        t=ctk.CTkTabview(self,fg_color=C1,segmented_button_fg_color=C2,
                         segmented_button_selected_color="#2a1040",
                         segmented_button_selected_hover_color="#3a1860",text_color="#bbb")
        t.pack(fill="both",expand=True,padx=14,pady=4)
        for n in ("AIM","ESP","BHOP","SIGHT"): t.add(n)
        self._tab_aim(t.tab("AIM")); self._tab_esp(t.tab("ESP"))
        self._tab_hop(t.tab("BHOP")); self._tab_sight(t.tab("SIGHT"))

    def _tab_aim(self,t):
        self._sw_aim=self._sw(t,"AIMBOT",lambda:setattr(self.aim,'on',self._sw_aim.get()))
        self._sld(t,"FOV",2,60,30,lambda v:setattr(self.aim,'fov',float(v)),"deg")
        self._sld(t,"SMOOTH",1,20,3,lambda v:setattr(self.aim,'smooth',float(v)),"x")
        r=ctk.CTkFrame(t,fg_color="transparent"); r.pack(fill="x",padx=6,pady=4)
        ctk.CTkLabel(r,text="TARGET",font=("Arial",11),text_color="#aaa",width=70).pack(side="left")
        b=ctk.CTkSegmentedButton(r,values=["HEAD","BODY"],command=lambda v:setattr(self.aim,'head',v=="HEAD"),
                                  selected_color="#2a1040",unselected_color=C2,font=("Arial",11,"bold"))
        b.set("HEAD"); b.pack(side="right")

    def _tab_esp(self,t):
        self._sw_esp=self._sw(t,"ESP / WALLHACK",lambda:setattr(self.esp,'on',self._sw_esp.get()))
        self._sw_snp=self._sw(t,"SNAPLINES",lambda:setattr(self.esp,'snap',self._sw_snp.get()))
        self._sw_pen=self._sw(t,"PENBOX",lambda:setattr(self.esp,'pen',self._sw_pen.get()))

    def _tab_hop(self,t):
        self._sw_hop=self._sw(t,"BUNNY HOP",lambda:setattr(self.hop,'on',self._sw_hop.get()))
        ctk.CTkLabel(t,text="Зажми SPACE — прыжок автоматический",font=("Arial",10),text_color="#555").pack(padx=6,pady=4,anchor="w")

    def _tab_sight(self,t):
        self._sw_sgt=self._sw(t,"CROSSHAIR",lambda:setattr(self.sight,'on',self._sw_sgt.get()))
        self._sld(t,"SIZE",2,30,10,lambda v:setattr(self.sight,'size',int(v)),"px")
        self._sld(t,"WIDTH",1,6,2,lambda v:setattr(self.sight,'thick',int(v)),"px")
        self._sld(t,"GAP",0,20,4,lambda v:setattr(self.sight,'gap',int(v)),"px")
        self._sw_dot=self._sw(t,"CENTER DOT",lambda:setattr(self.sight,'dot',self._sw_dot.get())); self._sw_dot.select()
        r=ctk.CTkFrame(t,fg_color="transparent"); r.pack(fill="x",padx=6,pady=4)
        ctk.CTkLabel(r,text="COLOR",font=("Arial",11),text_color="#aaa",width=60).pack(side="left")
        self._cp=ctk.CTkLabel(r,text="  ",fg_color="#00ff50",corner_radius=4,width=28,height=18); self._cp.pack(side="right",padx=4)
        ctk.CTkButton(r,text="Pick",command=self._pick,fg_color=C2,hover_color="#2a1040",
                      font=("Arial",11),height=26,width=60,corner_radius=6).pack(side="right",padx=4)

    def _sw(self,p,lbl,cmd):
        r=ctk.CTkFrame(p,fg_color="transparent"); r.pack(fill="x",padx=6,pady=(8,2))
        ctk.CTkLabel(r,text=lbl,font=("Arial",12,"bold"),text_color="#ddd").pack(side="left")
        sw=ctk.CTkSwitch(r,text="",command=cmd,onvalue=True,offvalue=False,
                         button_color=AC,progress_color="#3d1a6e",width=44)
        sw.pack(side="right"); return sw

    def _sld(self,p,lbl,mn,mx,df,cmd,u=""):
        r=ctk.CTkFrame(p,fg_color="transparent"); r.pack(fill="x",padx=6,pady=2)
        ctk.CTkLabel(r,text=lbl,font=("Arial",10),text_color="#777",width=60).pack(side="left")
        vl=ctk.CTkLabel(r,text=f"{df}{u}",font=("Arial",10,"bold"),text_color=AC,width=38); vl.pack(side="right")
        def cb(v): vl.configure(text=f"{int(v)}{u}"); cmd(v)
        sl=ctk.CTkSlider(r,from_=mn,to=mx,number_of_steps=mx-mn,command=cb,button_color=AC,progress_color=AC)
        sl.set(df); sl.pack(side="left",fill="x",expand=True,padx=8)

    def _attach(self):
        ok,msg=self.m.attach()
        if ok: self._dot.configure(text_color="#4f8"); self._sl.configure(text="ATTACHED")
        else: self._dot.configure(text_color="#f44"); self._sl.configure(text=f"ERR: {msg[:25]}")

    def _pick(self):
        c=colorchooser.askcolor(color='#00ff50')
        if c and c[0]: self.sight.color=tuple(int(x) for x in c[0]); self._cp.configure(fg_color='#%02x%02x%02x'%self.sight.color)

    def _tick(self):
        if self.m.ok:
            try:
                p,y,_=self.m.angles(); b=self.m.bots()
                self._dbg.configure(text=f"pitch={p:.1f}  yaw={y:.1f}  bots={len(b)}",text_color="#555")
            except: pass
        self.after(150,self._tick)

App().mainloop()
