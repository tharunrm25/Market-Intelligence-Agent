import os
import json
import argparse
from pipeline.orchestrator import Orchestrator
from tools.pdf_exporter import export_report_to_pdf
from scheduler.local_scheduler import run_monitor_job

def main():
    parser = argparse.ArgumentParser(description="Market Intelligence Agent CLI")
    parser.add_argument("--query", type=str, help="The query to analyse")
    parser.add_argument("--output", choices=["json", "pdf"], default="json")
    parser.add_argument("--symbols", nargs="+", help="Run monitor agent for specific symbols")
    
    args = parser.parse_args()
    os.makedirs("outputs", exist_ok=True)

    if args.symbols:
        run_monitor_job(args.symbols)
        return

    if not args.query:
        print("Error: --query is required unless --symbols is provided.")
        return

    orchestrator = Orchestrator()
    result = orchestrator.run_query_sync(args.query)

    if args.output == "pdf":
        path = export_report_to_pdf(result)
        print(f"Report exported to {path}")
    else:
        print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()