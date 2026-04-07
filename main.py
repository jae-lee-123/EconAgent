#!/usr/bin/env python3
"""
EconAgent - Economic Analysis Tool for Stock Market Data
Main script to fetch stock data and analyze it from a UVA Economics perspective.
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.alpha_vantage_client import AlphaVantageClient
from src.economic_analyzer import EconomicAnalyzer
from src.system_prompt import get_analysis_prompt

def main():
    """Main function to demonstrate EconAgent capabilities."""
    
    print("🏛️  Welcome to EconAgent - UVA Economics Analysis Tool")
    print("=" * 60)
    
    # Initialize clients
    try:
        av_client = AlphaVantageClient()
        analyzer = EconomicAnalyzer()
        print("✅ Alpha Vantage client initialized successfully")
    except Exception as e:
        print(f"❌ Error initializing clients: {e}")
        return
    
    # Example stock symbols to analyze
    symbols = ['AAPL', 'MSFT', 'GOOGL', 'JPM', 'WMT']
    
    print(f"\n📊 Fetching daily adjusted stock data for: {', '.join(symbols)}")
    print("⏳ This may take a moment due to API rate limits...")
    
    try:
        # Fetch data for multiple stocks
        stock_data = av_client.get_multiple_stocks(symbols, outputsize='compact')
        
        print(f"\n✅ Successfully fetched data for {len([s for s in stock_data.values() if s is not None])} stocks")
        
        # Generate comparison analysis
        print("\n" + "="*60)
        print("📈 ECONOMIC COMPARISON ANALYSIS")
        print("="*60)
        comparison_report = analyzer.compare_stocks(stock_data)
        print(comparison_report)
        
        # Detailed analysis for first stock
        primary_symbol = symbols[0]
        if stock_data.get(primary_symbol) is not None:
            print(f"\n" + "="*60)
            print(f"🔍 DETAILED ANALYSIS FOR {primary_symbol}")
            print("="*60)
            
            detailed_report = analyzer.generate_summary_report(stock_data[primary_symbol], primary_symbol)
            print(detailed_report)
            
            # Generate AI analysis prompt
            print(f"\n" + "="*60)
            print(f"🤖 AI ANALYSIS PROMPT FOR {primary_symbol}")
            print("="*60)
            
            analysis_prompt = get_analysis_prompt(
                stock_data_summary=detailed_report,
                additional_context="Focus on recent market trends and economic indicators affecting this stock."
            )
            
            print(analysis_prompt)
        
        print(f"\n" + "="*60)
        print("📋 SUMMARY")
        print("="*60)
        print("✅ Data fetching completed")
        print("✅ Economic analysis completed")
        print("✅ AI analysis prompt generated")
        print("\n💡 To use this with an AI model, copy the 'AI ANALYSIS PROMPT' section above")
        print("💡 You can modify the symbols list in main.py to analyze different stocks")
        
    except Exception as e:
        print(f"❌ Error during analysis: {e}")
        print("💡 Please check your internet connection and API key")

def interactive_mode():
    """Interactive mode for user to input custom stock symbols."""
    print("\n🎯 INTERACTIVE MODE")
    print("=" * 30)
    
    try:
        symbols_input = input("Enter stock symbols (comma-separated, e.g., AAPL,MSFT,GOOGL): ").strip()
        symbols = [s.strip().upper() for s in symbols_input.split(',') if s.strip()]
        
        if not symbols:
            print("❌ No valid symbols provided")
            return
        
        av_client = AlphaVantageClient()
        analyzer = EconomicAnalyzer()
        
        print(f"\n📊 Fetching data for: {', '.join(symbols)}")
        stock_data = av_client.get_multiple_stocks(symbols, outputsize='compact')
        
        for symbol, df in stock_data.items():
            if df is not None:
                print(f"\n📈 Analysis for {symbol}:")
                report = analyzer.generate_summary_report(df, symbol)
                print(report)
                
                # Generate AI prompt
                prompt = get_analysis_prompt(report)
                print(f"\n🤖 AI Analysis Prompt for {symbol}:")
                print("-" * 40)
                print(prompt[:500] + "..." if len(prompt) > 500 else prompt)
                print("-" * 40)
            else:
                print(f"❌ Failed to fetch data for {symbol}")
                
    except Exception as e:
        print(f"❌ Error in interactive mode: {e}")

if __name__ == "__main__":
    main()
    
    # Ask if user wants interactive mode
    try:
        response = input("\n🎮 Would you like to analyze custom stocks? (y/n): ").strip().lower()
        if response in ['y', 'yes']:
            interactive_mode()
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception:
        print("\n👋 Goodbye!")
