
# Audiveris API

A simple Flask API that takes PDF sheet music, converts it to MusicXML using Audiveris, and returns the result.

## Usage

1. Deploy to a service like Railway, Render, or your own VPS.
2. Send a `POST` request with a PDF file to `/convert`.
3. Get back a `.musicxml` file.

## Requirements

- Java 11+
- Python 3
