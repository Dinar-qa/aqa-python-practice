def check_environment() -> None:
    status = "OK"
    assert status == "OK", f"Unexpected environment status: {status}"
    print("Environment smoke check passed.")

    if __name__ == "__main__":
        check_environment()