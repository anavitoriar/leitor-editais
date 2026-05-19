import argparse
from rich.console import Console
from rich.panel import Panel

from app.pdf_reader import extract_text_from_pdf
from app.analyzer import analyze_edital
from app.exporter import export_to_json

console = Console()


def main():
    parser = argparse.ArgumentParser(
        description="Leitor inteligente de editais em PDF"
    )

    parser.add_argument(
        "--file",
        required=True,
        help="Caminho do arquivo PDF do edital"
    )

    parser.add_argument(
        "--output",
        default="output/analise_edital.json",
        help="Caminho do arquivo JSON de saída"
    )

    args = parser.parse_args()

    console.print(Panel("Leitor de Editais iniciado", title="Sistema"))

    text = extract_text_from_pdf(args.file)

    if not text.strip():
        console.print("[red]Não foi possível extrair texto do PDF.[/red]")
        return

    analysis = analyze_edital(text)

    export_to_json(analysis, args.output)

    console.print("[green]Análise concluída com sucesso![/green]")
    console.print(f"Resultado salvo em: {args.output}")


if __name__ == "__main__":
    main()