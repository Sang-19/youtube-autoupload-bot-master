# YouTube Auto Upload Bot

A Python + Selenium script that automatically uploads videos to YouTube Studio. You can spam the same video multiple times or upload a batch of videos with sequential titles.

## What you need before running

- **Windows** (the script uses Windows paths)
- **Google Chrome or Google Chrome Beta** installed (the bot finds them automatically)
- **Python 3.8+** installed and added to PATH
- Your videos in the `videos` folder

## Getting started

### Step 1 — Prepare your videos

Drop one or more videos inside the **`videos`** folder — any video file works (`.mp4`, `.mov`, `.mkv`, `.webm`, etc.):

```
videos/
├── my speech.mp4
├── awesome clip.mov
└── ...
```

No need to rename them. When the bot starts it **automatically renames** every video in the folder to `vid1.mp4`, `vid2.mp4`, `vid3.mp4`, ... in alphabetical order and tells you what it changed.

### Step 2 — Run the bot

The easiest way is to double-click **`start.bat`**.

> ⚠️ It opens a **Windows admin prompt (UAC)** — click **Yes**. This lets the bot close any running Chrome before starting its own session, which prevents conflicts.

It will do everything automatically:

1. Creates a Python virtual environment (`venv`) — only the first time
2. Installs `selenium` inside the virtual environment
3. Runs the bot

> If you prefer to run it manually:
>
> ```bash
> python -m venv venv
> venv\Scripts\activate
> pip install selenium
> python main.py
> ```

## Using the bot

When the script starts you get two options:

| Option | What it does |
|--------|--------------|
| **1** | Upload the same video N times (good for "spam" uploads) |
| **2** | Upload multiple videos one by one (`vid1.mp4`, `vid2.mp4`) |

After choosing, the script asks for:

- The name of the video to upload (mode 1)
- How many times / how many videos to upload
- The base title (default: `Life Changing Hindi Motivational speech Part`)
- The starting part number
- The starting video number

Before all that, it asks **which Chrome profile to use**:

| Choice | What it does |
|--------|--------------|
| **profile number** | Uses one of your existing Chrome profiles (e.g. the one signed into YouTube) |
| **`n`** (recommended) | Creates a brand-new, isolated profile (`bot_profile` folder) just for the bot — it can never conflict with your normal Chrome |

If you pick `n`, the first time it opens, log into YouTube inside that browser window once — the login is saved for future runs.

It will then open Chrome and upload each video with a title like `Life Changing Hindi Motivational speech Part 1`.

## ⚠️ Important notes

- **Chrome is closed automatically** before each upload session so the profile isn't locked. Any Chrome windows you have open will be closed by the bot.
- **Sign in once.** If you use your own profile, log into YouTube in that Chrome profile first. If you use the bot profile (`n`), log in the first time the bot opens it.
- **Chrome is detected automatically.** When the bot starts it looks for Chrome / Chrome Beta in the standard install locations and detects the path for you. Just press **Enter** to accept it, or type your own if your setup is different.

  Nothing personal is hardcoded in the code, so it is safe to share.
- Do not close the console window while the bot is working.

## Troubleshooting

- **`python` is not recognized** → Reinstall Python and tick *"Add Python to PATH"*.
- **Chrome not found** → The bot looks in the standard install locations (Chrome and Chrome Beta). If yours is elsewhere, type the paths manually when prompted.
- **`DevToolsActivePort file doesn't exist`** → The bot closes Chrome automatically (needs the admin prompt), and if the chosen profile still fails it **automatically retries with a fresh isolated profile**. If it still fails, close Chrome in Task Manager and rerun `start.bat` (confirm the Yes on the admin prompt).
- **Failed to upload** → Your logged-in session expired; open Chrome, log in to YouTube again, then rerun.
- **Selenium version issues** → `start.bat` installs the latest selenium, which is compatible with modern Chrome.