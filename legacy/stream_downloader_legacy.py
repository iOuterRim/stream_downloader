import subprocess
import argparse
import sys
import time # Import the time module for timing operations

def download_stream(input_url: str, output_file: str):
    """
    Executes the ffmpeg command to download an M3U8 stream and copy the video codec.

    Args:
        input_url (str): The URL of the M3U8 playlist to download.
        output_file (str): The desired name for the output MP4 file.
    """
    print(f"\n--- Starting download process ---")
    print(f"Input URL: {input_url}")
    print(f"Output File: {output_file}")

    # 1. Construct the ffmpeg command as a list of arguments
    command = [
        "ffmpeg",
        "-i", input_url,         # Specify the input stream (M3U8 link)
        "-codec", "copy",        # Tell ffmpeg to copy the streams without re-encoding
        output_file              # Specify the output file name
    ]

    start_time = time.time() # Record the start time for tracking duration

    try:
        print("🚀 Running FFmpeg command... This may take a long time.")
        
        # 2. Execute the command
        result = subprocess.run(
            command, 
            check=True,                  # Raise an error if the command fails
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE,
            text=True
        )

        end_time = time.time()
        duration = end_time - start_time
        
        print("\n✅ FFmpeg executed successfully!")
        print(f"⏱️ Download completed in: {duration:.2f} seconds.")


    except FileNotFoundError:
        print("\n❌ ERROR: 'ffmpeg' command not found.", file=sys.stderr)
        print("Please ensure that ffmpeg is installed and accessible in your system's PATH.", file=sys.stderr)
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print("\n❌ ERROR: FFmpeg failed to execute.", file=sys.stderr)
        print("Command failed with exit code:", e.returncode, file=sys.stderr)
        # Print the error output from ffmpeg for detailed debugging
        print("\n--- FFmpeg Error Output ---", file=sys.stderr)
        print(e.stderr, file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    """Main function to handle command-line argument parsing."""
    parser = argparse.ArgumentParser(
        description="Download an M3U8 stream using ffmpeg and copy the codec.",
        formatter_class=argparse.RawTextHelpFormatter
    )

    # Define required positional arguments
    parser.add_argument(
        "input_url", 
        type=str, 
        help="The URL of the M3U8 playlist to download (e.g., http://example.com/chunklist.m3u8)"
    )
    parser.add_argument(
        "output_file", 
        type=str, 
        help="The desired name for the output MP4 file (e.g., video.mp4)"
    )

    args = parser.parse_args()

    # Call the core function with the parsed arguments
    download_stream(args.input_url, args.output_file)


if __name__ == "__main__":
    main()
