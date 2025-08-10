# Stock Data Analysis

This project provides a client for interacting with the SmartAPI to fetch stock data.

## Getting Started

### Prerequisites

* Python 3.7+
* Pip

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/stockdata_analysis.git
   cd stockdata_analysis
   ```

2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Before running the application, you need to set the following environment variables:

* `SMARTAPI_API_KEY`: Your SmartAPI API key.
* `SMARTAPI_USERNAME`: Your SmartAPI username.
* `SMARTAPI_PASSWORD`: Your SmartAPI password.
* `SMARTAPI_TOTP_TOKEN`: Your SmartAPI TOTP token.

You can set them in your shell environment or create a `.env` file in the project root and add them there:

```
SMARTAPI_API_KEY=your_api_key
SMARTAPI_USERNAME=your_username
SMARTAPI_PASSWORD=your_password
SMARTAPI_TOTP_TOKEN=your_totp_token
```

## Usage

To run the application, execute the `main.py` script:

```bash
python main.py
```

The script will perform the following actions:

1.  Initialize the `SmartAPIHandler`.
2.  Authenticate with the SmartAPI.
3.  Fetch and display the user profile.
4.  Fetch and display historical data for a sample stock.
5.  Terminate the session.
