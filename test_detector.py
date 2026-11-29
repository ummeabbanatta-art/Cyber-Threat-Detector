from detector import detect_suspicious_activity

# This function tests the RAM detection system.
def test_ram_detection():

    test_process = {
    "pid": 9999,
    "name": "Combined_Test_Process",
    "cpu": 99,
    "memory": 45,
    "path": "C:\\Users\\Test\\AppData\\Local\\Temp\\test.exe"
}

    result = detect_suspicious_activity([test_process])

    print("\n===== RAM DETECTION TEST =====")

    if result:
        print("Detection: SUCCESS")
        print("Risk Score:", result[0]["risk_score"])
        print("Severity:", result[0]["severity"])
        print("Reason:", result[0]["reasons"])
    else:
        print("Detection: FAILED")


if __name__ == "__main__":
    test_ram_detection()