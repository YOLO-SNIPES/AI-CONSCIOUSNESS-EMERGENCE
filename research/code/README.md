# Word-pop blank slate

Generic renderer for the word-pop video type: big centered words timed to speech, current word highlighted, optional dimmed background art with slow zoom.

## Inputs
- audio file
- timings JSON: `[{"word":"HELLO","start":0.0,"end":0.4}]`
- optional background image

## Run
```bash
python3 wordpop.py audio.m4a timings.json --background cover.jpg -o out.mp4
```

## Options
`--width --height --fps --font --font-size --words-per-page --dim --zoom --current --spoken --upcoming`

No album, artist, track, or old project content is baked in.
