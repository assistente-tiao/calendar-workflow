from __future__ import annotations

import argparse

from calendar_workflow.briefing import generate_briefing
from calendar_workflow.config import load_config
from calendar_workflow.ingest import load_all_sources, source_counts
from calendar_workflow.normalize import unique_events
from calendar_workflow.router import route_event_request


def main() -> None:
    parser = argparse.ArgumentParser(description="Calendar workflow helper")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("briefing", help="Generate briefing")
    subparsers.add_parser("sources", help="Show source counts")

    route_parser = subparsers.add_parser("route", help="Route a natural language event title")
    route_parser.add_argument("title")

    args = parser.parse_args()

    if args.command == "briefing":
        print(generate_briefing())
        return
    if args.command == "sources":
        config = load_config()
        events = unique_events(load_all_sources(config))
        counts = source_counts(events)
        for source, count in counts.items():
            print(f"{source.value}: {count}")
        print(f"total: {len(events)}")
        return
    if args.command == "route":
        routed = route_event_request(args.title)
        print(routed.model_dump_json(indent=2))
        return
    raise SystemExit("unknown command")


if __name__ == "__main__":
    main()
