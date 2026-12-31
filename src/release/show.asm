; MIDNIGHT 64 / ULTIMATE EDITION
; PAL C64 + 16 MiB REU. Assemble with 64tass -a -B --cbm-prg
; Optional -D stereo=0 builds the one-SID mix. No drive, ROM or IRQ calls in show.
; The inactive VIC bank is prepared one retrace ahead. REU reads only.
.weak
stereo = 1
.endweak
counter = $02a0
vbank = $02a2
pos = $02a3
data = $0300
next = $0380
sid = $d400
reu = $df00
cmd = reu+1
count = 15037
* = $0801
    .byte $0b,8,10,0,$9e,$32,$30,$36,$31,0,0,0
entry:
    sei
    cld
    lda #$35
    sta $01
    lda #<nmi
    sta $fffa
    lda #>nmi
    sta $fffb
    lda #$7f
    sta $dc0d
    sta $dd0d
    lda $dc0d
    lda $dd0d
    lda #0
    sta $d01a
    sta $d015
    sta $d011
    sta $d020
    sta $d021
    sta $d017
    sta $d01b
    sta $d01c
    sta $d01d
    sta reu+9
    sta reu+10
    sta $dc03
    sta $dc00
    lda #$ff
    sta $dc02
    lda $dd02
    ora #3
    sta $dd02
    lda $dd00
    and #$fc
    ora #2
    sta vbank
    sta $dd00
    jsr clear_sid
; Detect PAL by the length of the raster, including line 300.
    jsr vsync
    lda #44
probe:
    bit $d011
    bpl need_pal
    cmp $d012
    bne probe
; Both ends of the REU have independent signatures. Verify the last one
; so a masked/wrapped small REU cannot silently play corrupted assets.
    ldx #0
    jsr check
    ldx #8
    jsr check
    lda #$38
    sta $d018
    lda #$18
    sta $d016
    ldx #0
copy_shapes:
    .for p in range(8)
    lda shapes+p*256,x
    sta $4000+p*256,x
    sta $8000+p*256,x
    .endfor
    lda #0
    sta $4800,x
    sta $4900,x
    sta $8800,x
    sta $8900,x
    inx
    bne copy_shapes
    lda #0
    sta counter
    sta counter+1
    sta pos
    lda #1
    sta pos+1
    lda #0
    sta pos+2
    jsr prepare
; Frame start. The next 128-byte packet is already present in data.
frame:
    jsr vsync
    lda vbank
    sta $dd00
    inc counter
    bne nocarry
    inc counter+1
nocarry:
    ; SID writes 8 cycles apart, three voices per chip, fixed order.
    .for i in range(25)
    lda data+i
    sta sid+i
    .endfor
    .if stereo
    .for i in range(25)
    lda data+25+i
    sta sid+32+i
    .endfor
    .endif
    ; Five rows per strip. The only shared VIC buffer is colour RAM.
    .for band in range(5)
    lda #<($d800+band*200)
    sta reu+2
    lda #>($d800+band*200)
    sta reu+3
    lda data+56+band*9
    sta reu+4
    lda data+57+band*9
    sta reu+5
    lda data+58+band*9
    sta reu+6
    lda #200
    sta reu+7
    lda #0
    sta reu+8
    lda #$91
    sta cmd
    .endfor
    lda #$3b
    sta $d011
    lda data+127
    cmp #$ff
    beq scroll_positions
    lda #0
    sta $d017
    sta $d01d
    ; bit 7 of the shape byte carries X bit 8. Positions are in VIC coordinates.
    .for i in range(8)
    lda data+95+i*4
    sta $d000+2*i
    lda data+96+i*4
    sta $d001+2*i
    lda data+98+i*4
    sta $d027+i
    lda data+97+i*4
    asl a
    ror $fb
    .endfor
    lda $fb
    sta $d010
    lda data+127
    ; Mask $ff is reserved for the scroller, $fe means all sprites.
    cmp #$fe
    bne maskready
    lda #$ff
maskready:
    sta $d015
    jmp advance
scroll_positions:
    lda #$c0
    sta $d010
    lda #$ff
    sta $d017
    sta $d01d
    sta $d015
    .for i in range(8)
    lda data+119
    clc
    adc #<(i*48)
    sta $d000+i*2
    lda data+120
    clc
    adc #i*20
    tax
    lda wave,x
    clc
    adc data+121
    sta $d001+i*2
    lda colors,x
    sta $d027+i
    .endfor
