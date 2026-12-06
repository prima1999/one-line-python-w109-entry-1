"""Write the one-line Python entry that the judge will read."""

import os

ENTRY = "p='530070000600195000098000060800060003400803001700020006060000280000419005000080079';s=lambda b:b if'0'not in b else next((r for d in'123456789'if all(b[j]!=d for j in range(81)if j//9==(i:=b.index('0'))//9 or j%9==i%9 or(j//27,j%9//3)==(i//27,i%9//3))for r in[s(b[:i]+d+b[i+1:])]if r),None);print('\\n'.join(s(p)[r:r+9]for r in range(0,81,9))) # your puzzle here"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
