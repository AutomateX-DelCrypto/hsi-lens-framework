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
@click.version_option(version="0.5.0", prog_name="HSI-Lens Framework")
def cli():
    """
    HSI-Lens Framework CLI.

    Responsible AI governance through 7-pillar assessment:
    - HSI Lens: Human-First, Social Good, Intergenerational Impact
    - LEAD Framework: Leadership, Ethics, AI Strategy, Design with Inclusivity
    """
    pass


@cli.command()
@click.option("--config", "-c", type=click.Path(exists=True), help="Path to system config file (YAML or JSON)")
@click.option("--output", "-o", type=click.Path(), help="Output file for assessment report")
@click.option("--format", "-f", type=click.Choice(["json", "yaml", "text"]), default="text", help="Output format")
@click.option("--hsi-only", is_flag=True, help="Run HSI-only assessment (3 pillars, disable LEAD framework)")
@click.option("--enable-lead/--no-lead", default=True, help="Enable/disable LEAD framework (default: enabled)")
def assess(config: Optional[str], output: Optional[str], format: str, hsi_only: bool, enable_lead: bool):
    """Run HSI + LEAD assessment on an AI system (7 pillars by default)."""
    if not config:
        console.print("[red]Error: --config is required[/red]")
        return

    # Determine framework mode
    if hsi_only:
        enable_lead = False

    framework_name = "HSI + LEAD (7 pillars)" if enable_lead else "HSI Only (3 pillars)"

    # Load configuration
    config_path = Path(config)
    with open(config_path, 'r') as f:
        if config_path.suffix in ['.yaml', '.yml']:
            config_data = yaml.safe_load(f)
        else:
            config_data = json.load(f)

    # Create AI system from config
    try:
        system_config = config_data.get("system", config_data)  # Support both root level and nested "system"
        system = AISystem(
            name=system_config["name"],
            description=system_config["description"],
            category=SystemCategory(system_config["category"]),
            risk_level=RiskLevel(system_config["risk_level"]),
            stakeholders=system_config.get("stakeholders", []),
            deployment_stage=system_config.get("deployment_stage", "development"),
        )
    except Exception as e:
        console.print(f"[red]Error creating AI system: {e}[/red]")
        return

    # Run assessment with LEAD framework toggle
    console.print(f"\n[bold blue]Running {framework_name} Assessment for: {system.name}[/bold blue]")
    console.print(f"[dim]Risk Level: {system.risk_level.value.upper()} | Stage: {system.deployment_stage}[/dim]\n")

    assessment = HSIAssessment(
        system=system,
        config=config_data,
        enable_lead=enable_lead
    )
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

### HSI Lens + LEAD Framework (7 Pillars)

Our AI systems are evaluated through comprehensive 7-pillar assessment:

**HSI Lens (Human-Centered Foundations):**
- **Human-First**: Prioritizing human empowerment and dignity
- **Social Good**: Benefiting communities and preventing harm
- **Intergenerational**: Considering long-term consequences

**LEAD Framework (Operational Excellence):**
- **Leadership**: Clear accountability when AI acts
- **Ethics**: Preventing harm before it scales
- **AI Strategy**: Aligning growth with business reality
- **Design with Inclusivity**: Who benefits and who is protected

### Governance

All AI systems undergo rigorous assessment and oversight through our governance structure.
Critical and High-risk systems require executive approval before deployment.

See [Governance](./governance.md) for details.

### Transparency Reports

- [Q4 2025 Report](./reports/2025-q4.md)

### Standards Alignment

