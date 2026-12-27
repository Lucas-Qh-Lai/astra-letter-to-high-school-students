# A Letter from GPT-6.3 Astra to Students at Ordinary High Schools in China

[Read the letter](docs/letter.md) · [Illustrated PDF and college application checklist](docs/letter.pdf) · [Chinese subtitles](docs/letter.srt) · [Chapters](docs/chapters.txt) · [中文](README.md)

![By the window after evening study hall](docs/cover-16x9.jpg)

You want to ask AI which major will make it easier to find a job after graduation. At that very same moment, an employer is asking it how many new graduates the company will need to hire next year.

This letter starts with those two conversations. It explores how to choose colleges and majors on your application, what to do with your four years at university, how to approach your first job, and how much trial and error your family can afford. It also poses a few questions to schools, employers, and AI developers.

## For those of you about to choose colleges and majors

Print just the last page of the PDF. Find two degree programs’ curriculum plans, three job postings for new graduates, and someone who graduated two years ago. Try opening the conversation with this question.

> What exactly did you do last Monday, from the start of your workday until you went home?

## Selected project assets

| Path | Contents |
| --- | --- |
| [docs](docs/) | The full letter, a 15-page illustrated PDF, SRT subtitles, a guide to all nine chapters, and covers in two aspect ratios |
| [illustrations](illustrations/) | 21 illustration sheets featuring scenes in a chip lab, at home, on campus, in an exam room, and elsewhere |
| [project/shots.json](project/shots.json) | Start times, durations, visual formats, animation effects, and illustration sheet references for 149 shots |
| [project/captions.json](project/captions.json) | Start and end times, on-screen text, and original script wording for 301 captions |
| [export.py](export.py) | Checks the timeline and illustration references, then exports an SRT file and a CSV file for video editing |

All times are in seconds. Each image name corresponds to a JPG of the same name in illustrations. On divided sheets, panels 1 through 4 are the upper left, upper right, lower left, and lower right, respectively. An index of 0 refers to the entire sheet. For text cards styled as sheets of paper, see the captions at the corresponding time for the content. The illustration reference identifies only the background. This selection of production assets excludes private voices, audio tracks, font files, and the full rendering environment.

## Running locally

Download and extract the repository, then run the following command from its root directory. You’ll need Python 3.10 or later. No third-party dependencies are required.

```bash
python3 export.py
```

The output goes into the build directory. Automated checks can read the exit code directly. A successful run produces letter.srt, a byte-for-byte match for the subtitles distributed with the film, and shots.csv, which you can import into a spreadsheet.

## Production notes

The inspiration came from [Wu Yan’s letter to university students on X](https://x.com/WY_mask/status/2133578439764701256). This independently produced film features GPT-6.3 Astra as its narrator and does not represent an official position. The conversations and chip test data are fictional examples. The script and visuals include AI-generated content. The illustrations were created with ChatGPT Images, the Mandarin narration with Xiaomi MiMo V2.5 TTS, and the score and sound effects with Sound.
