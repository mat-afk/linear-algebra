# E42 — Hamming error-correcting codes

## Problem

Implement text encoding, noisy transmission, error correction, and decoding over $\mathrm{GF}(2)$ using the $[7,4]$ Hamming code. The implementation must convert text to bits, encode four-bit messages as seven-bit codewords, inject random errors, identify an error from its syndrome, and compare decoding with and without correction. The code corrects at most one error per seven-bit codeword.

## Solution

The generator matrix $G$ encodes a block of message bits $P$ as $C=GP$. Random noise produces the received matrix $\widetilde{C}=C+E$.

For decoding, the parity-check matrix $H$ computes the syndrome $S=H\widetilde{C}$. Since valid codewords satisfy $HC=0$, the syndrome depends only on the error. Each nonzero syndrome column is matched against the columns of $H$; a match identifies the erroneous bit and produces a unit error vector. Adding the estimated error matrix to $\widetilde{C}$ over $\mathrm{GF}(2)$ corrects the received words. Finally, the recovery matrix $R$ extracts the four original data bits from each corrected codeword, and the bit stream is converted back to text.

## Files

- [ep42.py](ep42.py): generator, parity-check, recovery, correction, and decoding routines.
- [test_client.py](test_client.py): command-line encoder, decoder, and bit-comparison client.
- [cmd.sh](cmd.sh): end-to-end demonstrations on the supplied text files. Run it from this directory with `bash cmd.sh`.
