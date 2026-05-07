# LLM Proxy Detection

A machine learning-based system to detect and sanitize suspicious prompts sent through LLM proxies. This project combines heuristic analysis and ML models to identify potentially malicious or unwanted requests.

## Features

- **Heuristic Scoring**: Pattern-based detection of suspicious prompts
- **Machine Learning Analysis**: Trained ML models for proxy detection
- **Prompt Sanitization**: Automatic cleaning of flagged prompts before sending to LLM
- **Web Interface**: User-friendly Flask web application for testing
- **Logging**: Comprehensive event logging with timestamp tracking
- **Fake LLM Server**: Integration with mock LLM backend for testing

## Project Structure

```
├── app.py                 # Main Flask application
├── fake_llm.py           # Mock LLM server
├── requirements.txt      # Python dependencies
├── models/
│   └── train.py         # ML model training script
├── proxy/
│   ├── config.py        # Configuration and ML model loading
│   ├── detector.py      # Detection logic and heuristic scoring
│   └── sanitizer.py     # Prompt sanitization utilities
├── rules/
│   └── patterns.json    # Detection patterns and rules
├── static/
│   └── style.css        # Web interface styling
├── templates/
│   └── index.html       # Web interface template
└── logs/                # Event logs directory
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/priyanshisinghi/llm-proxy-detection.git
cd llm-proxy-detection
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/Scripts/activate  # On Windows
# or
source venv/bin/activate      # On macOS/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Start the Application

1. Start the fake LLM server (in one terminal):
```bash
python fake_llm.py
```

2. Start the main Flask application (in another terminal):
```bash
python app.py
```

3. Open your browser and navigate to `http://localhost:5000`

### API Endpoint

**POST /analyze**
- Accepts a prompt via form data
- Returns detection scores and analysis results
- Automatically sanitizes flagged prompts

## Configuration

Edit `proxy/config.py` to adjust:
- ML model paths
- Scoring thresholds
- Detection parameters

Update `rules/patterns.json` to modify detection patterns and heuristics.

## Components

### Detector (`proxy/detector.py`)
- Heuristic scoring based on pattern matching
- Returns scores 0-100

### Sanitizer (`proxy/sanitizer.py`)
- Removes or modifies suspicious content
- Applied to flagged prompts only

### ML Model (`models/train.py`)
- Trains machine learning models for proxy detection
- Provides ML-based scoring complementary to heuristics

### Fake LLM (`fake_llm.py`)
- Mock LLM server for testing
- Echoes back sanitized prompts with metadata

## Scoring System

The final detection score is calculated as:
```
Final Score = (0.6 × Heuristic Score) + (0.4 × ML Score)
```

Prompts with scores ≥ 60 are flagged and sanitized.

## Logging

All analyzed prompts are logged to the `logs/` directory with:
- Timestamp
- Original prompt
- Sanitized version
- All scoring metrics
- Detection results

## Dependencies

- Flask: Web framework
- scikit-learn: Machine learning models
- requests: HTTP client
- joblib: Model serialization

## License

MIT License

## Author

Priyansshi Singhi
