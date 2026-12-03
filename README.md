# its_tiiime
Ready for the holiday spirit? It's tiiiiIIIIIMMMEeeee! Get in the mood with soundbites of your favorite Christmas artist.

### Installation
After cloning the repository or downloading the latest relase, navigate to the project directory and install the required dependencies:
```bash
python3 -m pip install -r requirements.txt
```

### Usage
```bash
python3 its_tiiiime.py
```

Enter your desired minimum and maximum delays in seconds. Press Ctrl+C to quit.

### Optional Arguments
| Argument | Description |
| --- | --- |
| `-h`, `--help` | Show help message |
| `-q`, `--quiet` | Suppress playback messages |
| `--min` | Set minimum delay in seconds |
| `--max` | Set maximum delay in seconds |
| `-d`, `--dir` | Use a custom directory containing MP3 files |

Example:
```bash
python3 its_tiiiime.py --min 10 --max 180 -q -d "./path_to_custom_sounds"
```
All arguments are optional and can be used independently.

###### (accepting pull requests for more soundbites if you have/find them)
