from typing import List, Dict, Any, TYPE_CHECKING
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich import box

if TYPE_CHECKING:
    from alert_engine import Alert, RiskLevel

console = Console()

def print_alert_table(alerts) -> None:
    """打印告警表格"""
    if not alerts:
        console.print(Panel("[green]✓ 未检测到告警[/green]"))
        return

    table = Table(title="抗菌药物DDD-院感先行预警报告", box=box.ROUNDED)
    table.add_column("部门", style="cyan")
    table.add_column("日期", style="yellow")
    table.add_column("风险等级", style="bold")
    table.add_column("告警信息", style="white")

    risk_colors = {
        'low': "green",
        'medium': "yellow",
        'high': "red",
        'critical': "bold red"
    }

    for alert in alerts:
        risk_str = f"[{risk_colors.get(alert.risk_level.value, 'white')}]{alert.risk_level.value.upper()}[/{risk_colors.get(alert.risk_level.value, 'white')}]"
        table.add_row(alert.department, alert.date, risk_str, alert.message)

    console.print(table)
    console.print(f"\n[bold]共检测到 {len(alerts)} 条告警[/bold]")

def print_summary(ddd_data: List[Dict[str, Any]], anomaly_count: int) -> None:
    """打印摘要信息"""
    total_records = len(ddd_data)
    depts = len(set(r['department'] for r in ddd_data))

    console.print(Panel.fit(
        f"[bold]抗菌药物DDD-院感先行预警摘要[/bold]\n\n"
        f"总记录数: {total_records}\n"
        f"涉及部门数: {depts}\n"
        f"异常检测数: {anomaly_count}",
        title="概览",
        border_style="blue"
    ))

def print_department_details(ddd_data: List[Dict[str, Any]]) -> None:
    """打印各科室详情"""
    depts = sorted(set(r['department'] for r in ddd_data))

    for dept in depts:
        dept_data = [r for r in ddd_data if r['department'] == dept]
        dept_data.sort(key=lambda x: x['date'])

        latest = dept_data[-1] if dept_data else {}
        avg_ddd = sum(r['ddd_value'] for r in dept_data) / len(dept_data) if dept_data else 0

        console.print(Panel(
            f"[cyan]最新DDD:[/cyan] {latest.get('ddd_value', 0):.2f}\n"
            f"[cyan]历史均值:[/cyan] {avg_ddd:.2f}\n"
            f"[cyan]记录数:[/cyan] {len(dept_data)}",
            title=f"[bold]{dept}[/bold]",
            border_style="cyan"
        ))