import sys

import bitutil as bu
import ep42
import stdio
from GF2 import Field, one


def main():
    mode = sys.argv[1]

    # produce an encoding with given error frequency
    if mode == "-e":
        s = stdio.readAll()
        f = float(sys.argv[2])
        C_TILDE = ep42.encode_with_errors(s, f)
        b = bu.mat2bits(C_TILDE)
        s = ["0" if x == 0 else "1" for x in b]
        s = "".join(s)
        print(s)

    # decode a bitstring; corrects at most
    # one error per code word (which have length 7)
    if mode == "-d":
        s = stdio.readAll()
        b: list[Field] = [0 if x == "0" else one for x in s]
        C_TILDE = bu.bits2mat(b, 7)
        stdio.write(ep42.decode(C_TILDE))  # doesn't add end of line

    # decode a bitstring without any correction
    if mode == "-p":
        s = stdio.readAll()
        b: list[Field] = [0 if x == "0" else one for x in s]
        C_TILDE = bu.bits2mat(b, 7)
        stdio.write(ep42.decode_plain(C_TILDE))  # doesn't add end of line

    # given two bitstrings of the same length (one per line),
    # computes how many bits differ
    if mode == "-c":
        l0 = stdio.readLine()
        l1 = stdio.readLine()
        stdio.write("Number of different bits: ")
        print(sum(1 for x, y in zip(l0, l1) if x != y))


if __name__ == "__main__":
    main()
