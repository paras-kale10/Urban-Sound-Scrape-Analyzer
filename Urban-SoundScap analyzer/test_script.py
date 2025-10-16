#!/usr/bin/env python3
"""
Test script for Urban Soundscape Analyzer
Tests both REST API endpoints and basic functionality
"""

import requests
import json
import time
import sys
from pathlib import Path

BASE_URL = "http://localhost:8080/api/sound"

def test_health_check():
    """Test application health"""
    try:
        response = requests.get("http://localhost:8080/actuator/health")
        if response.status_code == 200:
            print("✅ Health check passed")
            return True
        else:
            print("❌ Health check failed")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Health check failed: {e}")
        return False

def test_start_monitoring():
    """Test starting real-time monitoring"""
    try:
        response = requests.post(f"{BASE_URL}/start-monitoring")
        if response.status_code == 200:
            print("✅ Start monitoring successful")
            return True
        else:
            print(f"❌ Start monitoring failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Start monitoring failed: {e}")
        return False

def test_stop_monitoring():
    """Test stopping real-time monitoring"""
    try:
        response = requests.post(f"{BASE_URL}/stop-monitoring")
        if response.status_code == 200:
            print("✅ Stop monitoring successful")
            return True
        else:
            print(f"❌ Stop monitoring failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Stop monitoring failed: {e}")
        return False

def test_get_classifications():
    """Test getting recent classifications"""
    try:
        response = requests.get(f"{BASE_URL}/classifications?limit=5")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Retrieved {len(data)} classifications")
            if data:
                print(f"   Latest: {data[0].get('soundClass', 'Unknown')} " +
                      f"({data[0].get('confidence', 0):.1f}%)")
            return True
        else:
            print(f"❌ Get classifications failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Get classifications failed: {e}")
        return False

def test_emergency_alerts():
    """Test getting emergency alerts"""
    try:
        response = requests.get(f"{BASE_URL}/emergency-alerts?hours=24")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Retrieved {len(data)} emergency alerts")
            return True
        else:
            print(f"❌ Get emergency alerts failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Get emergency alerts failed: {e}")
        return False

def test_file_upload():
    """Test audio file upload (creates a dummy file)"""
    try:
        # Create a small dummy audio file for testing
        dummy_audio = b"RIFF\x24\x08\x00\x00WAVEfmt \x10\x00\x00\x00\x01\x00\x01\x00\x44\xac\x00\x00\x88\x58\x01\x00\x02\x00\x10\x00data\x00\x08\x00\x00"

        files = {'file': ('test.wav', dummy_audio, 'audio/wav')}
        response = requests.post(f"{BASE_URL}/upload", files=files)

        if response.status_code == 200:
            data = response.json()
            print(f"✅ File upload successful: {data.get('soundClass', 'Unknown')}")
            return True
        else:
            print(f"❌ File upload failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ File upload failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Urban Soundscape Analyzer Test Suite")
    print("=" * 50)

    tests = [
        ("Health Check", test_health_check),
        ("Start Monitoring", test_start_monitoring),
        ("Get Classifications", test_get_classifications),
        ("Get Emergency Alerts", test_emergency_alerts),
        ("File Upload", test_file_upload),
        ("Stop Monitoring", test_stop_monitoring),
    ]

    passed = 0
    total = len(tests)

    for test_name, test_func in tests:
        print(f"\n🔬 Testing {test_name}...")
        if test_func():
            passed += 1
        time.sleep(1)  # Small delay between tests

    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} passed")

    if passed == total:
        print("🎉 All tests passed!")
        sys.exit(0)
    else:
        print("⚠️  Some tests failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()
