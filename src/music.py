#!/usr/bin/env python3
"""The Last Second • score for MIDNIGHT 64, two MOS 8580s on PAL.
Offline tracker and instrument compiler. Each row of the finished score is one
VIC frame, registers $00 through $18 of SID 1 followed by those of SID 2.
No sampled instruments. Run python3 music.py to rebuild music.bin.
"""
from pathlib import Path
from math import sin, pi
from collections import namedtuple

N = 15037
PAL = 985248
def at(step):
    return round(step*N/2400)

def pitch(n):
    return (int(n[-1])+1)*12 + dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[n[0]] + n.count('#')-n.count('b')

# Bars are 16 sixteenths at 120 BPM. The first field is the bass and harmony.
# Notes show pitch, octave, number of sixteenths. '-' is a rest, '~' a bend in.
chords, melody, modes = [], [], []
def part(mode, rows):
    for line in rows.strip().splitlines():
        c,*notes=line.split()
        chords.append(c)
        modes.append(mode)
        s=0
        for num in notes:
            bend=num.startswith('~')
            num=num.lstrip('~')
            if num.startswith('-'):
                s+=int(num[1:])
                continue
            k=2+(num[1] in '#b')
            n,duration=pitch(num[:k]),int(num[k:])
            melody.append(((len(chords)-1)*16+s,n,duration,bend))
            s+=duration
        assert s<=16,(len(chords),line,s)

