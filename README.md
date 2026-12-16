# Porch

A demo website where a student, their family and their teacher stay connected.
Built for the 2026 QHSS Winter Hackathon (theme: parent, teacher and student connection).

## Run it

Open `index.html` in any browser. No install, no server.

To serve it locally: `python3 -m http.server 8000`, then open http://localhost:8000.

## What it does

Each person gets their own home screen:
- Student: bright purple theme, daily check-in, "Talk to someone" cards, "Share something I'm proud of", and kind words from others.
- Parent: calm green theme, slightly bigger text, a summary of how their child feels and the latest from the teacher, and three big buttons.
- Teacher: compact blue theme, counts, a "Needs you today" list (stressed check-ins, unanswered questions, private messages, times to confirm) and a class list with status.

All three share the same conversation underneath.


- Pick a role: Student, Parent or Teacher.
- Each student has a "circle" with one shared conversation.
- Starters: Share something good, Ask a question, Find a time to talk.
- "Send to": Everyone, or only one person. Private messages show who can see them.
- Student daily check-in (Good, Okay, Stressed, I want to talk). The student picks who sees it.
- Say thanks, Listen (read aloud), Delete with Undo, Undo send, saved drafts.
- A "New" line marks unread messages. Filter by Good news or Questions.
- A pinned card shows the agreed time to talk.
- Reading help: bigger text, high contrast, read aloud. Dark mode follows the system.

## Features added

- Bottom tabs on every screen: Home, Messages and Profile.
- Profile: set your own name, see your circle, a check-in reminder (student), and reading settings that are saved on the device.
- My week: a 7-day row of check-in moods for the student, and for the parent (only check-ins shared with them).
- Tonight's question (parent): a new conversation starter each day, which can also be sent to the student.
- Stickers: parents and teachers can send praise like ⭐ Hard worker or 💛 Kind. Students collect them on their home screen.
- Class news (teacher): one note to every family at once.

## How the code is laid out

Everything is in `index.html`: CSS, then HTML, then one script.

- `P`: the three people. `FEEL`: check-in options. `STARTERS`, `QUICK`: button text.
- `S`: all state (`msgs`, `seen`, `drafts`, `role`). Saved to `localStorage` key `porch-v3`.
- A message: `{id, by, kind, text, at, to?, feel?, thanks[], ok[]}`.
  `kind` is `good`, `ask`, `note`, `time` or `check`. No `to` means everyone.
- `sees(m, id)`: the privacy rule for who can see a message.
- `V`: one function per screen (`welcome`, `mayaHome`, `nadiaHome`, `classlist` for the teacher, `circle`). `HOME` maps each person to their home screen that returns HTML.
- One click handler at the bottom routes every button by `data-*` attribute.

## What is mocked

- No real accounts or server. Data stays in one browser, so devices do not sync.
- Only the first student's circle opens. Jordan, Aisha and Leo are placeholders.
- The privacy rule runs in the browser, so it is not real security yet.

## Tests

`pip install playwright && playwright install chromium`, then `python3 test_porch.py`.
It runs the full flow on phone and desktop widths and checks the privacy rule.

## Screenshots

| Welcome | Student | Parent | Teacher |
|---|---|---|---|
| ![](screenshots/welcome.png) | ![](screenshots/student.png) | ![](screenshots/parent.png) | ![](screenshots/teacher.png) |
