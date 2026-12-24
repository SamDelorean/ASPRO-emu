# ROM and bootstrap

This chapter is for those who write or test software for the Pro. You do not need it to write.

## Changing the ROM file

`File > Open Pro ROM...` copies a file as `firmware.bin` into the folder of ASPRO, over the one that was
there. Close ASPRO and open it again to use it.

::: note
This menu only checks the size. If the file is not the original 2.1.2, ASPRO will not
start the next time. Put the correct `firmware.bin` back in the folder.
:::

## Starting from bootstrap

The processor of the Pro can start in another way: it receives a small program, runs it in its
own memory and does not use the firmware.

1. Choose `File > Open bootstrap payload...` and your program, of 1 to 192 bytes. No program is included.
2. The Pro restarts and runs it.
3. To return to the firmware, choose `File > Normal boot`.

![A test program that writes two words on the screen](img/boot-ok.png)

ASPRO keeps a copy as `payload0_pro.bin`, and only uses it when you open it.
