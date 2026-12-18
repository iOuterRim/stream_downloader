# 🎬 Stream Downloader using Python & FFmpeg

The Python script **stream_downloader.py** automates the process of downloading video streams from M3U8 playlists using the powerful external tool, **FFmpeg**. It is designed to efficiently fetch stream segments and copy the video codec without unnecessary re-encoding, saving time and disk space. **stream_downloader_stats.py** is an enhanced version to **stream_downloader.py** showing stats during stream download.

## ✨ Features

*   **Automation:** Seamlessly execute complex FFmpeg commands via a simple Python script.
*   **Codec Copy:** Utilizes the `-codec copy` flag to preserve the original video quality and format.
*   **Robust Error Handling:** Includes error checking to notify you if the command fails or if `ffmpeg` is missing.
*   **Command-Line Interface:** Uses `argparse` for clean, user-friendly parameter handling.

## 🛠️ Prerequisites

Before running this script, you must have **FFmpeg** installed and accessible in your system's PATH.

### Installing FFmpeg:

*   **Linux (Debian/Ubuntu):**
    ```bash
    sudo apt update && sudo apt install ffmpeg
    ```
*   **Linux (Fedora/RHEL):**
    ```bash
    sudo dnf install ffmpeg
    ```
*   **macOS (using Homebrew):**
    ```bash
    brew install ffmpeg
    ```
*   **Windows:** Download the official binaries and ensure the location of `ffmpeg.exe` is added to your system's Environment Variables PATH.

## 🚀 Usage

The script requires exactly two positional arguments: the input M3U8 URL and the desired output filename.

### Command Syntax

```bash
python stream_downloader.py <INPUT_URL> <OUTPUT_FILE>
```
stream_downloader_stats.py additionally shows stats during download
```bash
python stream_downloader_stats.py <INPUT_URL> <OUTPUT_FILE>
```

### Parameters

| Parameter | Type | Description | Example Value |
| :--- | :--- | :--- | :--- |
| `input_url` | String | The full URL to the M3U8 playlist file you wish to download. | `"http://example.com/chunklist.m3u8"` |
| `output_file` | String | The desired name for the resulting output MP4 file. | `"my_download.mp4"` |

### Example Execution

To download a stream and save it as `movie.mp4`:

```bash
python stream_downloader.py "http://example.com/chunklist.m3u8" movie.mp4
```
or
```bash
python stream_downloader_stats.py "http://example.com/chunklist.m3u8" movie.mp4
```

## ⚙️ How It Works (The FFmpeg Command)

The script constructs the following command internally:

```bash
ffmpeg -i "INPUT_URL" -codec copy "OUTPUT_FILE"
```

This tells FFmpeg to read the stream from the input URL and simply copy the existing video and audio streams into the specified output file without performing any computationally expensive re-encoding.

## 📄 License

This project is licensed under the [MIT License](LICENSE).
