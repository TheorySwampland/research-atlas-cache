# The shrinking common-triple lift is an exact tetrahedron

Near the [common-triple fusion](common-triple-fusion-cone.md), the apparent cut box in the lift is an ordered simplex. This holds for the full small positive lift, not just its first-order model, uniformly as the three target directions approach a wall from the interior. It gives the unit relative fiber form; it does not equate that form with the ambient ridge residue.

## The two triple tests give a total order

Use the anchor basis \(k_1=e_1,\ k_2=e_6,\ k_3=v=e_1-s e_2\), with \(s=[156]/[256]\). Its volume \(V=\det(k_1,k_2,k_3)\) is positive. Write \(D=\sum D_i k_i\) with \(D_i>0\), \(T=\sum D_i x_i k_i\). All triples \((D,e_i,e_j)\), \(i<j\), are positive. Thus in the oriented two-dimensional quotient by \(D\), the projected \(e_i\) are in increasing order and each intermediate \(e_i\) is a positive combination of the projections of \(e_1,e_6\) (use the two endpoint determinants). Hence \(S_j=\det(T,D,e_j)\ge0\) is equivalent to \(S_1,S_6\ge0\). Explicitly
\[
 S_1=VD_2D_3(x_2-x_3),\qquad S_6=VD_1D_3(x_3-x_1).
\]
Together with \(T\in K_0\) the lower bounds are \(0\le x_1\le x_3\le x_2\).

## One upper bound dominates the others

Keep \(\eta_j=\kappa_{j+3}\). At each anchor pair \((1,2),(1,6),(5,6)\) the upper bound is \(x_i+C_i\le1\), with \(i=2,3,1\), respectively, and
\[
 C_i=\frac{\eta_m S_l-\eta_l S_m}{L_{lm}(D)}\ge0 .
\]
Put \(y_1=x_1,\ y_2=x_3-x_1,\ y_3=x_2-x_3\). Using \(e_2=(e_1-v)/s\) and \(S_v=-(D_1S_1+D_2S_6)/D_3\),
\[
 C_2=a y_2+b y_3,\qquad
 a=-\eta_1D_1,\quad b=s\eta_2D_3-\eta_1(D_1+D_3).
\]
In the middle equation \(C_3=-\eta_1D_1 y_2+\eta_6D_2 y_3\). Thus \(x_2+C_2-(x_3+C_3)= (1+b-\eta_6D_2)y_3\ge0\) near the apex, including arbitrarily small ratios among the positive \(D_i\). For the first equation use \(e_5=f e_6-g v\), with \(g>0\) because \(\det(e_1,e_5,e_6)>0\). Now \(L_{56}(D)=gVD_1\) and the same quotient relation gives
\[
 C_1=\eta_6D_2 y_3+
 \bigl[(\eta_6f-\eta_5)D_3/g+\eta_6D_2\bigr]y_2 .
\]
Therefore \(|C_1|\le O(\max_i D_i)(y_2+y_3)\) uniformly, and \(x_2+C_2-(x_1+C_1)\ge0\) for sufficiently small \(D\). All nonconsecutive pair tests follow as in the strict exterior lemma. Indeed the resulting simplex already implies \(0\le T\le D\) in anchor coordinates, so the translated exterior stays strictly positive, and the same three-pair argument is valid there.

The complete lift is consequently the exact tetrahedron
\[
 y_i\ge0,\qquad y_1+(1+a)y_2+(1+b)y_3\le1.
\]
The smallness threshold can be chosen uniformly over \(D_i>0\) independently of their ratios, locally in the strict exterior anchor. The closure at any one \(D_i=0\) requires a different coordinate chart since \(x_i\) divides by \(D_i\).

## The four walls are cyclic source minors

In the rotated nine-label matrix, the four defining face equations are represented by \(1289,1239,1234,2345\), respectively in order \(y_1,y_2,y_3,1-x_2-C_2\). The first is the \((5,6)\) exterior pair for the first inside difference. The two middle faces are the three-inside minors against the last and the first exterior column. The last is the \((1,2)\) exterior pair for the second inside difference. All four are cyclic minors; the other cyclic factors on the source are either strict or identically zero on the exterior rank-three constraint. The identification isolates the relevant source factors for the subsequent ridge pushforward, but the common tangential normalization of that pushforward still needs to be computed.

## Unit relative form

At fixed target data, scale the second and third coordinates by \(1+a,1+b\). Both constants are positive and the change gives the standard simplex. The normalized relative form in the \(dy_1\wedge dy_2\wedge dy_3\) orientation is
\[
 \frac{dy_1\wedge dy_2\wedge dy_3}
 {y_1y_2y_3[1-y_1-(1+a)y_2-(1+b)y_3]} .
\]
The two positive rescaling factors cancel between the numerator and the first three pole factors. The [exact replay](../script/check-common-triple-fiber-simplex.py) compares the three upper bounds, checks all 126 source minors and projected rank at all four vertices and a strict interior point, and checks that increasing a coordinate through the last wall gives a negative source minor. The relative simplex normalization is independent of the still-open comparison with the target common-triple ridge form.
