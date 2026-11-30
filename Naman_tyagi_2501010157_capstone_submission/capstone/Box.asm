// Roll No: 2501730267 (K = 67)
// Row 67 -> SCREEN + 32*67 = 16384 + 2144 = 18528
// Height = 20 rows, Width = 16 * ((67 % 4) + 1) = 64 pixels (4 words)

(WAIT_KEY)
    @KBD
    D=M
    @BLACK_ON
    D;JNE

(CLEAR)
    @shade
    M=0
    @SET_ADDR
    0;JMP

(BLACK_ON)
    @shade
    M=-1

(SET_ADDR)
    @SCREEN
    D=A
    @2144
    D=D+A
    @cur_row
    M=D

    @20
    D=A
    @rows_rem
    M=D

(DRAW_LOOP)
    @rows_rem
    D=M
    @WAIT_KEY
    D;JEQ

    @shade
    D=M
    @cur_row
    A=M
    M=D
    A=A+1
    M=D
    A=A+1
    M=D
    A=A+1
    M=D

    @32
    D=A
    @cur_row
    M=D+M

    @rows_rem
    M=M-1

    @DRAW_LOOP
    0;JMP
