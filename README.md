# CastMyVote

CastMyVote is a local Streamlit demonstration of an online voting workflow. It supports voter registration, webcam face capture, a demo OTP check, constituency-specific candidate selection, and simple vote-result charts.

> **Demo only:** this project is not suitable for real elections. Its OTP is shown in the UI, voter and vote data are stored as local CSV files, and face verification currently checks only whether a voter has a face-image folder.

## Features

- Register voters with ID, name, mobile number, and pincode.
- Map supported pincodes to Hyderabad constituencies.
- Capture three face images from the local webcam.
- Verify voting with a demo one-time password.
- Prevent a voter ID recorded in `votes.csv` from voting twice.
- Show constituency and candidate-wise vote charts.

## Requirements

- Python 3.10 or later
- A webcam for face capture and registration

Install the Python packages:

```bash
python -m pip install streamlit pandas matplotlib opencv-python
```

## Run locally

From the project folder, start the Streamlit app:

```bash
python -m streamlit run app.py
```

Then open the local URL printed by Streamlit (normally `http://localhost:8501`).

## How to use it

1. Go to **Voter Registration**, enter the voter details, and select **Register Voter**.
2. Enter the same voter ID and select **Capture Face**. Allow webcam access and press `Esc` to stop early if needed.
3. Go to **Vote Casting**, enter the voter ID, send and enter the displayed demo OTP, choose a candidate, and submit the vote.
4. Go to **Results** to view vote totals by constituency and candidate.

Supported pincode mappings are `500001` through `500004`; other pincodes are saved as `Unknown` and receive the `NOTA` option when voting.

## Project layout

| File or folder | Purpose |
| --- | --- |
| `app.py` | Streamlit entry point and navigation |
| `register.py` | Voter registration and CSV persistence |
| `vote.py` | Face/OTP checks and vote recording |
| `face_auth.py` | Webcam face-image capture and current folder-based verification |
| `otp_auth.py` | Demo OTP generation and validation |
| `results.py` | Matplotlib vote-result visualizations |
| `voters.csv` | Local voter records |
| `votes.csv` | Local vote records |
| `faces/` | Captured face images, organized by voter ID |

## Important limitations

- No real biometric identity matching is implemented.
- No SMS or email provider sends the OTP.
- CSV data is unencrypted and can be changed manually.
- There is no authentication, audit trail, secure database, or election-grade cryptography.

Do not use this code to collect real voter data or to conduct an election without substantial security, privacy, legal, and accessibility work.
