# Download

Download wikipedia database from

- enwiki: https://dumps.wikimedia.org/enwiki/20240601/ (22GB)
- zhwiki: https://dumps.wikimedia.org/zhwiki/20240620/ (2.9GB)

# Preprocessing

1. See https://github.com/attardi/wikiextractor

2. Move the output into this folder. The directory tree should look like:

```
- data
  - database
    - preprocess_index.py
    - README.md
    - enwiki (your wiki directory)
      - AA
      - AB
      ...
```

3. Run `preprocess_index.py` to generate indices.
