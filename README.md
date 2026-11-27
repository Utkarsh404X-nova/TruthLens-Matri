# TruthLens Matrix — Prototype 1

A small Flask website prototype with a dark futuristic interface, PDF/image upload, SHA-256 fingerprint matching, result screen, and downloadable text result.

## Run locally

1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Open the terminal in this folder.
4. Create and activate a virtual environment (optional but recommended):

   Windows:
   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```

5. Install requirements:
   ```powershell
   pip install -r requirements.txt
   ```

6. Start the website:
   ```powershell
   python app.py
   ```

7. Open the local address shown in the terminal (usually http://127.0.0.1:5000).

## Add your two known suspicious demonstration files

This first version identifies exact files by their SHA-256 fingerprint. It does not detect all AI-generated or manipulated content.

To calculate a file's SHA-256 hash in PowerShell:
```powershell
Get-FileHash "C:\path\to\your-file.pdf" -Algorithm SHA256
```

Copy the `Hash` value into `SAMPLE_HASHES` in `app.py`, like this:
```python
SAMPLE_HASHES = {
    "paste_the_64_character_hash_here": "Known suspicious demonstration sample",
    "paste_the_second_64_character_hash_here": "Known suspicious demonstration sample",
}
```

Save `app.py` and restart the Flask server.

## Important limitation

Files matching the configured hashes are labelled as known suspicious demonstration samples. Other files are labelled "No Known Warning in Demo Dataset" — not "verified real". The 97/100 value is a demo screening score, not a scientifically measured probability of authenticity. The app currently does not inspect image pixels, PDF content, AI-generation traces, or video.

## Supported files

PDF, PNG, JPG, JPEG, WEBP. Maximum upload size: 15 MB.
