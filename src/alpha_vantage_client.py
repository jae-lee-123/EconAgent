import requests
import pandas as pd
import os
from dotenv import load_dotenv
from typing import Dict, Optional, List
import time

load_dotenv()

class AlphaVantageClient:
    """Client for fetching stock data from Alpha Vantage API."""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('ALPHA_VANTAGE_API_KEY')
        self.base_url = 'https://www.alphavantage.co/query'
        if not self.api_key:
            raise ValueError("Alpha Vantage API key is required")
    
    def get_daily_adjusted(self, symbol: str, outputsize: str = 'compact') -> pd.DataFrame:
        """
        Fetch daily stock prices for a given symbol (using free endpoint).
        
        Args:
            symbol: Stock ticker symbol (e.g., 'AAPL', 'MSFT')
            outputsize: 'compact' for last 100 days, 'full' for all available data
            
        Returns:
            DataFrame with daily stock data
        """
        params = {
            'function': 'TIME_SERIES_DAILY',
            'symbol': symbol,
            'outputsize': outputsize,
            'apikey': self.api_key
        }
        
        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            if 'Error Message' in data:
                raise ValueError(f"API Error: {data['Error Message']}")
            
            if 'Note' in data:
                raise ValueError(f"API Rate Limit: {data['Note']}")
            
            time_series_key = 'Time Series (Daily)'
            if time_series_key not in data:
                raise ValueError("Invalid response format or no data available")
            
            # Convert to DataFrame
            df = pd.DataFrame.from_dict(data[time_series_key], orient='index')
            df.index = pd.to_datetime(df.index)
            df = df.astype(float)
            
            # Rename columns for clarity (TIME_SERIES_DAILY has different column structure)
            df.columns = [
                'open', 'high', 'low', 'close', 'volume'
            ]
            
            # Add adjusted_close as close (since we don't have adjusted data in free tier)
            df['adjusted_close'] = df['close']
            df['dividend_amount'] = 0.0  # Default to 0 for free tier
            df['split_coefficient'] = 1.0  # Default to 1 for free tier
            
            # Sort by date (newest first)
            df = df.sort_index(ascending=False)
            
            return df
            
        except requests.exceptions.RequestException as e:
            raise ConnectionError(f"Failed to fetch data: {e}")
        except Exception as e:
            raise ValueError(f"Error processing data: {e}")
    
    def get_multiple_stocks(self, symbols: List[str], outputsize: str = 'compact') -> Dict[str, pd.DataFrame]:
        """
        Fetch daily adjusted data for multiple stocks.
        
        Args:
            symbols: List of stock ticker symbols
            outputsize: 'compact' for last 100 days, 'full' for all available data
            
        Returns:
            Dictionary with symbol as key and DataFrame as value
        """
        results = {}
        for symbol in symbols:
            try:
                results[symbol] = self.get_daily_adjusted(symbol, outputsize)
                time.sleep(12)  # Rate limiting: 5 calls per minute
            except Exception as e:
                print(f"Failed to fetch data for {symbol}: {e}")
                results[symbol] = None
        
        return results