We align with:
- NIST AI Risk Management Framework
- ISO/IEC 42001
- UNESCO Ethics of AI
- OECD AI Principles
- ESG Standards (Social Impact)
"""

    with open(output_path / "index.md", 'w') as f:
        f.write(index_content)

    console.print(f"[green]✓ Created: {output_path / 'index.md'}[/green]")
    console.print(f"\n[green]Trust Center documentation generated in: {output_path}[/green]\n")


def _display_assessment_result(result, format: str):
    """Display assessment result in specified format."""
    if format == "text":
        # Determine framework (3 or 7 pillars)
        has_lead = result.has_lead_assessment()
        framework_title = "HSI + LEAD Assessment Scores (7 Pillars)" if has_lead else "HSI Assessment Scores (3 Pillars)"

        # Create score table
        table = Table(title=framework_title, title_style="bold blue")
        table.add_column("Pillar", style="cyan", no_wrap=True)
        table.add_column("Score", style="magenta", justify="right")
        table.add_column("Status", style="green")

        # HSI Lens pillars
        table.add_row("[bold]HSI Lens[/bold]", "", "", style="dim")
        table.add_row("  Human-First", f"{result.scores.human_first:.2f}/100", _score_status(result.scores.human_first))
        table.add_row("  Social Good", f"{result.scores.social_good:.2f}/100", _score_status(result.scores.social_good))
        table.add_row("  Intergenerational", f"{result.scores.intergenerational:.2f}/100", _score_status(result.scores.intergenerational))

        # LEAD Framework pillars (if enabled)
        if has_lead:
            table.add_row("[bold]LEAD Framework[/bold]", "", "", style="dim")
            table.add_row("  Leadership", f"{result.scores.leadership:.2f}/100", _score_status(result.scores.leadership))
            table.add_row("  Ethics", f"{result.scores.ethics:.2f}/100", _score_status(result.scores.ethics))
            table.add_row("  AI Strategy", f"{result.scores.strategy:.2f}/100", _score_status(result.scores.strategy))
            table.add_row("  Design Inclusivity", f"{result.scores.design:.2f}/100", _score_status(result.scores.design))

        # Overall score
        table.add_row("", "", "", end_section=True)
        table.add_row("[bold]Overall Score[/bold]", f"[bold]{result.scores.overall:.2f}/100[/bold]", _score_status(result.scores.overall), style="bold")

        console.print(table)

        # Status
        status_style = "green" if result.passes() else "red"
        status_icon = "✓" if result.passes() else "✗"
        console.print(f"\n[bold {status_style}]{status_icon} Status: {result.status.value.upper()}[/bold {status_style}]")

        # High-risk review requirement
        if result.requires_high_risk_review():
            console.print(f"[bold yellow]⚠ HIGH/CRITICAL Risk System: Executive review required before deployment[/bold yellow]")

        console.print()

        # Issues
        if result.issues:
            console.print(Panel(
                "\n".join([f"• {issue}" for issue in result.issues]),
                title=f"[bold red]Issues Found ({len(result.issues)})[/bold red]",
                border_style="red"
            ))
            console.print()

        # Recommendations
        if result.recommendations:
            console.print(Panel(
                "\n".join([f"• {rec}" for rec in result.recommendations]),
                title=f"[bold yellow]Recommendations ({len(result.recommendations)})[/bold yellow]",
                border_style="yellow"
            ))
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
        has_lead = result.has_lead_assessment()
        framework_name = "HSI + LEAD (7 Pillars)" if has_lead else "HSI Only (3 Pillars)"

        with open(path, 'w') as f:
            f.write(f"{framework_name} Assessment Report\n")
            f.write(f"=" * 60 + "\n\n")
            f.write(f"System: {result.system.name}\n")
            f.write(f"Risk Level: {result.system.risk_level.value.upper()}\n")
            f.write(f"Deployment Stage: {result.system.deployment_stage}\n")
            f.write(f"Date: {result.timestamp}\n")
            f.write(f"\nScores:\n")
            f.write(f"  HSI Lens:\n")
            f.write(f"    Human-First: {result.scores.human_first:.2f}/100\n")
            f.write(f"    Social Good: {result.scores.social_good:.2f}/100\n")
            f.write(f"    Intergenerational: {result.scores.intergenerational:.2f}/100\n")

            if has_lead:
                f.write(f"\n  LEAD Framework:\n")
                f.write(f"    Leadership: {result.scores.leadership:.2f}/100\n")
                f.write(f"    Ethics: {result.scores.ethics:.2f}/100\n")
                f.write(f"    AI Strategy: {result.scores.strategy:.2f}/100\n")
                f.write(f"    Design with Inclusivity: {result.scores.design:.2f}/100\n")

            f.write(f"\n  Overall: {result.scores.overall:.2f}/100\n")
            f.write(f"\nStatus: {result.status.value.upper()}\n")

            if result.issues:
                f.write(f"\nIssues ({len(result.issues)}):\n")
                for i, issue in enumerate(result.issues, 1):
                    f.write(f"  {i}. {issue}\n")

            if result.recommendations:
                f.write(f"\nRecommendations ({len(result.recommendations)}):\n")
                for i, rec in enumerate(result.recommendations, 1):
                    f.write(f"  {i}. {rec}\n")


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
