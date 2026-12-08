Annexe - Documentations
=======================

## Hexdump

```
HEXDUMP(1)                              BSD General Commands Manual                             HEXDUMP(1)

NAME
     hexdump, hd — ASCII, decimal, hexadecimal, octal dump

SYNOPSIS
     hexdump [-bcCdovx] [-e format_string] [-f format_file] [-n length] [-s offset] file ...
     hd [-bcdovx] [-e format_string] [-f format_file] [-n length] [-s offset] file ...

DESCRIPTION
     The hexdump utility is a filter which displays the specified files, or the standard input, if no
     files are specified, in a user specified format.

     The options are as follows:

     -b      One-byte octal display.  Display the input offset in hexadecimal, followed by sixteen space-
             separated, three column, zero-filled, bytes of input data, in octal, per line.

     -c      One-byte character display.  Display the input offset in hexadecimal, followed by sixteen
             space-separated, three column, space-filled, characters of input data per line.

     -C      Canonical hex+ASCII display.  Display the input offset in hexadecimal, followed by sixteen
             space-separated, two column, hexadecimal bytes, followed by the same sixteen bytes in %_p
             format enclosed in ``|'' characters.

             Calling the command hd implies this option.

     -d      Two-byte decimal display.  Display the input offset in hexadecimal, followed by eight space-
             separated, five column, zero-filled, two-byte units of input data, in unsigned decimal, per
             line.

     -e format_string
             Specify a format string to be used for displaying data.

     -f format_file
             Specify a file that contains one or more newline separated format strings.  Empty lines and
             lines whose first non-blank character is a hash mark (#) are ignored.

     -n length
             Interpret only length bytes of input.

     -o      Two-byte octal display.  Display the input offset in hexadecimal, followed by eight space-
             separated, six column, zero-filled, two byte quantities of input data, in octal, per line.

     -s offset
             Skip offset bytes from the beginning of the input.  By default, offset is interpreted as a
             decimal number.  With a leading 0x or 0X, offset is interpreted as a hexadecimal number, oth‐
             erwise, with a leading 0, offset is interpreted as an octal number.  Appending the character
             b, k, or m to offset causes it to be interpreted as a multiple of 512, 1024, or 1048576, re‐

```

## Le format BMP

![bmp](img/BMP_format.png)

*Crédit*: [By Vectorization: Alhadis - Own work based on: BMPfileFormat.png by Verpies, Public Domain](https://commons.wikimedia.org/w/index.php?curid=116081704)
