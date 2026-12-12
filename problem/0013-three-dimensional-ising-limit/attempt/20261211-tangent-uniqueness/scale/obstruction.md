# 单靠正场二点与标量磁压还允许对数周期

以下是连续空间上的一组函数，用于检验[正场谱](spectrum.md)能否只凭若干一、二点性质推出选择。它没有给出 Ising 格 Gibbs 态，也没有规定哪一族非均匀场高阶磁矩。尤其不构成原问题的反例。

取 $1<p<3/2$ 和充分小的 $\epsilon>0$。用逆长度 $u>0$ 作参数，定义
$$
 Z(u)=u^p[1+\epsilon\cos(\log u)],\qquad
 M(u)=\sqrt{Z(u)},\qquad
 C_u(x)=\int_u^\infty e^{-v|x|} Z'(v)\,dv .
$$
令 $G=C_0$，$\mathcal X(u)=\int_{\mathbb R^3}C_u(x)\,dx$。再置
$$
 H(u)=\int_0^u \frac{M'(v)}{\mathcal X(v)}\,dv,\qquad
             m(H(u))=M(u),\qquad \Gamma_{H(u)}=C_u .
$$
$H$ 是 $(0,\infty)$ 到自身的严格递增双射。这里 $Z$ 表示磁化平方，连续场的磁化无上限。

## 谱、融合与标量一致性

$Z',Z''$ 严格正。记 $r=|x|$，则
$$
 \begin{aligned}
 C_u(x)&=\frac{Z'(u)e^{-ur}+\int_u^\infty e^{-vr}Z''(v)\,dv}{r},
 \\
 \mathcal X(u)&=8\pi\int_u^\infty Z'(v)v^{-3}\,dv\asymp u^{p-3},
 \qquad H(u)\asymp u^{3-p/2}.
 \end{aligned}
$$
故每个截断二点均为正 Yukawa 混合，具有平面反射正性。$u>0$ 时有真正的正质量隙，且 $\int |x| C_u(x)\,dx\asymp\mathcal X(u)/u$。有 $\chi(h)=m'(h)=\mathcal X(u)$、$R=(hm)^{-1/3}\asymp1/u$。写 $Q_h(x)=\Gamma_h(x)+m(h)^2$。在每个 $r>0$，
$$
  0\le Q_h(x)-G(x)
      =\int_0^u(1-e^{-vr})Z'(v)dv
      \le m(h)^2\min(1,ur).
$$
这给短距正幂融合和 $\lim_{x\to0}(G(x)-\Gamma_h(x))=m(h)^2$。而且
$$
   -\frac{\partial_h\Gamma_h(x)}{2m(h)\chi(h)}=e^{-u|x|},\qquad
      \Pi_h(k)=\frac{8\pi u}{(u^2+|k|^2)^2}.
$$
于是外场增加时截断协方差在半正定序下减小，谱分解对每个 $k\ne0$ 有 $\widehat G(k)=\int_0^\infty\Pi_{h(z)}(k)\,dz$，其中 $z=m(h)^2$。$R^{-3}\Pi_h(v/R)$ 满足[逐频上下盖](local-field.md)与 Lipschitz 界。

同时
$$
    G(x)=r^{-p}\left[
      \Gamma(p+1)+\epsilon\operatorname{Re}\{\Gamma(p+1+\mathrm i)r^{-\mathrm i}\}
                          \right] .                                 \tag{1}
$$
右边用 Euler 的 Gamma 函数。调制项非零，所以 $G$ 不正则变化。其在半径 $r$ 以内的积分与平方积分分别同阶于 $r^{3-p}$ 和 $r^{3-2p}$，任意两个半径间的严格幂比较均成立。$\Pi_h$ 在标度 $R$ 下同样有永久的变化。事实上 $uR$ 是 $\log u$ 的周期函数，若为常数，则 $R^{-3}\Pi_h(0)=-h\chi'(h)/(2\chi(h))$ 为常数。于是 $\chi$ 和 $m$ 均为纯幂，再由 $H(u)M(u)\propto u^3$ 得 $Z(u)$ 为纯幂，矛盾。

## 场强平方上的完全单调性

这个例子还具有正的标量 Lee–Yang 积分表示。准确地说，以 $s=h^2$ 为变量，$m(h)/h$ 和 $\chi(h)$ 都是 Stieltjes 函数，$\Gamma_h(x)$ 和 $\partial_s Q_h(x)$ 对每个 $x\ne0$ 也完全单调。以下检验小调制不会破坏这些全阶符号。

先用一个初等事实。设 $-1<\theta<0$，且 $f(s)=s^\theta A(\log s)$，其中 $A$ 在闭条带 $|\operatorname{Im}w|\le\pi+\rho$ 的邻域全纯，实轴上实值，在条带上一致为 $c+O(\epsilon)$，$c>0$ 固定。则充分小 $\epsilon$ 时，$f$ 为 Stieltjes 函数。采用主值对数延至切平面，绕负半轴用 Cauchy 公式得
$$
     f(s)=\frac1\pi\int_0^\infty
                         \frac{-\operatorname{Im} f(-x+\mathrm i0)}{s+x}\,dx .
$$
大小圆弧因 $-1<\theta<0$ 均无贡献，分子等于 $x^\theta[-c\sin(\pi\theta)+O(\epsilon)]$，严格正。若 $0<\theta<1$，则对 $f'$ 使用同一事实，导数的周期因子用稍窄条带上的 Cauchy 估计。

置 $w=\log u$、$a=3-p/2$。在任意预定有限宽度的条带上，只须先取 $\epsilon$ 充分小，就有
$$
 M(e^w)=e^{pw/2}A(w),\quad
 \mathcal X(e^w)=e^{(p-3)w}D(w),\quad
 H(e^w)=e^{aw}B(w),
$$
其中 $A,D,B$ 都是全纯的 $2\pi$ 周期函数，分别一致为正常数加 $O(\epsilon)$。前两项直接按定义展开，最后一项由
$$
    B(w)=\int_0^\infty e^{-at}
            \frac{(p/2)A(w-t)+A'(w-t)}{D(w-t)}\,dt
$$
得到。设 $\ell=\log s$。反演关系 $w=(\ell-2\log B(w))/(2a)$ 在 $|\operatorname{Im}\ell|\le\pi+1$ 上有全纯解，其与 $\epsilon=0$ 时仿射解之差一致为 $O(\epsilon)$。确实，先使 $w$ 条带容纳该仿射解及半径一的圆盘，再缩小 $\epsilon$，右边在这些盘上一致自映且导数为 $O(\epsilon)$，迭代收敛即可。

因此作为 $s$ 的函数，以下五项分别为纯幂乘满足上述条带条件的正常数扰动，
$$
\begin{array}{c|c}
 \text{函数} & \text{幂指数}\\ \hline
 u(s)& 1/(6-p)\\
 z(s)=Z(u(s))&p/(6-p)\\
 m(h)/h,\ \chi(h)&(p-3)/(6-p)\\
 z'(s)u(s)&(p+1)/(6-p)-1
\end{array}
$$
前两行的导数以及后两行本身均为 Stieltjes 函数。特别地，$u$ 非负且导数完全单调，故 $e^{-t u(s)}$ 对任意 $t\ge0$ 完全单调，也可逐阶求导检验。最终
$$
 -\partial_s\Gamma_h(x)=z'(s)e^{-u(s)r},\qquad
  \partial_s Q_h(x)=z'(s)u(s)\int_0^r e^{-u(s)t}\,dt
$$
均完全单调。$m(h)/h$ 的 Stieltjes 测度在正半轴，按 $x=y^2$ 换元即给标量磁化的正 Lee–Yang 积分表示。该性质本身不主张有一份完整自旋测度实现这些函数。式 (1) 因而排除了仅从上述标量、反射和双侧谱界推出二点选择的论证。
