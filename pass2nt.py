#!/usr/bin/env python3
import argparse
import hashlib

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-p", "--password", required=True)
    args = parser.parse_args()
    h = hashlib.new("md4", args.password.encode("utf-16le")).hexdigest().upper()
    print(h)

if __name__ == "__main__":
    main()
