# MURSHID AI Community Edition

Find a passage in English or Hindi notes and check the exact line it came from. This standalone prototype is designed for classrooms and small teams with intermittent internet access. The fictional workshop notes let you try it offline.

## Try it in a minute

Download and extract the repository ZIP. Open a terminal in the folder containing `murshid.py`. Use Python 3.10 or newer. On Windows you can replace `python` with `py -3`.

```sh
python murshid.py "editing workshop"
python murshid.py "कैमरा"
python -m unittest -v
```

The first result for the English query should be

```text
[workshop.md:2] The editing workshop starts at 10 AM in Room 2.
```

## Search your notes

```sh
python murshid.py "project timeline" --notes "../my-notes"
```

Keep private notes outside this repository. Search reads UTF-8 .md and .txt files directly inside the selected folder, skipping symbolic links and subfolders. It returns up to five lines ranked by distinct matching words. Ties follow filename and line order. Search uses exact words and does not translate or infer synonyms.

## Optional AI draft

If you run Ollama with a locally installed model, replace MODEL_NAME with its name.

```sh
python murshid.py "When is the editing workshop?" --model MODEL_NAME
```

Only this option sends the question and up to five excerpts (1,200 characters each) to the service on 127.0.0.1 port 11434. Use a trusted local model and check its data settings. Verify generated claims and citations against the printed lines. The tests simulate the model response. Offline search needs no model, key or Python packages.

## Development

This edition contains the note search tool and optional summary client. The private platform, user records and credentials are excluded. Useful next steps include better Hindi word matching and a small bilingual evaluation set. For bug reports, include the Python version, command and a fictional example that reproduces the issue.
