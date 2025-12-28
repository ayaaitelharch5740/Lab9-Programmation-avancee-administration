import click
from db import get_conn

@click.group()
def cli():
    """CLI de gestion de la base universite"""
    pass


@cli.command()
@click.argument("intitule")
@click.option("--credits", default=3, help="Nombre de crédits")
def add_course(intitule, credits):
    """Ajouter un cours"""
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO COURS (intitule, credits) VALUES (%s, %s)",
        (intitule, credits)
    )
    conn.commit()
    click.echo(f"Cours '{intitule}' ajouté ({credits} crédits).")
    conn.close()


@cli.command()
def list_courses():
    """Lister les cours"""
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, intitule, credits FROM COURS")
    for row in cur.fetchall():
        click.echo(row)
    conn.close()


if __name__ == "__main__":
    cli()