# 00:00  Frozen bells. The last note of the four-note call falls unresolved.
part('glass',"""
Dm D57 -1 F56
Bb A57 -1 E56
F D55 -1 A42 C56 -1 A41
C G48 -4 A42 C52
Dm D56 F52 A54 G52 F52
Bb E56 D52 C54 A44
F A46 C52 F54 E52 C52
C G54 E54 D56
Gm Bb45 D53 G54 A52 Bb52
A A55 E53 C#54 E52 -1 A41
""")
# 00:20  Snow on the river. Call and answer across the water.
part('winter',"""
Dm D58 -2 A42 C52 E52
Bb F56 E52 D54 -2 C52
F A45 C53 F54 ~A54
C G56 E52 D53 C51 G44
Dm A43 D51 F56 E52 D54
Bb F56 G52 ~A54 F52 D52
Gm Bb44 D52 F52 G55 -1 F52
A E56 C#52 A44 -2 A42
Dm ~D56 F52 A56 G52
C E53 G51 E54 C56 A42
Bb D56 F52 A54 Bb52 A52
Gm G54 D53 Bb41 D54 F52 G52
As E54 A54 ~D66 C62
A C#58 -4 A42 C#52
""")
# 00:48  Escapement, clockwork ostinato and passing tones.
part('tick',"""
Dm D54 -4 A52 -2 E52
Dm F54 -4 E52 -2 D52
Bb D54 -4 F52 -2 A52
A C#54 -2 E52 A54 -2 A42
Dm D53 A41 D52 F52 E53 D51 A42 C52
C E53 G41 C52 E52 G54 E52 C52
Bb D53 F41 Bb42 D52 F54 D52 Bb42
A C#54 E53 A41 A54 G52 E52
Gm G53 D51 Bb52 G52 D53 Bb41 D52 F52
Bb F53 Bb41 D52 F52 A54 F52 D52
As E54 A54 D64 A52 F52
A E54 C#54 A44 -4
""")
# 01:12  Time gate. The harmony rises, then hangs on the dominant.
part('vortex',"""
Dm ~D68 A54 F54
Bb E54 F54 D58
F A44 C52 E52 F52 G52 A54
C G53 E51 C54 G44 C52 E52
Gm G56 Bb52 ~D64 Bb52 G52
Dm A56 F52 D54 F52 A52
Bb Bb54 A52 G52 F52 D52 F52 G52
As A54 E54 A54 ~D64
A C#65 A53 E52 C#52 -4
""")
# 01:30  Power-on hook. Accents anticipate the downbeat.
part('power',"""
Dm D53 D51 F52 -1 A53 G52 F52 E52
Bb D53 A41 Bb42 D52 F54 D52 F52
F A53 A51 C62 -1 A53 G52 F52 C52
C G56 E52 C53 G41 C52 E52
Dm D53 D51 F52 -1 A53 G52 F52 E52
Bb D54 F53 G51 ~A54 F52 D52
Gm G54 D52 Bb42 D52 F52 G52 Bb52
A A56 G52 E54 -2 C#52
Bb D54 F52 A52 ~D64 C62 A52
C C63 B51 G54 E52 G52 A52 G52
A A54 C#54 E53 A51 G52 E52
Dm F53 E51 D54 A44 -2 D52
""")
# 01:54  Headlights. Lift a whole step into E minor.
part('drive',"""
Em E53 G51 B54 A52 G52 E52 B42
C G54 -2 E52 C53 E51 G52 A52
G B54 D62 B52 G54 A52 B52
D ~A55 F#53 D54 D52 F#52
Em E53 G51 B52 B52 E63 D61 B52 G52
C A53 G51 E52 -1 C53 D52 E52 G52
Am A54 E52 C52 E52 G52 A52 C62
B B54 ~D#54 F#54 A52 B52
C ~C65 B51 A52 G54 E52 G52
D A53 F#51 D52 F#52 A54 B52 D62
Bm B54 F#52 D52 ~F#54 E52 D52
Em E56 G52 B54 A52 G52
C E54 G52 B52 ~C64 B52 A52
B B54 F#54 D#52 B42 D#52 F#52
Em ~E58 -2 E52 G52 B52
""")
# 02:24  Vector Dreams. Agitated 3+3+2 phrases over a moving floor.
part('vector',"""
Am A53 E53 C52 E53 G53 A52
F ~C63 A53 F52 A53 G53 F52
C E53 G53 C62 E63 D63 C62
G B54 G52 D52 B44 D52 G52
Am A53 C63 E62 C63 A53 G52
F F53 A53 C62 A53 G53 E52
Dm F52 D52 A42 D52 F51 G51 A52 C62 A52
E B54 G#52 E52 B42 E52 G#52 B52
Am ~A56 E52 A52 C62 B52 A52
Bb Bb54 F52 D52 Bb42 D52 F52 Bb52
F ~A53 G51 F52 C52 A44 C52 F52
C G53 E51 C52 G42 C52 E52 G52 C62
G G52 D52 G52 B52 D62 B52 G52 D52
A E53 C#51 A43 E41 A44 -4
""")
# 02:52  64 seconds. Pull down to a heartbeat, then rebuild the theme.
part('river',"""
Dm D58 F56
Bb A58 E56
F D55 A43 C58
C G46 C52 E54 G52 E52
Dm D54 A44 D54 F54
Am E56 C52 A44 C52 E52
Bb F54 D52 F52 ~A54 F52 D52
F C54 A44 C54 A44
Gm Bb44 D54 G54 F52 D52
Dm A44 D52 F52 A54 G52 F52
Bb D54 F54 Bb54 A52 G52
A E56 C#52 A44 C#54
""")
part('rise',"""
Dm D53 D51 F52 -1 A53 G52 F52 E52
Bb D53 A41 Bb42 D52 F54 D52 F52
F A53 A51 C62 -1 A53 G52 F52 C52
C G56 E52 C53 G41 C52 E52
Gm G53 Bb51 D64 Bb52 G52 F52 D52
Dm A53 F51 D54 A44 D52 F52
Bb Bb54 A52 G52 F54 E52 D52
A C#54 E54 ~A56 G52
Dm F56 D52 F54 A54
C G54 E54 C54 G54
Bb F54 D54 Bb44 D54
Gm G44 Bb44 D54 G54
As A54 E54 D54 E54
A C#54 E54 A54 E54
A A48 -8
""")
# 03:46  Each window digit is a two-beat chime.
part('ten',"""
Dm D54 -4 A44
Bb Bb44 -4 D54
Gm G54 -4 F54
As E54 -4 A54
A A44 -4 C#54
""")
# 03:56  F sharp at last. Primary hook opens out into D major.
part('spark',"""
D D54 F#54 A54 E54
G G54 B52 A52 G54 D52 E52
Bm F#54 A54 ~D66 B52
A A54 E54 C#54 E52 A52
D D63 A51 F#52 D52 F#53 A51 B52 A52
G G54 B54 ~D64 B52 G52
A A53 C#61 E64 C#62 A52 G52 E52
Bm F#54 D54 B44 D52 F#52
G G54 D53 B41 G54 A52 B52
Em ~B55 G53 E54 G52 B52
A A54 E54 A52 B52 C#64
""")
# 04:18  Gold. Countermelody climbs in sixths.
part('gold',"""
D ~D66 A52 F#54 E52 D52
A E53 F#51 A54 C#54 E52 A52
Bm B53 D61 B52 A52 F#54 D52 F#52
G G54 B52 A52 G54 F#52 E52
D D53 D51 F#52 -1 A53 G52 F#52 E52
G D54 G52 B52 ~D64 B52 G52
Em E54 G54 B54 G52 E52
A A54 E54 C#54 E52 G52
Bm F#54 A54 B52 C#62 D64
G ~B54 G54 D54 E52 G52
A A54 C#64 E64 C#64
""")
# 04:40  Last snowfall, one last bell.
part('snow',"""
D D68 A54 F#54
G G56 F#52 D58
Bm F#54 A54 B54 A52 F#52
A E58 C#54 E54
D D58 F#58
G A58 E58
Em G56 F#52 E54 B44
A A44 C#54 E54 A54
D D512
D
""")
assert len(chords)==150

