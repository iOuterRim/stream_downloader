import subprocess
import sys
import time

def download_stream(stream_url: str, output_file: str = "file.mp4") -> int:
    """
    Executes the ffmpeg command and monitors its stderr stream in real-time 
    to display progress directly to the console.
    """
    cmd = [
        "ffmpeg",
        "-i",
        stream_url,
        "-loglevel",
        "error",         # Suppress normal ffmpeg messages
        "-stats",         # Crucial: request statistics output
        "-codec",
        "copy",
        output_file,
    ]

    print("="*50)
    print(f"🚀 Starting Real-Time Download for: {stream_url}")
    print("="*50)


    process = None
    buffer = []
    start_time = time.time()

    try:
        # Start the ffmpeg process
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE, # We capture stderr for monitoring
            text=True,              # Read as text (easier parsing)
            bufsize=1               # Read byte by byte or small chunks
        )

        print("⏳ Monitoring stream stats...")
        
        while process.poll() is None:
            # Read a line from stderr
            line = process.stderr.readline()
            
            if not line:
                continue  # Wait for more data if the pipe is empty
            
            # Process the received line
            line = line.strip()
            if line:
                # Overwrite the current console line for live progress using \r
                # We print a fixed-width string to ensure the line is completely overwritten
                print(f"\r{line:<100}", end="", flush=True)

    except KeyboardInterrupt:
        print("\n\n🛑 Download interrupted by user (Ctrl+C). Terminating ffmpeg...")
        process.terminate()
        process.wait()
        return 1 # Return failure code
    except FileNotFoundError:
        print("\n❌ FATAL ERROR: 'ffmpeg' command not found.", file=sys.stderr)
        print("Please ensure that ffmpeg is installed and accessible in your system's PATH.", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"\n❌ An unexpected error occurred during monitoring: {e}", file=sys.stderr)
        if process and process.poll() is None:
             process.terminate()
        return 1


    # --- Final Output ---
    end_time = time.time()
    duration = end_time - start_time

    # Print a final newline after the process finishes to ensure subsequent output appears correctly
    print("\n" + "="*50)
    print("✅ Real-Time Download Completed!")
    print(f"⏱️ Total execution time: {duration:.2f} seconds.")
    print("="*50)

    return process.wait()


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python stream_downloader_stats.py <stream_url> <output_file>")
        print("\nExample: python script_name.py https://.../manifest.m3u8 output.mp4")
        sys.exit(1)

    url = sys.argv[1]
    out = sys.argv[2]
    
    # Run the download function
    exit_code = download_stream(url, out)
    sys.exit(exit_code)
