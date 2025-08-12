# Speech to Text Model

This project is a simple Speech to Text application implemented in Python. It converts spoken audio into written text using speech recognition techniques.

## Features
- Converts speech from microphone input to text
- Easy to use and extend
- Outputs recognized text to the console or a file

## Requirements
- Python 3.7+
- Required Python packages (install with pip):
  - speechrecognition
  - pyaudio (for microphone input)

## Installation
1. Clone this repository or download the source code.
2. Install the required packages:
   ```powershell
   pip install SpeechRecognition pyaudio
   ```

## Usage
1. Run the main script:
   ```powershell
   python main.py
   ```
2. Follow the prompts to speak into your microphone.
3. The recognized text will be displayed in the console.
4. To terminate the program, simply say "close the program" (or the designated termination word) during speech input.

## Files
- `main.py`: Main script for running the speech to text model.
- `content.txt`: Output or sample text file (if used).

## Notes
- Make sure your microphone is connected and working.
- For troubleshooting pyaudio installation, refer to [PyAudio documentation](https://people.csail.mit.edu/hubert/pyaudio/).

## License
This project is licensed under the MIT License.
