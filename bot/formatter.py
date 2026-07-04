import sys
from .models import OrderRequest, OrderResponse

try:
    from rich.console import Console
    from rich.table import Table
    from rich.text import Text
    from rich import box
    RICH_AVAILABLE = True
    console = Console()
except ImportError:
    RICH_AVAILABLE = False

def print_order_summary(request: OrderRequest):
    if RICH_AVAILABLE:
        table = Table(title="Order Summary", title_justify="left", title_style="bold", box=box.SIMPLE)
        table.add_column("Field", style="bold")
        table.add_column("Value")
        table.add_row("Symbol", request.symbol)
        table.add_row("Side", request.side.value)
        table.add_row("Type", request.order_type.value)
        table.add_row("Quantity", str(request.quantity))
        if request.price:
            table.add_row("Price", str(request.price))
        console.print(table)
        console.print("\nSubmitting order...\n", style="dim")
    else:
        print("\n==================================================")
        print("Order Summary")
        print("==================================================")
        print(f"Symbol      : {request.symbol}")
        print(f"Side        : {request.side.value}")
        print(f"Type        : {request.order_type.value}")
        print(f"Quantity    : {request.quantity}")
        if request.price:
            print(f"Price       : {request.price}")
        print("\nSubmitting order...\n")

def print_success(response: OrderResponse):
    if RICH_AVAILABLE:
        console.print("[bold green]✓ Order Executed[/bold green]")
        table = Table(show_header=False, box=box.SIMPLE)
        table.add_column("Field", style="bold")
        table.add_column("Value")
        table.add_row("Order ID", str(response.order_id))
        table.add_row("Status", response.status)
        table.add_row("Executed Qty", str(response.executed_qty))
        table.add_row("Average Price", str(response.average_price))
        table.add_row("Execution Time", f"{response.execution_time_ms:.2f} ms")
        console.print(table)
    else:
        print("✓ Order Executed\n")
        print(f"Order ID       : {response.order_id}")
        print(f"Status         : {response.status}")
        print(f"Executed Qty   : {response.executed_qty}")
        print(f"Average Price  : {response.average_price}")
        print(f"Execution Time : {response.execution_time_ms:.2f} ms")
        print()

def print_error(reason: str):
    if RICH_AVAILABLE:
        console.print(f"[bold red]✗ Order Failed[/bold red]\n\nReason: {reason}\n")
    else:
        print("✗ Order Failed\n")
        print(f"Reason: {reason}\n")
