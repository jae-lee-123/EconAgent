# EconAgent 🏛️

EconAgent is a Python project that fetches stock market data using the Alpha Vantage API and analyzes it from a University of Virginia Economics graduate perspective.

## Features

- **Daily Adjusted Stock Prices**: Fetches comprehensive stock data including adjusted close prices, dividends, and splits
- **UVA Economics Analysis Framework**: System prompt designed to analyze data like a UVA Economics graduate
- **Economic Metrics**: Calculates risk metrics, volatility, Sharpe ratios, and trend analysis
- **Multi-Stock Comparison**: Compare multiple stocks side-by-side
- **AI-Ready Prompts**: Generates structured prompts for AI analysis

## Project Structure

```
EconAgent/
├── main.py                 # Main execution script
├── requirements.txt        # Python dependencies
├── .env                   # API key configuration
├── README.md              # This file
└── src/
    ├── __init__.py
    ├── alpha_vantage_client.py    # Alpha Vantage API client
    ├── economic_analyzer.py       # Economic analysis tools
    └── system_prompt.py          # UVA Economics analysis framework
```

## Installation

1. Clone or download the project
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your Alpha Vantage API key in `.env` file (already included):
```
ALPHA_VANTAGE_API_KEY=VX1UD1UOI5ZEGQTK
```

## Usage

### Basic Usage

Run the main script to analyze default stocks (AAPL, MSFT, GOOGL, JPM, WMT):

```bash
python main.py
```

### Interactive Mode

The script will offer an interactive mode where you can input custom stock symbols:

```bash
python main.py
# Follow prompts to enter your own stock symbols
```

### Example Output

The tool provides:
- **Basic Metrics**: Current price, volume, volatility
- **Risk Metrics**: Standard deviation, Sharpe ratio, max drawdown, VaR
- **Trend Analysis**: Multi-period trend strength and returns
- **Comparison Reports**: Side-by-side stock comparisons
- **AI Analysis Prompts**: Structured prompts ready for AI analysis

## API Rate Limits

Alpha Vantage has rate limits:
- Free tier: 5 calls per minute, 500 calls per day
- The code includes automatic rate limiting (12-second delays between calls)

## Economic Analysis Framework

The UVA Economics analysis incorporates:

- **Core Economic Principles**: Efficient Market Hypothesis, Rational Expectations, Risk-Return Tradeoffs
- **UVA-Specific Approach**: Fundamental value analysis, macroeconomic indicators, policy effects
- **Data Analysis**: Price trends, volume analysis, dividend policy, risk metrics
- **Economic Context**: Interest rates, business cycles, sector factors, regulatory environment

## Dependencies

- `requests`: HTTP client for API calls
- `pandas`: Data manipulation and analysis
- `python-dotenv`: Environment variable management
- `matplotlib`: Visualization (optional, for future enhancements)
- `seaborn`: Statistical visualization (optional, for future enhancements)

## Example Analysis

For each stock, the tool generates:

1. **Basic Metrics**: Current price, daily change, volatility, average volume
2. **Risk Metrics**: Standard deviation, Sharpe ratio, max drawdown, Value at Risk
3. **Trend Analysis**: Returns and volatility over 5, 10, 30, and 60-day periods
4. **AI Prompt**: Structured analysis prompt incorporating UVA Economics framework

## Error Handling

The tool includes comprehensive error handling for:
- API connection issues
- Invalid stock symbols
- Rate limiting
- Data processing errors

## Future Enhancements

- Real-time data streaming
- Advanced charting and visualization
- Machine learning predictions
- Portfolio optimization
- Options and derivatives analysis

## License

This project is for educational and research purposes. Please respect Alpha Vantage's terms of service.

## Contributing

Feel free to submit issues and enhancement requests!
