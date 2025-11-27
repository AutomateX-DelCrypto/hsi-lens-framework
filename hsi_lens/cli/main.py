"""
Main CLI interface for HSI-Lens Framework.

Provides command-line tools for assessments, audits, and reporting.
"""

import click
import json
import yaml
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from typing import Optional

from hsi_lens import HSIFramework, AISystem, RiskLevel, SystemCategory
from hsi_lens.assessments import HSIAssessment
from hsi_lens.governance import GovernanceTracker, AuditLog

console = Console()


@click.group()
@click.version_option(version="0.1.0", prog_name="HSI-Lens Framework")
def cli():
    """
    HSI-Lens Framework CLI.

    Responsible AI governance through Human-First, Social Good,
    and Intergenerational Impact assessment.
    """
    pass


@cli.command()
@click.option("--config", "-c", type=click.Path(exists=True), help="Path to system config file (YAML or JSON)")
@click.option("--output", "-o", type=click.Path(), help="Output file for assessment report")
@click.option("--format", "-f", type=click.Choice(["json", "yaml", "text"]), default="text", help="Output format")
def assess(config: Optional[str], output: Optional[str], format: str):
    """Run HSI assessment on an AI system."""
    if not config:
        console.print("[red]Error: --config is required[/red]")
        return

    # Load configuration
    config_path = Path(config)
    with open(config_path, 'r') as f:
        if config_path.suffix in ['.yaml', '.yml']:
            config_data = yaml.safe_load(f)
        else:
            config_data = json.load(f)

    # Create AI system
    try:
        system = AISystem(
            name=config_data["name"],
            description=config_data["description"],
            category=SystemCategory(config_data["category"]),
            risk_level=RiskLevel(config_data["risk_level"]),
            stakeholders=config_data.get("stakeholders", []),
            deployment_stage=config_data.get("deployment_stage", "development"),
        )
    except Exception as e:
        console.print(f"[red]Error creating AI system: {e}[/red]")
        return

    # Run assessment
    console.print(f"\n[bold blue]Running HSI Assessment for: {system.name}[/bold blue]\n")

    assessment = HSIAssessment(system, config_data.get("assessment_config", {}))
    result = assessment.evaluate()

    # Display results
    _display_assessment_result(result, format)

    # Save to file if requested
    if output:
        _save_assessment_result(result, output, format)
        console.print(f"\n[green]Assessment saved to: {output}[/green]")


@cli.command()
@click.option("--system", "-s", required=True, help="System name")
@click.option("--output", "-o", type=click.Path(), help="Output file for report")
@click.option("--format", "-f", type=click.Choice(["pdf", "html", "markdown"]), default="markdown")
def report(system: str, output: Optional[str], format: str):
    """Generate Trust Center report for an AI system."""
    console.print(f"\n[bold blue]Generating {format.upper()} report for: {system}[/bold blue]\n")

    # Initialize framework
    framework = HSIFramework()

    # Generate report
    trust_report = framework.generate_trust_report()

    # Display summary
    console.print(Panel.fit(
        f"[bold]Trust Report Summary[/bold]\n\n"
        f"Total Systems: {trust_report['systems']['total']}\n"
        f"Assessed Systems: {trust_report['systems']['assessed']}\n"
        f"Pass Rate: {trust_report['assessments']['pass_rate']}%\n"
        f"Open Incidents: {trust_report['incidents']['open']}",
        title="Trust Center Report",
        border_style="blue"
    ))

    if output:
        output_path = Path(output)
        with open(output_path, 'w') as f:
            if format == "markdown":
                f.write(_generate_markdown_report(trust_report, system))
            else:
                json.dump(trust_report, f, indent=2, default=str)
        console.print(f"\n[green]Report saved to: {output}[/green]")


@cli.command()
@click.option("--framework", "-f", type=click.Choice(["NIST", "ISO", "UNESCO", "OECD"]), required=True)
def governance(framework: str):
    """Check governance compliance with standards."""
    console.print(f"\n[bold blue]Checking compliance with {framework}[/bold blue]\n")

    # Compliance checklist
    checklists = {
        "NIST": ["Risk assessment", "Documentation", "Testing", "Monitoring"],
        "ISO": ["Management system", "Risk management", "Controls", "Audit"],
        "UNESCO": ["Human rights", "Transparency", "Accountability", "Oversight"],
        "OECD": ["Fairness", "Transparency", "Robustness", "Accountability"],
    }

    table = Table(title=f"{framework} Compliance Checklist")
    table.add_column("Requirement", style="cyan")
    table.add_column("Status", style="green")

    for req in checklists.get(framework, []):
        table.add_row(req, "☐ Not checked")

    console.print(table)
    console.print(f"\n[yellow]Note: This is a template. Implement actual compliance checks.[/yellow]\n")


