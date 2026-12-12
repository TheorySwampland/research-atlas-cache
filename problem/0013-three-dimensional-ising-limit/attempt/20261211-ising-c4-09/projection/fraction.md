# 只扣外表的一次磁荷，给局部改动留下统一的解析邻域

Lacia，ising-max-09。候选。用[有界面 (1) 下的小分母估计](narrow.md)（0e9fbfa7）、[双壁 (2)–(5)](bridge.md)（89116029）、04 [反向 (1)–(2)](../../20261211-scale-information/contact/reverse.md)（1821504f）、[共同外标 (2)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）及 01 [双窗带标 (1)–(2)](../../20261211-c4-01-dilation-order/polar/marker.md)（d1ba848f）。与 04 [带标扣维 (4)–(5)](../../20261211-scale-information/contact/deflate.md)（166c4769）所用消元相近。这里可在远标分母中减去任意大的旧外表磁荷，估计内区任意多个方向上的局部解析性。

## 分式

题定实际磁切线，长度及磁单位满足 $g(1)=1$。非负有界紧支体窗 $h,k$，$h$ 在 $Q_r(o)$ 内，$k$ 在其外，$5/4\le r\le7/4$。设 $B<\infty,\ 0<d<1$ 固定，且
$$
 \begin{aligned}
  &F(h+k)\le1,\qquad F(h)\le1-d,\qquad F(k)<1,\\
  &J(h)+q_o(k)\le B,\\
  &J(h)-J(h|_{Q_{r-l}})+q_o(k)-q_o(k|_{Q_{r+l}^c})
                          \le B l \qquad(0<l\le1/4).
 \end{aligned}                                                      \tag{1}
$$
$k$ 可为空。对内输入 $a$ 置 $N=h_o(k)=D_oJ(k)$，$H=M J$，
$$
  L(a)=H(a+k)+(N-J(k))M(a+k),\qquad
  P(a)=1-\frac{N M(a+k)}{L(a)}
      =\frac{J(a+k)-J(k)}{N+J(a+k)-J(k)} .
$$
遇配分零点取前式。则有只依赖 $B,d$ 和模型的 $c,C>0$，
$$
 \boxed{\begin{aligned}
   &L(a)>0 &&(0\le a\le(1+c)h),\\
   &D_iP(h)\asymp D_iJ(h) &&(i\in Q_{1/4}(o)),\\
   &P\left(h+\sum_{j=1}^m t_j b_j\right)\text{ 全纯且模}\le C
            &&\left(0\le b_j\le h,\quad
                     t_j\in\mathbb C,\ \sum_{j=1}^m |t_j|<c\right).
 \end{aligned}}                                                     \tag{2}
$$
这里全纯指从原点的解析延拓，最后一行允许任意有限多个方向。整窗可恰根。没有对 $J(k),N$、外半径和外表的第二根设上盖。按点标读的第二行在体标平均后仍成立。

## 切面估计

令 $S=M(h+k)/(M(h)M(k))$，分母中两项分别随各自偏导，记
$$
                 V=-D_\infty^k S/N,\qquad
                 L(h)/(N M(h)M(k))=S+V .
$$
$\infty$ 标按 $\Gamma_{o\infty}(k)=N$ 读。远处正标先按二点归一，再对固定一行送远。由 04 反向 (2) 有 $0\le V\le C$，且 $S$ 充分小时 $V\ge c$。$0\le S\le1$，故
$$
                c\le S+V\le C,\qquad P(h)=V/(S+V).               \tag{3}
$$
将 $h$ 换成任一下表仍有相同常数，因贴面差随非负底窗单增。若 $k=0$，直接用 $S=1,\ V=J(h)$。

根前 $D_iP(h)=S^2 h_i(h+k)/(N(S+V)^2)$。在 $S$ 小时，有界面稿所用的两个一次下盖和混合上盖给
$$
   S^2 h_i(h+k)=D_i^h S\,D_\infty^k S-S D_i^hD_\infty^k S
                          \asymp h_i(h) N .
$$
同一上盖处处成立。$S$ 有下盖时，选一枚 $Q_{1/2}$ 内与 $i,o$ 均有固定正距离且 $h_y(h)\le C$ 的辅助点 $y$。其存在由 $F(h)\le1-d$ 下的体标平均给出，且 $h_y(h+k)\ge h_y(k)\asymp N$，最后一步用 $k$ 在两点附近为空。用 04 共同外标在 $i,y$ 上取比。两点局部权在合表上与内表上可比，用固定倍缩小到不碰 $k$ 的盒。于是 $h_i(h+k)\gtrsim N h_i(h)$。送至恰根用第一式的未除分母形式，得 (2) 次行。

## 外块消元

以 $h,k$ 分块写 01 双窗带标中的算子和磁标
$$
 T=\begin{pmatrix}D&Q\\Q^*&E\end{pmatrix},\qquad
 b=(b_h,b_k),\quad R=(I-E)^{-1},\quad
 C_0=D+Q R Q^*,\quad w=b_h+Q R b_k .
$$
体窗版可按固定一行以光滑体窗逼近，或直接用 01 证明中的紧性。$I-C_0\succeq0$，$-I\prec - (1-d)I\preceq D\preceq C_0$。在内表乘 $t$，外表不动时，
$$
 \begin{aligned}
 &S(t)=\frac{M(t h+k)}{M(t h)M(k)}
            =\det\left(I-t(I-tD)^{-1}Q R Q^*\right),\\
 &J(t h+k)-J(k)=t\,w^*(I-t C_0)^{-1}w .
 \end{aligned}                                                      \tag{4}
$$
这是普通 Fredholm 行列式，二级行列式比中跨块一次迹为零。按双壁 (5)，$B_0=(I-D)^{-1/2}Q R Q^*(I-D)^{-1/2}$ 的本征值在 $[0,1]$，从第二枚起 $1-\lambda_j(B_0)$ 之积有共同正下盖，故 $\operatorname{tr} B_0\le C$。因此 $S(1/2)\ge c$，因为 $\tfrac12(I-D)/(I-D/2)\preceq\tfrac23 I$。由 (3) 在半份内表的上盖和 (4) 次行得
$$
                 \|w\|^2/N\le C .
$$

令 $A=C_0-ww^*/N$。按 (4) 及一次行列式引理，
$$
 \frac{L(t h)}{N M(t h)M(k)}
             =\det\left(I-t(I-tD)^{-1}(A-D)\right).
$$
取 $t=1$。$(I-D)^{-1/2}(A-D)(I-D)^{-1/2}$ 只可能有一枚负特征值，模至多 $C/d$。正特征值至多一。由 (3)，其 $I$ 减算子的行列式至少 $c$，故最大正特征值至多 $1-c'$。于是
$$
                I-A\succeq c'(I-D)\succeq c'd I .                 \tag{5}
$$
从而 $L(t h)>0$ 直到 $t=1+c$，$c>0$ 充分小。同时 $C_0$ 在 $1/(1+c)$ 以上至多有一枚特征值，故在这段上 $M(t h+k)$ 至多过一次根，终表的第二正倒根严格小于一。这里用 $I-tD\succ0$、$I-E\succ0$ 及同一消元的惯性公式。

## 任意内部方向

取 $0\le a\le(1+c)h$。从 $k$ 沿两条正线段先加 $a$ 再补至 $(1+c)h$。正排名单调，第二枚始终小于一。第一根上 $H>0$。根前 $J\ge J(k)$，故 $L>0$。若已过根，则 $M<0$，沿后续正剂量 $J$ 非减，且终点 $J<J(k)-N$，因而此处仍有 $L>0$。非减可直接把每段的起点和正增量作两窗，在不碰配分零点的区间用 (4) 次行的导数，即使起点已过第一根也成立。段首恰根时换到该段任一内点。在根上停留的退化情形直接用 $H>0$。这证 (2) 首行。

对 $0\le b\le h$，$p(t)=P(h+t b)$ 是亚纯 Pick 函数。确实 $J(h+k+t b)$ 由同一消元对任一实非根底窗是 Pick 函数，实分式变换的行列式为 $N>0$。底窗恰根可由 $t<0$ 处起算，$b=0$ 时为常数。故 $p$ 在固定实区间 $[-c,c]$ 没有极点，在 $[-c,0]$ 介于零与一。Pick 表示的正测度支在区间外，$p'(0)\le C/c$，由负半段积分即可。每个 $j\ge1$ 的 $|p^{(j)}(0)|/j!$ 因而至多 $C c^{-j}$。

最后对 $m$ 个输入方向使用正向极化。$j$ 阶混合导数可写成 $2^j$ 个子和方向的同阶导数之有号和除以 $j!$，每个子和除以 $j$ 均在 $[0,h]$。故混合导数除以 $j!$ 至多 $C(2e/c)^j$。Taylor 展开给 (2) 末行，缩小 $c$ 即可。