# Accompaniment. Stem 0-2 is the self-contained mono version. Stems 3-5
# add an antiphonal voice, a second keyboard and a second percussionist.
Ev = namedtuple('Ev','start end n name bend chord')
voices=[{} for _ in range(6)]
def play(ch,s,n,d,name,bend=0,chord=()):
    start=at(s)
    if start>=N:return
    end=max(start+1,at(s+d))
    voices[ch][start]=Ev(start,end,n,name,bend,chord)

def harmony(symbol):
    bass={'B':35,'Bb':34,'C':36,'D':38,'E':40,'F':41,'G':31,'A':33}[
        'Bb' if symbol.startswith('Bb') else symbol[0]]
    third=3 if 'm' in symbol else 5 if 's' in symbol else 4
    return bass,(0,third,7,12)
def below(c,n):
    bass,chord=harmony(c)
    return max(bass+x+k*12 for x in chord for k in range(1,5) if bass+x+12*k<=n-3)
def lead(mode,b):
    if b<5 or b in (86,87,88,89,144,145,148):return 'bell'
    if mode=='ten':return 'toll'
    if mode in ('winter','glass','river','snow'):return 'flute'
    if mode=='tick':return 'reed'
    if mode=='vortex' or 94<=b<98:return 'string'
    if mode=='drive' and b>=61 or mode=='spark' or b in (137,138,139):return 'saw'
    if mode=='vector':return 'solo'
    return 'hero'
