import click
from core.logic import factorial, fibonacci, power
from core.models import MathRequest
from core.db import init_db, log_request, get_all_requests


@click.group()
def cli():
    """Math operations CLI."""
    pass


@cli.command()
@click.argument("n", type=int)
def fact(n):
    """Calculeaza factorialul lui N."""
    req = MathRequest(operation="factorial", value=n)
    result = factorial(req.value)
    log_request("fact", str(n), str(result))
    click.echo(f"Factorial({n}) = {result}")


@cli.command()
@click.argument("n", type=int)
def fib(n):
    """Calculeaza al n-lea numar Fibonacci."""
    req = MathRequest(operation="fibonacci", value=n)
    result = fibonacci(req.value)
    log_request("fib", str(n), str(result))
    click.echo(f"Fibonacci({n}) = {result}")


@cli.command()
@click.argument("base", type=float)
@click.argument("exp", type=int)
def pow(base, exp):
    """Calculeaza puterea base^exp."""
    req = MathRequest(operation="power", base=base, exponent=exp)
    result = power(req.base, req.exponent)
    log_request("pow", f"{base},{exp}", str(result))
    click.echo(f"{base}^{exp} = {result}")


@cli.command()
def history():
    """Afiseaza toate operatiile salvate in baza de date."""
    rows = get_all_requests()
    if not rows:
        click.echo("Nu exista inregistrari in baza de date.")
        return
    for row in rows:
        id_, op, input_data, result, timestamp = row
        click.echo(f"[{timestamp}] {op.upper()}({input_data}) = {result}")


if __name__ == "__main__":
    init_db()
    cli()
