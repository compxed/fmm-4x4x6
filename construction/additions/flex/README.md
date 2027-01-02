# Flex output decoder

The [96-addition decoder](decoder96.json) and the [120-addition reference](decoder120.json) compute the same integer output map for the 48 ordered products in [these factors](factors.json). The files contain just the output stage. The input transformations, final normalization and any work to encode or correct data are separate. The two decoders therefore stay outside the MMC indexes for complete multiplication schedules.

| Decoder | Additions or subtractions | References with absolute weight above one |
|---|---:|---:|
| [Short](decoder96.json) | 96 | 35 |
| [Reference](decoder120.json) | 120 | 52 |

Number the 48 products from zero. Evaluate `w_fresh` in order and append each result to the available slots. Evaluate `w` to obtain the 16 **row-major** outputs. Each result is eight times the output specified by the dense factorization. The dense file uses column-major W coordinates, as in the main catalogue.

The short decoder uses integer weights of absolute value 1, 2 or 4. The [independent verifier](../check.py) checks the dense identity and compares each expanded output from both decoders to eight times the corresponding column of the dense W matrix. Equality over the integers also gives equality modulo 2³². In a wrapping implementation the code that recovers the final value must handle the scale and the range of the accumulated result. Eight has no inverse modulo 2³².
