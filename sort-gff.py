#! /usr/bin/env python
import sys
import argparse


def main():
    p = argparse.ArgumentParser()
    p.add_argument('gff')
    p.add_argument('-o', '--output', required=True)
    args = p.parse_args()

    xx = []
    for line in open(args.gff):
        if line.startswith('##FASTA'):
            break

        if not line.startswith('#'):
            try:
                chr, _, _, pos, _ = line.split('\t', 4)
            except:
                print('XXX', line)
                continue
            pos = int(pos)
            xx.append((chr, pos, line))

    xx.sort()

    with open(args.output, 'wt') as fp:
        for (_, _, line) in xx:
            fp.write(line)


if __name__ == '__main__':
    sys.exit(main())
