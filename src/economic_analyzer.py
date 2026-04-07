import pandas as pd
import numpy as np
from typing import Dict, List, Tuple
from datetime import datetime, timedelta

class EconomicAnalyzer:
    """Economic analysis tools for stock market data."""
    
    def __init__(self):
        self.risk_free_rate = 0.02  # 2% risk-free rate (approximate Treasury yield)
    
    def calculate_basic_metrics(self, df: pd.DataFrame) -> Dict[str, float]:
        """Calculate basic economic metrics for stock data."""
        if df.empty or 'adjusted_close' not in df.columns:
            return {}
        
        prices = df['adjusted_close']
        returns = prices.pct_change().dropna()
        
        metrics = {
            'current_price': float(prices.iloc[0]),
            'price_change_1d': float(returns.iloc[0]) if len(returns) > 0 else 0,
            'volatility_30d': float(returns.rolling(30).std().iloc[-1]) if len(returns) >= 30 else float(returns.std()),
            'avg_volume': float(df['volume'].mean()) if 'volume' in df.columns else 0,
            'market_cap_estimate': float(prices.iloc[0] * df['volume'].iloc[0]) if 'volume' in df.columns else 0
        }
        
        return metrics
    
    def calculate_risk_metrics(self, df: pd.DataFrame, market_data: pd.DataFrame = None) -> Dict[str, float]:
        """Calculate risk metrics including beta if market data is provided."""
        if df.empty or 'adjusted_close' not in df.columns:
            return {}
        
        prices = df['adjusted_close']
        returns = prices.pct_change().dropna()
        
        risk_metrics = {
            'standard_deviation': float(returns.std()),
            'variance': float(returns.var()),
            'sharpe_ratio': self._calculate_sharpe_ratio(returns),
            'max_drawdown': self._calculate_max_drawdown(prices),
            'value_at_risk_95': float(returns.quantile(0.05)),
            'conditional_var_95': float(returns[returns <= returns.quantile(0.05)].mean())
        }
        
        # Calculate beta if market data is provided
        if market_data is not None and 'adjusted_close' in market_data.columns:
            market_returns = market_data['adjusted_close'].pct_change().dropna()
            aligned_returns = pd.concat([returns, market_returns], axis=1, join='inner')
            if len(aligned_returns) > 1:
                covariance = aligned_returns.cov().iloc[0, 1]
                market_variance = aligned_returns.iloc[:, 1].var()
                risk_metrics['beta'] = float(covariance / market_variance) if market_variance != 0 else 1.0
        
        return risk_metrics
    
    def _calculate_sharpe_ratio(self, returns: pd.Series) -> float:
        """Calculate Sharpe ratio."""
        if len(returns) == 0:
            return 0.0
        excess_returns = returns - self.risk_free_rate / 252  # Daily risk-free rate
        return float(excess_returns.mean() / excess_returns.std()) if excess_returns.std() != 0 else 0.0
    
    def _calculate_max_drawdown(self, prices: pd.Series) -> float:
        """Calculate maximum drawdown."""
        peak = prices.expanding(min_periods=1).max()
        drawdown = (prices - peak) / peak
        return float(drawdown.min())
    
    def analyze_trends(self, df: pd.DataFrame, periods: List[int] = [5, 10, 30, 60]) -> Dict[str, Dict[str, float]]:
        """Analyze price trends over different periods."""
        if df.empty or 'adjusted_close' not in df.columns:
            return {}
        
        prices = df['adjusted_close']
        trend_analysis = {}
        
        for period in periods:
            if len(prices) > period:
                period_returns = prices.pct_change(period).dropna()
                trend_analysis[f'{period}d'] = {
                    'return': float(period_returns.iloc[-1]),
                    'volatility': float(period_returns.std()),
                    'trend_strength': self._calculate_trend_strength(prices.tail(period))
                }
        
        return trend_analysis
    
    def _calculate_trend_strength(self, prices: pd.Series) -> float:
        """Calculate trend strength using linear regression slope."""
        if len(prices) < 2:
            return 0.0
        
        x = np.arange(len(prices))
        y = prices.values
        slope = np.polyfit(x, y, 1)[0]
        
        # Normalize by price level for comparison
        normalized_slope = slope / prices.mean()
        return float(normalized_slope)
    
    def generate_summary_report(self, df: pd.DataFrame, symbol: str, market_data: pd.DataFrame = None) -> str:
        """Generate a comprehensive summary report for economic analysis."""
        if df.empty:
            return f"No data available for {symbol}"
        
        basic_metrics = self.calculate_basic_metrics(df)
        risk_metrics = self.calculate_risk_metrics(df, market_data)
        trend_analysis = self.analyze_trends(df)
        
        report = f"ECONOMIC ANALYSIS SUMMARY FOR {symbol}\n"
        report += "=" * 50 + "\n\n"
        
        report += "BASIC METRICS:\n"
        for key, value in basic_metrics.items():
            report += f"  {key.replace('_', ' ').title()}: {value:.4f}\n"
        
        report += "\nRISK METRICS:\n"
        for key, value in risk_metrics.items():
            report += f"  {key.replace('_', ' ').title()}: {value:.4f}\n"
        
        report += "\nTREND ANALYSIS:\n"
        for period, metrics in trend_analysis.items():
            report += f"  {period} Period:\n"
            for key, value in metrics.items():
                report += f"    {key.replace('_', ' ').title()}: {value:.4f}\n"
        
        # Add data quality information
        report += f"\nDATA QUALITY:\n"
        report += f"  Data Points: {len(df)}\n"
        report += f"  Date Range: {df.index[-1].strftime('%Y-%m-%d')} to {df.index[0].strftime('%Y-%m-%d')}\n"
        report += f"  Missing Values: {df.isnull().sum().sum()}\n"
        
        return report
    
    def compare_stocks(self, stock_data: Dict[str, pd.DataFrame]) -> str:
        """Compare multiple stocks side by side."""
        if not stock_data:
            return "No stock data available for comparison"
        
        comparison = "STOCK COMPARISON ANALYSIS\n"
        comparison += "=" * 40 + "\n\n"
        
        for symbol, df in stock_data.items():
            if df is not None and not df.empty:
                basic_metrics = self.calculate_basic_metrics(df)
                risk_metrics = self.calculate_risk_metrics(df)
                
                comparison += f"{symbol}:\n"
                comparison += f"  Current Price: ${basic_metrics.get('current_price', 0):.2f}\n"
                comparison += f"  30-Day Volatility: {risk_metrics.get('standard_deviation', 0):.4f}\n"
                comparison += f"  Sharpe Ratio: {risk_metrics.get('sharpe_ratio', 0):.4f}\n"
                comparison += f"  Max Drawdown: {risk_metrics.get('max_drawdown', 0):.4f}\n\n"
        
        return comparison
