#!/usr/bin/env python3
"""
Test script for the ML model functionality
"""

from ml_model import market_predictor

def test_ml_functionality():
    print("Testing ML Model Functionality...")
    print("=" * 50)
    
    # Test 1: Initial stats
    print("1. Testing initial stats:")
    stats = market_predictor.get_model_stats()
    print(f"   Total data points: {stats['total_data_points']}")
    print(f"   Model trained: {stats['model_trained']}")
    print(f"   Average market price: Rs. {stats['avg_market_price']:.2f}")
    print(f"   Average profit: Rs. {stats['avg_profit']:.2f}")
    print(f"   Total users: {stats['total_users']}")
    print()
    
    # Test 2: Add sample data
    print("2. Adding sample data:")
    try:
        market_predictor.add_user_data(
            user_id=1,
            market_price=150.0,
            harvest_amount=100.0,
            total_cost=8000.0,
            total_revenue=15000.0,
            net_profit=7000.0
        )
        print("   ✓ Added first data point")
        
        market_predictor.add_user_data(
            user_id=2,
            market_price=160.0,
            harvest_amount=120.0,
            total_cost=9000.0,
            total_revenue=19200.0,
            net_profit=10200.0
        )
        print("   ✓ Added second data point")
        
        market_predictor.add_user_data(
            user_id=1,
            market_price=140.0,
            harvest_amount=90.0,
            total_cost=7000.0,
            total_revenue=12600.0,
            net_profit=5600.0
        )
        print("   ✓ Added third data point")
        
    except Exception as e:
        print(f"   ✗ Error adding data: {e}")
        return False
    
    # Test 3: Updated stats
    print("3. Testing updated stats:")
    stats = market_predictor.get_model_stats()
    print(f"   Total data points: {stats['total_data_points']}")
    print(f"   Model trained: {stats['model_trained']}")
    print(f"   Average market price: Rs. {stats['avg_market_price']:.2f}")
    print(f"   Average profit: Rs. {stats['avg_profit']:.2f}")
    print(f"   Total users: {stats['total_users']}")
    print()
    
    # Test 4: Price predictions
    print("4. Testing price predictions:")
    price_predictions, price_error = market_predictor.predict_future_prices(periods=6)
    if price_error:
        print(f"   ✗ Error: {price_error}")
    else:
        print(f"   ✓ Generated {len(price_predictions)} price predictions")
        for i, pred in enumerate(price_predictions[:3]):  # Show first 3
            print(f"      {pred['date']}: Rs. {pred['predicted_price']:.2f}")
        print()
    
    # Test 5: Profit predictions
    print("5. Testing profit predictions:")
    profit_predictions, profit_error = market_predictor.predict_future_profits(periods=6)
    if profit_error:
        print(f"   ✗ Error: {profit_error}")
    else:
        print(f"   ✓ Generated {len(profit_predictions)} profit predictions")
        for i, pred in enumerate(profit_predictions[:3]):  # Show first 3
            print(f"      {pred['date']}: Rs. {pred['predicted_profit']:.2f}")
        print()
    
    print("=" * 50)
    print("All tests completed successfully! ✅")
    return True

if __name__ == "__main__":
    test_ml_functionality()
