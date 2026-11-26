
// Nand2Tetris Capstone - Part C
// K = 55
// Starting row = 55
// Height = 20 rows
// Width = 64 pixels (4 words per row)

(START)
    @KBD
    D=M
    @DRAW
    D;JNE
    @CLEAR
    0;JMP

// Draw black box
(DRAW)
    @18144
    D=A
    @ptr
    M=D
    @20
    D=A
    @rows
    M=D

(DRAW_ROW)
    @4
    D=A
    @cols
    M=D

(DRAW_WORD)
    @ptr
    A=M
    M=-1

    @ptr
    M=M+1

    @cols
    MD=M-1
    @DRAW_WORD
    D;JGT

    @28
    D=A
    @ptr
    M=D+M

    @rows
    MD=M-1
    @DRAW_ROW
    D;JGT

    @START
    0;JMP

// Clear box
(CLEAR)
    @18144
    D=A
    @ptr
    M=D
    @20
    D=A
    @rows
    M=D

(CLEAR_ROW)
    @4
    D=A
    @cols
    M=D

(CLEAR_WORD)
    @ptr
    A=M
    M=0

    @ptr
    M=M+1

    @cols
    MD=M-1
    @CLEAR_WORD
    D;JGT

    @28
    D=A
    @ptr
    M=D+M

    @rows
    MD=M-1
    @CLEAR_ROW
    D;JGT

    @START
    0;JMP