def compose():
    last=74
    for s,n,dur,glide in melody:
        b=s//16
        m=modes[b]
        inst=lead(m,b)
        length=max(.8,dur-(.23 if dur>1 else .13))
        play(0,s,n,length,inst,last-n if glide else 0)
        last=n
        if m=='ten':
            play(3,s+.19,n+12,1.9,'chime')
        elif m in ('spark','gold') or (b in (12,16,19,21,30,46,48,49,59,61,72,78,83,98,102,105,144,145)):
            # Third or sixth below. Slightly late entries round the attack.
            if dur>=2:
                p=below(chords[b],n)
                if dur>=4 and b%2==1:p-=12
                play(3,s+.17,p,max(.7,dur-.41),'twin')
        elif dur>=2 and b<148 and b!=112:
            # Dotted-eighth delay, or a distant quarter note in the prologue.
            lag=4.125 if b<4 or b==86 else 3.125
            play(3,s+lag,n-.10,min(3.2,dur*.82),'shadow')
    for b,(c,m) in enumerate(zip(chords,modes)):
        s=16*b
        root,ch=harmony(c)
        tri=ch[1]
        top=root+24
        finish=b==149 or modes[b+1]!=m
        # Chord shapes voiced close to middle C. Avoid doubling the tune.
        p0=top+ch[0]; p1=top+tri; p2=top+7;p3=top+12
        if root>=40:p0-=12;p1-=12;p2-=12;p3-=12
        if m=='ten':
            for j in (0,8):
                idx=(b-113)*2+j//8
                play(1,s+j,38+([0,0,-4,-4,-7,-7,-5,-5,-5,-5][idx]),2.8,'timp')
                play(2,s+j,101,1,'tock')
                if idx<9:play(5,s+j+4,95,1,'tick')
                if idx<8:play(4,s+j,top+7,2.4,'round')
            continue
        if b==149:continue
        ringing= b<6 or b in (86,87,88,89) or b>=144
        gentle=ringing or m in ('river','winter','glass','snow') or b in range(24,28) or b>=106 and b<113
        entry=b in (45,57,72,98,118,129)
        # Bass. Rests on the downbeat make room for the punch of the kick.
        if ringing or b==112:
            play(1,s,root,14 if b!=112 else 8,'organ')
            if b not in (0,112):
                play(2,s,p1,14,'mist')
                play(4,s+.12,p2,14,'round')
            if b<4 or 86<=b<90 or 144<=b<148:
                # The strings outline a moving chord beneath the bells.
                for j,v in enumerate((p2,p3,p1,p2)):
                    play(4,s+j*4,v,3.8,'lyre')
            if b==148:
                play(3,s+.28,p3+7,11,'shadow')
            continue
        if gentle:
            for j,n,k in [(0,root,6.6),(8,root+7 if b%2 else root+12,3.8),(12,root,3.1)]:
                play(1,s+j,n,k,'warm')
        else:
            if m in ('drive','gold','spark'):
                seq=[(0,0,1.5),(2,0,1.7),(4,12,1.1),(5,7,1),(6,0,1.8),(8,0,1.5),(10,0,1.3),(11,12,1),(12,0,1.5),(14,7,1.3),(15,12,1)]
            elif m=='vector':
                seq=[(0,0,2.7),(3,12,2.2),(6,0,1.8),(8,7,1.4),(9,12,1.2),(11,0,2.4),(14,7,1.3),(15,12,1)]
            elif b%4==3:
                seq=[(0,0,1.4),(2,12,1.4),(4,0,1.6),(6,7,1.4),(8,0,1.4),(10,0,1.5),(12,7,1.5),(14,12,1.5)]
            else:
                seq=[(0,0,2.1),(3,0,2.2),(6,12,1.7),(8,0,1.8),(10,7,1.5),(12,0,1.5),(14,12,1.4)]
            for j,k,l in seq:
                if b==44 and j>=12:continue
                if j==15:k=(harmony(chords[b+1])[0]-root-1)
                play(1,s+j,root+k,l,'pump' if j and j%4 else 'bass')
        # Secondary accompaniment: ostinato, open fifths, suspended pads.
        if m in ('winter','river','snow','glass','tick') or b>=106 and b<113:
            patterns=[[p0,p2,p3,p1,p2,p3,p1,p2],[p1,p3,p2,p1,p0,p2,p3,p2]]
            for j,n in enumerate(patterns[b%2]):
                play(4,s+j*2,n,1.67,'plip' if m=='tick' else 'lyre')
        elif m=='vortex':
            for j in range(16):
                k=(j+b)%8
                play(4,s+j,p0+[0,tri,7,12,12+tri,12,7,tri][k],1,'spiral')
        elif m in ('vector','drive') or b%4==2:
            for j in (0,2,4,6,8,10,12,14):
                n=[p0,p2,p3,p2,p1,p2,p3,p2][j//2]
                play(4,s+j,n,1.65,'pluck')
        else:
            play(4,s,p1,7.6,'pad')
            play(4,s+8,p2,7.4,'pad')
        # Mono drum and chord channel. Arps alternate every two SID frames.
        kicks=(0,8) if b%4 not in (2,3) else (0,6,8) if b%4==2 else (0,8,10)
        if b<14 or 86<=b<94 or b>=140:
            for j,k in ((0,p1),(8,p2)):
                play(2,s+j,k,7.1,'mist')
            if b in (9,13,93):play(5,s+12,90,4,'wash')
            continue
        if b in range(24,28):
            for j in (0,4,8,12):play(2,s+j,94,1,'tick' if j%8 else 'tock')
            for j in range(2,16,2 if b>=26 else 4):
                play(5,s+j,[p2+12,p3+12,p2+12,p1+12][j//2%4],1,'chime')
            continue
        if 106<=b<=112:
            for j in (0,8):
                play(2,s+j,48,2,'kick')
                play(2,s+j+4,101,1,'tock')
            for j in range(0,16,2 if b<110 else 1):
                play(5,s+j,88,1,'roll')
            continue
        for j in kicks:play(2,s+j,48,2,'kick')
        for j in (4,12):play(2,s+j,70,2,'brush' if gentle else 'snare')
        for j in (2,6,10,14):
            if j in kicks:continue
            if m in ('winter','river','tick') or b in (37,40):
                play(2,s+j,99,1,'hat' if m!='tick' else 'tick')
            else:
                notes=(p0,p1,p2) if j in (2,10) else (p1,p2,p3)
                play(2,s+j,notes[0],1.9,'arp',chord=notes)
        # The second chip carries the high end of the kit and syncopation.
        if m in ('winter','river','tick'):
            for j in (2,6,10,14):play(5,s+j,100,1,'hat' if b%4 else 'tick')
        else:
            for j in range(0,16,2):
                k='kick' if j in (4,12) and m in ('drive','spark','gold') else 'hat'
                if j%4==2:k='open' if j in (6,14) else 'hat'
                if m in ('power','drive','vector','spark','gold') and j in (0,8):k='kick'
                play(5,s+j,96,1.6,k)
            if b%4==2:
                for j in (3,7,11,15):play(5,s+j,96,1,'soft')
        if b in (19,23,31,35,39,44,48,52,56,60,64,68,71,75,79,85,97,101,105,121,125,128,132,136,139):
            for j in ((12,13,14,15) if finish or b%4 else (10,12,15)):
                play(5,s+j,63+j,1,'roll' if j!=15 else 'snare')
            play(2,s+14,58,1.6,'tom')
        if entry:
            voices[5].pop(at(s+2),None)
            play(5,s,88,3.7,'wash')
        if m=='vortex':
            for j in (2,4):voices[5].pop(at(s+j),None)
            play(5,s,82,6,'wind')
            if b in range(41,45):
                for i in range(8,16,1 if b>=43 else 2):
                    play(5,s+i,62+(b-41)*3+i//2,1,'roll')
            if b==44:
                for channel in (1,2,3,4,5):play(channel,s+12,0,1,'rest')
        if m=='spark' and b in (118,120,123,126,128):
            for j in (8,10):voices[5].pop(at(s+j),None)
            play(5,s+6,72,2.5,'launch')
            play(5,s+9,82,2.7,'burst')

# SID instruments. Envelope and waveform changes occur on the video clock.
# ADSR nibbles in the standard AR/DR/SL/RR order.
TRI,SAW,PUL,NOI=0x10,0x20,0x40,0x80
def oscillator(e,frame):
    a=frame-e.start
    l=e.end-e.start
    t=min(l-1,a)
    n=e.n
    k=e.name
    wave=PUL
    pw=1690
    vibrato=min(1.,max(0.,(t-6)/7))*sin(.635*(t-5))
    if e.bend:
        n+=e.bend*max(0,1-t/4)**2
    if k=='rest':return (0,0,0,0,0,0,0)
    if k in ('bell','toll'):
        # Pure triangle, with a bright octave transient for the countdown.
        env=0x2a5b if k=='bell' else 0x1858
        wave=TRI
        if t==0 and k=='toll':n+=12
        pw=1024
        if t>8:n+=.06*vibrato
    elif k=='flute':
        env=0x3787
        wave=PUL
        pw=1630+315*sin(.205*t)+100*sin(.019*frame)
        if not e.bend:n-=.38*max(0,1-t/3)**2
        n+=.14*vibrato
    elif k=='reed':
        env=0x1455
        pw=1070+370*sin(.25*t+.4)
        n+=.13*vibrato
    elif k=='string':
        env=0x49b8
        wave=SAW
        n+=.19*vibrato
    elif k=='hero':
        env=0x1585
        pw=1325+482*sin(.20*t+.60)+158*sin(frame*.08)
        if t==0 and l>15 and not e.bend:wave=SAW
        n+=.18*vibrato
    elif k=='saw':
        env=0x15b6
        wave=SAW
        if not e.bend:n-=.48*max(0,1-t/3)**2
        n+=.16*vibrato
    elif k=='solo':
        env=0x1575
        pw=1190+550*sin(t*.31+1.23)+125*sin(frame*.043)
        n+=.21*vibrato
    elif k=='twin':
        env=0x3666
        n+=.067-.11*vibrato
        pw=1536+342*sin(t*.28)
    elif k=='shadow':
        env=0x4548
        n+=.055*vibrato
        wave=TRI
    elif k=='chime':
        env=0x1507
        wave=TRI
    elif k=='organ':
        env=0x6879
        wave=TRI
        pw=1740+200*sin(frame*.11)
    elif k=='warm':
        env=0x2796
        pw=1820+185*sin(frame*.12)
    elif k in ('bass','pump'):
        env=0x1594 if k=='pump' else 0x06b4
        pw=1290+450*sin(.13*frame)+324*sin(.24*t+1)
        if t<1:n+=.4
        if k=='pump':wave=SAW
    elif k=='pad':
        env=0x5979
        wave=SAW
        n+=.071+vibrato*.09
    elif k=='mist':
        env=0x687a
        wave=TRI
        n-=.04+vibrato*.09
    elif k=='round':
        env=0x4888
        wave=TRI
        n+=.086+vibrato*.08
    elif k=='lyre':
        env=0x1646
        wave=TRI
        if not t:n+=12
    elif k=='pluck':
        env=0x1545
        pw=950+105*t
    elif k=='plip':
        env=0x1404
        wave=TRI if t>0 else PUL
        pw=780
    elif k=='spiral':
        env=0x1345
        wave=SAW
    elif k=='arp':
        env=0x1343
        n=e.chord[(t//2)%3]
        pw=445+34*t
        wave=PUL if (e.start*2400/N)//16 in range(72,86) else SAW
    elif k in ('tick','tock'):
        env=0x0102
        if t==0:wave=NOI
        else:
            wave=TRI
            n=82 if k=='tick' else 72
    elif k in ('kick','tom','timp'):
        env=0x0985 if k=='kick' else 0x0a56
        wave=TRI
        table=[69,53,44,39,36,34,32,31,30,29,28,27] if k=='kick' else [n+13,n+7,n+4,n+2,n+1,n]
        n=table[min(t,len(table)-1)]
        if k=='kick' and t<2:
            wave=SAW if t else PUL
            pw=1980
    elif k in ('snare','roll','brush'):
        env=0x0664 if k=='snare' else 0x0413 if k=='brush' else 0x0422
        wave=NOI
        n=94-t*.40
        if t==1:
            wave=TRI if k=='brush' else SAW
            n=53 if k=='snare' else 60
    elif k in ('soft','hat','open','wash','wind','burst'):
        wave=NOI
        env={'soft':0x1101,'hat':0x0302,'open':0x0604,'wash':0x0907,'wind':0x7507,'burst':0x0706}[k]
        n={'soft':103,'hat':105,'open':101,'wash':98,'wind':78+t*.58,'burst':86-t*.5}[k]
    elif k=='launch':
        env=0x1653
        wave=TRI
        n=73+t*2
    else:raise KeyError(k)
    freq=max(1,min(65535,round(440*2**((n-69)/12)*16777216/PAL)))
    width=max(40,min(2040,round(pw)))
    ctl=wave+(a<l)
    return (freq&255,freq>>8,width&255,width>>8,ctl,env>>8,env&255)

def control(chip,frame,e):
    step=2400*frame/N
    b=int(step//16)
    phase=step%16
    mode=modes[b]
    x=frame-e.start if e else 200
    if chip==0:
        # Open the shared low-pass from a dark winter tone to a clear lead.
        cf=102+int(218*max(0,1-x/10)**2+36*sin(.077*frame))
        route=0x32
        if mode in ('glass','winter','river','ten','snow') or b in range(24,28):
            cf=310+int(84*sin(.044*frame)+48*max(0,1-x/22))
            route=0x13
        elif mode=='vortex':
            cf+=int(108*(1+sin(.182*frame)))
        elif mode=='vector':
            cf+=int(72*(1+sin(.217*frame)))
        if mode in ('power','spark','gold','drive'):
            route=0x23
            cf=610+int(198*sin(frame*.043)+86*max(0,1-x/12))
            if mode=='drive':cf+=146
        elif mode=='river':
            cf=221+int(40*sin(frame*.019))+int((b-86)*10)
        elif mode=='snow':
            cf=272+int(40*sin(frame*.021))
        volume=15
    else:
        # Pad/echo low-pass. Hats retain the unfiltered top end.
        cf=236+int(121*sin(pi*phase/8)+74*sin(.11*frame))
        route=0x23
        if mode in ('ten','winter','river','glass','snow'):cf=362
        if mode in ('power','drive','vector','spark','gold'):cf+=90
        volume=11 if mode not in ('spark','gold','drive') else 12
    if step<8:volume=round(volume*(.55+.45*step/8))
    if 235.34<step/8<236:
        volume=round(volume*max(0,1-(step/8-235.34)/.16))
    if frame>=at(1888): # Launch exactly on the first PAL frame of 03:56
        volume=15 if not chip else (12 if mode in ('spark','gold') else 11)
    if step>2369:volume=round(volume*max(0,(2398-step)/29))
    return (cf&7,cf>>3,route,16+volume)

def compile_track():
    compose()
    buf=bytearray()
    last=[None]*6
    for frame in range(N):
        for v in range(6):
            if frame in voices[v]:last[v]=voices[v][frame]
            e=last[v]
            data=oscillator(e,frame) if e else [0]*7
            # 20 ms hard restart before the next note. Drop gate and select
            # fastest decay/release to reduce the risk of SID ADSR delay.
            if frame+1 in voices[v]:
                data=(*data[:4],data[4]&0xfe,0,0)
            buf.extend(data)
            if v in (2,5):buf.extend(control(v//3,frame,last[v-1]))
    assert len(buf)==50*N
    return bytes(buf)
if __name__=='__main__':
    dst=Path(__file__).with_suffix('.bin')
    dst.write_bytes(compile_track())
    print('The Last Second:',len(chords),'bars,',sum(map(len,voices)),'events,',N,'PAL frames')
