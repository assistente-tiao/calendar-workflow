from __future__ import annotations

import argparse
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from calendar_workflow.briefing import generate_briefing
from calendar_workflow.checkpoint import read_checkpoint, write_checkpoint
from calendar_workflow.config import load_config
from calendar_workflow.flow import create_google_test_event, create_routed_google_event, next_7_days, route_text
from calendar_workflow.ingest import load_all_sources, source_counts
from calendar_workflow.normalize import unique_events


def main() -> None:
    parser = argparse.ArgumentParser(description="Calendar workflow helper")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("briefing", help="Generate briefing")
    subparsers.add_parser("today", help="Show remaining agenda today")
    subparsers.add_parser("sources", help="Show source counts")
    subparsers.add_parser("checkpoint", help="Show current checkpoint")
    subparsers.add_parser("google-test-create", help="Create a test event in Tião Calendar")

    routed_create_parser = subparsers.add_parser("google-route-create", help="Create a routed event in Tião Calendar")
    routed_create_parser.add_argument("title")

    route_parser = subparsers.add_parser("route", help="Route a natural language event title")
    route_parser.add_argument("title")

    args = parser.parse_args()

    if args.command == "briefing":
        print(generate_briefing())
        write_checkpoint("briefing_generated")
        return
    if args.command == "today":
        print(next_7_days())
        write_checkpoint("today_generated")
        return
    if args.command == "sources":
        config = load_config()
        events = unique_events(load_all_sources(config))
        counts = source_counts(events)
        for source, count in counts.items():
            print(f"{source.value}: {count}")
        print(f"total: {len(events)}")
        write_checkpoint("sources_loaded", {"total": len(events)})
        return
    if args.command == "checkpoint":
        print(read_checkpoint())
        return
    if args.command == "google-test-create":
        config = load_config()
        zone = ZoneInfo(config.timezone)
        start_at = datetime.now(tz=zone).replace(second=0, microsecond=0) + timedelta(hours=1)
        end_at = start_at + timedelta(minutes=30)
        result = create_google_test_event("Teste Tião Calendar", start_at, end_at)
        print(result)
        write_checkpoint("google_test_created", {"event_id": result.get("id")})
        return
    if args.command == "google-route-create":
        config = load_config()
        zone = ZoneInfo(config.timezone)
        start_at = datetime.now(tz=zone).replace(second=0, microsecond=0) + timedelta(hours=2)
        end_at = start_at + timedelta(minutes=30)
        result = create_routed_google_event(args.title, start_at, end_at)
        print(result)
        event_id = result.created.event_id if result.created is not None else None
        write_checkpoint("google_route_created", {"event_id": event_id, "title": args.title})
        return
    if args.command == "route":
        print(route_text(args.title))
        write_checkpoint("route_checked", {"title": args.title})
        return
    raise SystemExit("unknown command")


if __name__ == "__main__":
    main()
