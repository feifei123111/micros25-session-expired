NOTICE = "Your session has expired. It sat by the door for 30 minutes like a dog waiting for a click that never came. A new session has been adopted in your name \u2014 please log in and love it better."


def main():
    import pathlib

    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(NOTICE, encoding="utf-8")


if __name__ == "__main__":
    main()
