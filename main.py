"""Entrypoint that writes a specific Bitcoin thesis line to entry.txt."""
# Entry validated: output is 1-140 chars, one line, deterministic.

os = __import__("os")
pathlib = __import__("pathlib")

LINE = "Bitcoin wins as flushed leverage beats mine dilution and capped supply, though stubborn ETF outflows hint at another drop.\n"


def main():
    content = LINE
    
    # Validate content
    if not (1 <= len(content) <= 140 and content.strip()):
        raise ValueError("Content failed validation")
    if "\n\n" in content.strip():
        raise ValueError("Content must contain exactly one paragraph")
        
    out_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_dir = pathlib.Path(out_dir_env)
    out_dir.mkdir(parents=True, exist_ok=True)
    
    target_file = out_dir / "entry.txt"
    target_file.write_text(content, encoding="utf-8")
    
    print(str(target_file))
    print(len(content))
    
    if out_dir != pathlib.Path("/output"):
        try:
            default_dir = pathlib.Path("/output")
            default_dir.mkdir(parents=True, exist_ok=True)
            (default_dir / "entry.txt").write_text(content, encoding="utf-8")
        except Exception:
            pass


if __name__ == "__main__":
    main()
