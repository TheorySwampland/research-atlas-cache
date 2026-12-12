"""Assemble a freestanding paper from the pinned local predecessor and new sections."""
from pathlib import Path
from subprocess import check_output, run
from shutil import copyfile
from zipfile import ZipFile, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
src = root / 'paper'
dest = root / 'tmp' / 'source'
dest.mkdir(exist_ok=True, parents=True)
rev = 'b70dac2fe7f9283ad3f8e57bc2a0a178a962e002'
old = 'problem/0013-three-dimensional-ising-limit/attempt/20261211-critical-magnetic-path/paper/'


def original(name):
    return check_output(['git', 'show', f'{rev}:{old}{name}.tex'], cwd=root, text=True)


def write(name, text):
    (dest / f'{name}.tex').write_text(text)


for name in ('reflection', 'domain', 'fourth', 'annulus', 'property'):
    write(name, original(name))
write('scale', original('scale').split(r'\subsection{A sequence')[0])
write('energy', original('energy').replace('and proves Theorem', 'and establishes the bound $B_R\\le C J_R$ in Theorem'))
write('reference', original('reference').replace(r'\end{thebibliography}', r'''
\bibitem{GHS} R. B. Griffiths, C. A. Hurst and S. Sherman.
\emph{Concavity of magnetization of an Ising ferromagnet in a positive external field}.
Journal of Mathematical Physics \textbf{11} (1970), 790--795.
\end{thebibliography}'''))
field = original('field')
field = field.replace('the selected sufficiently large radii','all sufficiently large real radii')
field = field.replace('A common limiting field and a separated witness','The limiting fields')
field = field.replace(r'First take any nonzero $f\ge0$ in $C_c^\infty(\R^3)$. ', '')
field = field[:field.index(r'\paragraph{Selecting')] + field[field.index(r'\paragraph{Tightness'):]
field = field[:field.index('and \\eqref{eq:witness} persists')] + r'''and \eqref{eq:mixedpointwise} divided by the square of \eqref{eq:variance} gives the strict joint deficit. This requires no choice of subsequence depending on the four tests.
\end{proof}
'''
write('field', field)
capacity = original('capacity')
charge = capacity[:capacity.index('If there is no such $i$')]
charge = charge.replace(r'On the sequence \eqref{eq:record}, any fixed', r'There exists a sequence of pairs as in \eqref{eq:record} with $\delta_R\to0$ and $R/r\to\infty$ on which every fixed')
charge = charge.replace('Use the same radii for the entire set.', r'''Use the same radii for the entire set. Take $\alpha,c$ small enough for both Lemmas~\ref{lem:tail} and \ref{lem:boxhit}, independently of $\delta$. For pairs in \eqref{eq:record}, choose $L_\delta\ge\max(16,r_{\min},L_{K_\delta})$ large enough for the latter lemma. From now on truncate the list at the largest $N$ with $r_N\ge L_\delta r$. We take $R/r$ large enough that $N\ge2$.''')
write('charge', charge)
for path in src.glob('*.tex'):
    copyfile(path, dest / path.name)
run(['latexmk', '-norc', '-pdf', '-halt-on-error', '-interaction=nonstopmode','ising.tex'], cwd=dest, check=True)
out = root / 'output'
(out / 'pdf').mkdir(exist_ok=True, parents=True)
copyfile(dest/'ising.pdf', out/'pdf'/'ising.pdf')
with ZipFile(out/'source.zip','w',ZIP_DEFLATED) as z:
    for p in sorted(dest.glob('*.tex')):
        z.write(p, 'ising/'+p.name)
