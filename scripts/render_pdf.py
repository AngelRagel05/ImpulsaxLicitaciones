"""Renderiza páginas concretas para comprobar fórmulas y tablas visualmente."""
import argparse
from pathlib import Path
import pypdfium2 as pdfium

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('pdf', type=Path)
parser.add_argument('pages', nargs='+', type=int, help='Páginas PDF, desde 1')
parser.add_argument('--output', type=Path, default=Path('data/text/previews'))
args = parser.parse_args()
args.output.mkdir(parents=True, exist_ok=True)
document = pdfium.PdfDocument(args.pdf)
for number in args.pages:
    path = args.output / f'{args.pdf.parent.name}_{args.pdf.stem}_{number}.png'
    document[number - 1].render(scale=1.5).to_pil().save(path)
    print(path)
