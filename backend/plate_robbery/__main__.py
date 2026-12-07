import argparse
import sys
from pathlib import Path
from .menu_parser import parse_menu
from .agent import investigate
from .currency import resolve_currency


def main():
    parser = argparse.ArgumentParser(description="Plate Robbery: investigate a restaurant menu")
    parser.add_argument("image", type=Path)
    parser.add_argument("--location", required=True)
    parser.add_argument("--currency", choices=["NGN", "USD"], help="Override automatic currency detection")
    args = parser.parse_args()
    print("Opening case file...", flush=True)
    menu = parse_menu(args.image)
    resolution = resolve_currency(menu, args.location, args.currency)
    if resolution.requires_confirmation:
        print(f"Currency unclear (menu: {menu.currency}).", flush=True)
        if not sys.stdin.isatty():
            parser.error("Specify --currency NGN or --currency USD")
        selected = input("Confirm currency [NGN/USD]: ").strip().upper()
        if selected not in {"NGN", "USD"}:
            parser.error("Specify NGN or USD.")
        resolution = resolve_currency(menu, args.location, selected)
    menu = menu.model_copy(update={"currency": resolution.currency})
    print(f"Detected currency: {menu.currency} ({resolution.detection_method})", flush=True)
    print(f"Identified {len(menu.items)} suspects. Gathering evidence...", flush=True)
    try:
        print(investigate(menu, args.location))
    except ValueError as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
