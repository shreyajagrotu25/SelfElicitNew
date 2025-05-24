import os
import json
from tqdm import tqdm
from collections import defaultdict

folder = "./data/database/"


def list_subdir(path):
    return list(filter(lambda f: os.path.isdir(os.path.join(path, f)), os.listdir(path)))


if __name__ == '__main__':
    table = defaultdict(list)

    for name in list_subdir(folder):
        for subdir in tqdm(list_subdir(os.path.join(folder, name))):

            for file in os.listdir(os.path.join(folder, name, subdir)):
                with open(os.path.join(folder, name, subdir, file), "r", encoding='utf-8') as fp:
                    for i, line in enumerate(fp.readlines()):
                        line = json.loads(line)
                        title = line['title'].lower()
                        text = line['text']
                        if len(text) <= 0:
                            continue

                        table[title].append((name, subdir, file, i))

    table = dict(table)
    print(len(table))

    with open("./data/database/index.json", 'w', encoding='utf-8') as fp:
        json.dump(table, fp, ensure_ascii=False)
