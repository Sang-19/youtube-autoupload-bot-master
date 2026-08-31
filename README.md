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

It will then open Chrome, log into your YouTube account (you will be signed in automatically through your Chrome profile), and upload each video with a title like `Life Changing Hindi Motivational speech Part 1`.

## ⚠️ Important notes

- **Sign in once first.** Open the Chrome you use and log into your YouTube account before running the bot, so the session is saved. If you have multiple Chrome profiles, the bot uses the profile you give it, so make sure the *YouTube account you want is signed in inside that profile*.
- **Chrome is detected automatically.** When the bot starts it looks for Chrome / Chrome Beta in the standard install locations and detects both paths for you. Just press **Enter** to accept them, or type your own if your setup is different.

  Nothing personal is hardcoded in the code, so it is safe to share.
- **Chrome is a separate browser.** The bot drives Chrome with your real profile, so make sure no upload dialog is open.
- Do not close the console window while the bot is working.

## Troubleshooting

- **`python` is not recognized** → Reinstall Python and tick *"Add Python to PATH"*.
- **Chrome not found** → The bot looks in the standard install locations (Chrome and Chrome Beta). If yours is elsewhere, type the paths manually when prompted.
- **`DevToolsActivePort file doesn't exist`** → The bot now **automatically closes Chrome** before starting its own session. If you still see this error, close Chrome manually (check Task Manager for `chrome.exe`), then run again.
- **Failed to upload** → Your logged-in session expired; open Chrome, log in to YouTube again, then rerun.
- **Selenium version issues** → `start.bat` installs the latest selenium, which is compatible with modern Chrome.