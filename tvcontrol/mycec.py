
def cec_available() -> bool:
    try:
        import cec
        return True
    except (ImportError, OSError):
        return False