@cli.command()
@click.option("--output", "-o", type=click.Path(), default="./trust-center", help="Output directory")
def trust_center(output: str):
    """Generate Trust Center documentation."""
    output_path = Path(output)
    output_path.mkdir(parents=True, exist_ok=True)

    console.print(f"\n[bold blue]Generating Trust Center documentation...[/bold blue]\n")

    # Create index.md
    index_content = """# AI Trust Center

## Our Commitment to Responsible AI

We are committed to deploying AI systems that prioritize human dignity, social good, and long-term impact.

### HSI Lens Framework

Our AI systems are evaluated through the HSI Lens:

- **Human-First**: Prioritizing human empowerment and dignity
- **Social Good**: Benefiting communities and preventing harm
- **Intergenerational**: Considering long-term consequences

### Governance

All AI systems undergo rigorous assessment and oversight through our governance structure.

See [Governance](./governance.md) for details.

### Transparency Reports

- [Q4 2025 Report](./reports/2025-q4.md)

### Standards Alignment

We align with:
- NIST AI Risk Management Framework
- ISO/IEC 42001
- UNESCO Ethics of AI
- OECD AI Principles
"""

    with open(output_path / "index.md", 'w') as f:
        f.write(index_content)

    console.print(f"[green]✓ Created: {output_path / 'index.md'}[/green]")
    console.print(f"\n[green]Trust Center documentation generated in: {output_path}[/green]\n")


def _display_assessment_result(result, format: str):
    """Display assessment result in specified format."""
    if format == "text":
        # Create score table
        table = Table(title="HSI Assessment Scores")
        table.add_column("Pillar", style="cyan")
        table.add_column("Score", style="magenta")
        table.add_column("Status", style="green")

        table.add_row("Human-First", f"{result.scores.human_first}/100", _score_status(result.scores.human_first))
        table.add_row("Social Good", f"{result.scores.social_good}/100", _score_status(result.scores.social_good))
        table.add_row("Intergenerational", f"{result.scores.intergenerational}/100", _score_status(result.scores.intergenerational))
        table.add_row("Overall", f"{result.scores.overall}/100", _score_status(result.scores.overall), style="bold")

        console.print(table)

        # Status
        status_style = "green" if result.passes() else "red"
        console.print(f"\n[bold {status_style}]Status: {result.status.value.upper()}[/bold {status_style}]\n")

        # Issues
        if result.issues:
            console.print("[bold red]Issues Found:[/bold red]")
            for issue in result.issues:
                console.print(f"  • {issue}")
            console.print()

        # Recommendations
        if result.recommendations:
            console.print("[bold yellow]Recommendations:[/bold yellow]")
            for rec in result.recommendations:
                console.print(f"  • {rec}")
            console.print()

    elif format == "json":
        console.print(json.dumps(result.get_summary(), indent=2))

    elif format == "yaml":
        console.print(yaml.dump(result.get_summary(), default_flow_style=False))


def _score_status(score: float) -> str:
    """Get status emoji for score."""
    if score >= 85:
        return "✓ Excellent"
    elif score >= 75:
        return "✓ Good"
    elif score >= 65:
        return "⚠ Fair"
    else:
        return "✗ Needs Improvement"


def _save_assessment_result(result, output_path: str, format: str):
    """Save assessment result to file."""
    path = Path(output_path)

    if format == "json":
        with open(path, 'w') as f:
            json.dump(result.get_summary(), f, indent=2, default=str)
    elif format == "yaml":
        with open(path, 'w') as f:
            yaml.dump(result.get_summary(), f, default_flow_style=False, default_style=str)
    else:
        with open(path, 'w') as f:
            f.write(f"HSI Assessment Report\n")
            f.write(f"System: {result.system.name}\n")
            f.write(f"Date: {result.timestamp}\n")
            f.write(f"\nScores:\n")
            f.write(f"  Human-First: {result.scores.human_first}/100\n")
            f.write(f"  Social Good: {result.scores.social_good}/100\n")
            f.write(f"  Intergenerational: {result.scores.intergenerational}/100\n")
            f.write(f"  Overall: {result.scores.overall}/100\n")
            f.write(f"\nStatus: {result.status.value}\n")


def _generate_markdown_report(trust_report: dict, system_name: str) -> str:
    """Generate markdown report."""
    return f"""# Trust Center Report

**System:** {system_name}
**Date:** {trust_report['report_date']}

## Summary

- Total Systems: {trust_report['systems']['total']}
- Assessed Systems: {trust_report['systems']['assessed']}
- Assessment Pass Rate: {trust_report['assessments']['pass_rate']}%

## Systems by Risk Level

{json.dumps(trust_report['systems']['by_risk_level'], indent=2)}

## Incidents

- Total: {trust_report['incidents']['total']}
- Open: {trust_report['incidents']['open']}
- Critical (Open): {trust_report['incidents']['critical_open']}

## Governance

- Decisions Recorded: {trust_report['governance']['decisions_recorded']}
"""


if __name__ == "__main__":
    cli()