advance:
    lda counter+1
    cmp #>count
    bne more
    lda counter
    cmp #<count
    beq finish
more:
    lda vbank
    eor #3
    sta vbank
    jsr prepare
    jmp frame
finish:
    jsr vsync
    jsr clear_sid
    lda #0
    sta $d015
    sta $d011
    sta $d020
    lda #$ff
    sta $dc00
    ; A silent black end for capture. SPACE repeats from the first bar.
    lda #$7f
    sta $dc00
    lda #$10
waitkey:
    bit $dc01
    bne waitkey
    jmp entry
nmi:
    rti
vsync:
    bit $d011
    bmi vsync
wait:
    bit $d011
    bpl wait
    rts
clear_sid:
    ldx #24
    lda #0
silence:
    sta sid,x
    .if stereo
    sta sid+32,x
    .endif
    dex
    bpl silence
    rts

; Addressing is explicit even across the 512 KiB legacy REU boundary.
prepare:
    lda #0
    sta reu+2
    sta reu+8
    lda #3
    sta reu+3
    lda pos
    sta reu+4
    lda pos+1
    sta reu+5
    lda pos+2
    sta reu+6
    lda #128
    sta reu+7
    lda #$91
    sta cmd
    lda pos
    eor #$80
    sta pos
    bne noinc
    inc pos+1
    bne noinc
    inc pos+2
noinc:
    lda vbank
    and #3
    cmp #2
    beq bank1
    jmp bank2
    .for base in $4000,$8000
    .if base == $4000
bank1:
    .else
bank2:
    .endif
    .for band in range(5)
    .for kind in range(2)
    destaddr := base + ($2000 + 1600*band, $c00 + 200*band)[kind]
    sizeval := (1600,200)[kind]
    packet := data+50+band*9+kind*3
    lda #<destaddr
    sta reu+2
    lda #>destaddr
    sta reu+3
    lda packet
    sta reu+4
    lda packet+1
    sta reu+5
    lda packet+2
    sta reu+6
    lda #<sizeval
    sta reu+7
    lda #>sizeval
    sta reu+8
    lda #$91
    sta cmd
    .endfor
    .endfor
    lda data+127
    cmp #$ff
    beq +
    .for i in range(8)
    lda data+97+i*4
    and #31
    sta base+$ff8+i
    .endfor
    rts
+   ; 24 live glyphs per PAL frame, double-size hires sprites, 7 scanlines.
    .for i in range(8)
    lda #32+i
    sta base+$ff8+i
    .endfor
    .for i in range(24)
    ldx data+95+i
    .for line in range(7)
    lda font+256*line,x
    sta base+$800+(i/3)*64+(i%3)+line*3
    .endfor
    .endfor
    rts
    .endfor

check:
    lda #0
    sta $0400
    sta reu+2
    sta reu+8
    lda #4
    sta reu+3
    lda #8
    sta reu+7
    cpx #0
    bne high
    lda #0
    sta reu+4
    sta reu+5
    sta reu+6
    beq fetch
high:
    lda #$f8
    sta reu+4
    lda #$ff
    sta reu+5
    sta reu+6
fetch:
    lda #$91
    sta cmd
    ldy #0
compare:
    lda $0400,y
    cmp magic,x
    bne need_reu
    inx
    iny
    cpy #8
    bne compare
    rts
magic: .byte $4d,$49,$44,$36,$34,$55,$30,$32,$55,$4c,$54,$32,$30,$32,$37,$21
need_reu:
    ldy #0
    beq error
need_pal:
    ldy #40
error:
    lda $dd00
    ora #3
    sta $dd00
    lda #$14
    sta $d018
    lda #8
    sta $d016
    ldx #0
-   lda #32
    sta $0400,x
    sta $0500,x
    sta $0600,x
    sta $0700,x
    lda #1
    sta $d800,x
    sta $d900,x
    sta $da00,x
    sta $db00,x
    inx
    bne -
-   lda messages,y
    sta $0400+40*12,x
    iny
    inx
    cpx #40
    bne -
    lda #$1b
    sta $d011
-   jmp -
.enc "screen"
messages:
    .text "   load mid64.reu into a 16 mib reu.    "
    .text "      please select pal video mode.     "
.align 256
shapes: .binary "sprites.bin"
font:   .binary "font.bin"
wave:   .binary "wave.bin"
colors: .binary "colors.bin"
