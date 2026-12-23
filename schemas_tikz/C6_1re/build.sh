set -e
for f in "$@"; do
 b=${f%.tex}
 pdflatex -interaction=nonstopmode -halt-on-error $f >/dev/null || { echo "ERREUR $f"; exit 1; }
 pdftocairo -svg $b.pdf img/$b.svg
 python3 - img/$b.svg <<'P'
import re,sys
p=sys.argv[1]; s=open(p).read()
def f(m):
    k,v,u=m.group(1),float(m.group(2)),m.group(3) or ''
    return f'{k}="{v*2.16:.2f}{u}"'
head=s[:s.index('>',s.index('<svg'))]
nh=re.sub(r'(width|height)="([\d.]+)(pt)?"',f,head)
open(p,'w').write(nh+s[len(head):])
vb=re.search(r'viewBox="([^"]+)"',nh).group(1); print(p,"viewBox",vb,"images",s.count('<image'))
P
 pdftocairo -png -r 110 -singlefile $b.pdf prev_$b
done
