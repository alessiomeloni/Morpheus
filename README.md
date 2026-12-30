# Morpheus

> A chatbot from 2018. Years before ChatGPT, and much ruder.

Morpheus lived in Telegram groups. You said his name and he answered. He learned from a text file and from the people who talked to him, and the people who talked to him were not polite.

Say "ciao" and he can answer with an insult in Neapolitan. This is not a bug. It is his education.

## Try it

Put your bot token and your Telegram ID in `morpheus.py`.

```sh
uv run --no-project --python 3.8 --with-requirements requirements.txt morpheus.py
```

His memory is in `MpDb.sqlite3`, in Italian and with bad words.

## What changed since then

- The code: nothing. `requirements.txt` asks for ChatterBot 0.8.7 and Python 3.8, because Morpheus does not like modern things.

The first commit is the code as I wrote it, without keys and personal data. The second commit is the small push that it needed to start again.

## Vintage code, handle with care

I wrote this in 2018, when I was a kid with a lot of enthusiasm and very little experience.
No AI, no autocomplete that thinks for you: only me, a search engine and too many `print()`.

It is not perfect. There are strange names, brave decisions and comments that I would not write today.
But every line was typed by hand, and today almost nobody does that anymore.
So I keep it like an old vinyl record: it crackles a bit, and that is why it is beautiful.
