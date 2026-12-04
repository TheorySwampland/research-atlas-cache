# Three zero heights and the four directions of the angular form

The angular face with exterior height \(h_9=0\) has a triple-zero stratum \(h_7=h_8=0\). On a concrete reached patch its transverse real region has only two sides, but the radial residue of the normalized form has four poles in the direction coordinate. The two extra poles come from other genuine boundary patches of the **same angular face**, reached with different active lift bounds. They are not spurious poles that can be deleted from the form.

## Exact local region and its volume

Use the angular ray frame, \(h_6=1,\ h_9=0\), before dividing by the ray scale or using column 9 as a pivot. After removing common exterior shear, put \(P=s_7-h_7s_6,\ R=s_8-h_8s_6,\ S=s_9\). The three inside divided differences are \(T_1,T_2,T_3\). At strict positive inside quotient gaps and a nonzero inside rank-three ray, all source minors reduce to
\[
 h_7,h_8\ge0,\qquad T_1,T_2,T_3,P,R,S\ge0,\qquad M=h_7R-h_8P\ge0 .
\]
Indeed the six exterior pair minors are \(P,R,S,M,h_7S,h_8S\); the remaining possibly nonzero source minors factor as in the [double-height chart](interval-double-height.md). This description includes \(S=0\), without a column-9 pivot. Both heights are unchanged by lift translation. With alternating kernel signs, \(T_2,P,S\) have positive slopes and \(T_1,T_3,R\) negative on the open patch under discussion. In particular \(M\) is decreasing along the fiber for nonzero nonnegative heights. If \(L\) is the maximum of the three lower roots and is strictly below the minimum upper root, the extra condition for a lift is exactly \(M(L)\ge0\). This holds uniformly in an open set of transverse base data.

To recover the normalized angular form for positive heights, start with the [unit angular volume](interval-angular-base-volume.md). Its two exterior tests are \(j_1=P/h_7\) and \(j_2=M/(h_7h_8)\). At fixed heights, the change from \((P,R)\) to these two tests has determinant \(1/(h_7h_8)\). After wedging the angular base, the resulting scalar denominator is \(h_8 P M S T_1T_2T_3\); the homogeneous scale factor \(S\) is reinstated before the projective quotient. The contraction by the common scale can be done on any local positive gauge slice; the common tangential factor below is in one fixed frame. Write \(\tau=h_8/h_7\). Factoring \(h_7\) from \(M\), the radial logarithm \(d\log h_7\) has coefficient \(d\log\tau\) times the left contour for
\[
 \frac{dt}{T_1T_2T_3 P S(R-\tau P)}.
\]
This is the angular three-term contour on the reached sector, continued as a rational form on the projective direction line. Its orientation is fixed by the positive-slope left contour.

## A reached two-side corner with four oriented residues

Take \(m_2=m_3=m_4=4\), \(x=(0,1/4,1/2,3/4,1)\), inside last coordinates \(0,3,4,3,0\), and exterior \((h,s)\) columns \((1,0),(0,1),(0,2),(0,1)\). For the alternating binomial kernel the six affine tests are
\[
 (2-48t,\ 2+120t,\ 2-420t,\ 1+28t,\ 2-8t,\ 1+t).
\]
Here \(L=-1/60\) is the root of \(T_2\); the upper root is \(1/210\). The real wedge in the transverse slice is \(0\le h_8\le 4h_7\): at \(L\) the terms linear in \(h_7h_8\) from the shear cancel, so \(R(L)/P(L)=4\) in the homogeneous limiting test and the inequality is exactly \(M(L)=\frac{32}{15}h_7-\frac{8}{15}h_8\ge0\). The side \(h_8=0\) has an interval lift; the other side has a unique lift.

With the same stripped tangential frame, the three left contributions at \(\tau=0\) are \(125/422912,\ -343/3055104,\ 1/672246000\), in order \(T_2,P,S\). The residue at \(\tau=0\) is their sum \(7658531/41781376000\). The residues at \(\tau=4,-10/27,\infty\) are the negatives of the \(T_2,S,P\) contributions, respectively. The \(P\) term is constant before wedging \(d\log\tau\), so its second pole is at infinity, not a finite direction. The four residues sum to zero. In particular the two reached sides at this point have different residue magnitudes. A rule that retains only these two directions gives the wrong answer even though it retains the entire real angular sector.

## Where the extra directions are reached

The two extra poles are continuations of actual boundary patches rather than artifacts of a redundant inequality. In the same test chart, vary the reference exterior ordinates while keeping the inside coordinates fixed. Write \(t_0=-1/120\), where all three inside tests are strict, and keep \(s_6=0\) at the reference lift and \(s_8=2\).

* **The \(S\)-root branch.** Use reference \(s_7=1,\ s_9=1/120,\ h_7=1/1000\) and \(h_8=(62/23)h_7\). The lower root is \(L=t_0\) from \(S\), and \(P(L),R(L)>0\). Here \(M(L)=0\) because, independent of the shear, its coefficients are \(2-8t_0=31/15\) and \(1+28t_0=23/30\). The unique lift has column 9 zero and \(M=0\); decreasing \(h_8\) opens the interval and increasing it makes the lift impossible. The analytic equation \(M(t_S)=0\) is thus a real hypersurface on this patch. It is the same equation that limits to the direction \(-10/27\) at the original fixture.
* **The \(P\)-root branch.** Set reference \(s_7=7/30,\ s_9=1,\ h_7=0,\ h_8=1/1000\). Now \(L=t_0\) from \(P\), \(S(L),R(L)>0\), and \(M(L)=0\). The unique lift has column 7 zero. Moving \(h_7\) positive opens the interval and \(h_7<0\) is excluded by the three-inside minors. In general \(M(t_P)=h_7R(t_P)\), giving the height wall \(h_7=0\) and its direction at infinity.

In both cases the inequalities other than the displayed active tests are strict, so these are open facet patches in the angular real region, not isolated points. Both rank-four projected matrices remain regular when the corresponding source column vanishes; one can use a pivot other than \([1569]\) at the \(S\)-root collapse. The [exact replay](../script/check-interval-triple-height.py) checks all 126 source minors at the collapse fixtures and at their opened intervals, the ranks before and after projection, and all four directional residue coefficients. Thus the apparent mismatch is an explicit non-simple boundary situation. This establishes which local angular facets the extra directions belong to; it does not give global boundary recursion on the ambient amplituhedron.
