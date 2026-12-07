import argparse
import sys
from pathlib import Path
from .menu_parser import parse_menu
from .agent import investigate


def main():
    parser = argparse.ArgumentParser(description="Plate Robbery: investigate a restaurant menu")
    parser.add_argument("image", type=Path)
    parser.add_argument("--location", required=True)
    parser.add_argument("--currency", choices=["NGN"], help="Confirm prices are in Nigerian naira")
    args = parser.parse_args()
    print("Opening case file...", flush=True)
    menu = parse_menu(args.image)
    if args.currency:
        menu = menu.model_copy(update={"currency": args.currency})
    print(f"Detected currency: {menu.currency}", flush=True)
    print(f"Identified {len(menu.items)} suspects. Gathering evidence...", flush=True)
    print(investigate(menu, args.location))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
