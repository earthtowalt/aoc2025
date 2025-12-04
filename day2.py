with open('day2.txt', 'r') as f:
    pairs = f.read().strip().split(',')
    pairs = [(pair.split('-')[0], pair.split('-')[1]) for pair in pairs]

bad = 0
for pair in pairs:
    for i in range(int(pair[0]), int(pair[1]) + 1):
        n_str = str(i)

        l = len(n_str)

        for chunk_size in range(1, int(l / 2) + 1):
            if (l % chunk_size != 0): continue
            
            # print('checking: ', i, chunk_size)

            first = n_str[:chunk_size]
            checks = [n_str[offset*chunk_size:(offset + 1) * chunk_size] for offset in range(1, int(l / chunk_size))]
            # print(first, checks)

            ok = True
            for check in checks:
                # print('bad: ', i)
                if first != check:
                    ok = False
                    break

            if ok: bad += i

print(bad)
