"""Command line interface for dawn-horizon."""
import click


@click.group()
def main():
    """sunrise time calculator and daylight planning toolkit"""


@main.command()
def version():
    """Print version."""
    click.echo("dawn-horizon 0.4.1")


if __name__ == "__main__":
    main()
