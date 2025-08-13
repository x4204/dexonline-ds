import csv
import pprint

from collections import defaultdict

MAX_LEN = 32
BLANK = '_'


def sgpl(value):
    sg, pl = value.split(',')

    assert len(sg) < MAX_LEN
    assert len(pl) < MAX_LEN
    assert BLANK not in sg
    assert BLANK not in pl

    return sg, pl


def word_diff(sg, pl):
    sg = sg.ljust(len(pl), BLANK)
    pl = pl.ljust(len(sg), BLANK)

    sg = sg.rjust(MAX_LEN, BLANK)
    pl = pl.rjust(MAX_LEN, BLANK)

    fw = [BLANK] * MAX_LEN
    bw = [BLANK] * MAX_LEN
    for i, (a, b) in enumerate(zip(sg, pl)):
        if a != b:
            fw[i] = b
            bw[i] = a

    return ''.join(fw), ''.join(bw)


def prefix_len(value, c=BLANK):
    plen = 0

    for x in value:
        if x != c:
            break
        plen += 1

    return plen


def main():
    patterns = defaultdict(list)

    mpl = MAX_LEN
    with open('export.csv') as file:
        for row in csv.DictReader(file):
            sg, pl = sgpl(row['inflection_forms'])
            if sg == pl:
                continue

            fw, bw = word_diff(sg, pl)
            patterns[(bw, fw)].append((sg, pl))
            mpl = min(mpl, prefix_len(bw), prefix_len(fw))

    patterns = list(patterns.items())
    patterns.sort(key=lambda x: len(x[1]), reverse=True)
    patterns = dict(patterns)

    for (bw, fw), words in patterns.items():
        print('-' * 50)
        print(f'{bw[mpl:]!r} -> {fw[mpl:]!r} :: {len(words)}')
        for sg, pl in words:
            print(f'{sg!r} -> {pl!r}')
        print()


if __name__ == '__main__':
    main()
