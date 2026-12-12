# 平稳极大律的逐图样最优性

**条件证明，ising-c4-05。** 采用[周期稿](period.md)和[亚线性内接半宽下的局部改形 (1)–(2)](../obstacle/window.md)。本页容许任意平稳随机图，包括正概率有无穷深的列。不假设遍历、混合或已知的水平周期。结论只在真正取得最大比的平稳律上使用，另给近极值的一条概率界。

## 单位面积值

设 $h$ 取值于 $\mathbb N_0\cup\{\infty\}$，水平平移平稳。规定
$$
      L_a(h)=\lim_{N\to\infty} N^{-2} E B_a(h\mathbf1_{D_N}),
           \qquad D_N=[0,N)^2\cap\mathbb Z^2 .
$$
外部一律置零。由[负洞界 (1)、(4)、(5)](../cavity.md)，
$$
               L_a(h)\asymp E d_h(0),\qquad
               L_a(h)=\lim_{K\to\infty}L_a(h\wedge K).               \tag{1}
$$
这里 $a\in\mathbb N$ 是[周期稿](period.md)中的格胞放大倍数，常数一致。若 $E d_h(0)<\infty$，只需在有限方片先截深。单点 $d$ 不会因截出方片而增大。在细格各子站上 $d$ 至多 $a(d_h+1)$，$d_h=0$ 时仍为零。故由[截深 (4)](../cavity.md)，截断前后单位面积值之差一致上盖于
$$
 C_p E\!\left[d_h(0)\min\left(1,\frac{2d_h(0)}{K}\right)^{p-3}\right]
               \longrightarrow0,\qquad p>3 .
$$
有限截深用[周期 (3)](period.md)。若期望无穷，下盖由 $d_{h\wedge K}=d_h\wedge K$ 及单调性给出。因此[周期 (5)](period.md)最后一项可允许所有 $0<E d_h(0)<\infty$ 的平稳图。

## 每个固定点的增长

以下令 $E d_h(0)<\infty$，固定 $2/3<\alpha<1$，$Q_R(x)$ 表半宽 $R$ 的水平格方片。对 $R\ge1$ 有
$$
      \Pr\{\max_{Q_R(0)}d_h\ge R^\alpha\}
                       \le C R^{2-3\alpha} E d_h(0).
$$
发生此事时，由 $1$-Lipschitz 性，$Q_{2R}(0)$ 内至少 $cR^{2\alpha}$ 个位置的 $d_h$ 不小于 $R^\alpha/2$。对总和用 Markov 不等式即可。二幂 $R$ 可和，故几乎处处对每个 $x$ 都有某个有限 $K=K(h,x)$ 使
$$
            d_h(y)\le K(1+|y-x|_\infty)^\alpha\quad(\text{所有 }y).
                                                                       \tag{2}
$$

固定一个半宽 $A$ 的窗口，把 $Q_A(x)$ 内换成任意指定的 $v$，记为 $h[x:v]$。按[局部改形](../obstacle/window.md)定义
$$
 R_a(h,x,v)=\lim_{N\to\infty}
  [B_a(h[x:v]\mathbf1_{Q_N(x)})-B_a(h\mathbf1_{Q_N(x)})].
$$
在 (2) 下极限存在，与任意方片耗尽方式无关。将 (2) 及改形方片一起放大 $a$ 倍，在细格以 $a$ 为单位尺度使用该稿即可，常数不依赖 $a$。有限水平截断、再截深的极限也给出这些读数的可测性。

## 局部测试

设 $M=M_{a,b}$ 如[周期 (5)](period.md)，$0<L_b(h)<\infty$。若 $L_a(h)=M L_b(h)$，则几乎处处对所有 $x,A,v$，
$$
             \boxed{\qquad R_a(h,x,v)\le M R_b(h,x,v).\qquad}        \tag{3}
$$
$v$ 允许将原来的无穷深列填成有限深，或把有限深列挖到无穷深。对于同一 $x,A$，这样的 $v$ 总共可数。

更定量地，固定 $A,K$ 及 $0<\epsilon\le1$，令 $G_x$ 是 (2) 以该 $K$ 成立且存在 $v$ 使 (3) 左边比右边大至少 $\epsilon$ 的事件。存在 $\eta>0$ 使
$$
      \Pr(G_0)\le C_{K,A,\alpha}\,
              \epsilon^{-1-2/\eta}\,[M L_b(h)-L_a(h)].               \tag{4}
$$
$\eta$ 可依赖 $K,A,\alpha$ 和上游输入。若有多个合适的 $v$，用固定枚举中的首个。

证明先备一根不被替换的柱。对 $G_x$，取充分大且固定的 $J=J(K,A,\alpha)$，让 $K(1+J)^\alpha<J/4$，$J>4A+4$。在 $y=x+Je_1$ 用 (2)，得某个 $z_x$ 满足
$$
          A< |z_x-x|_\infty\le2J,\qquad h(z_x)\le J .
$$
只在相距至少 $D>10J$ 的好中心作改形，则所有这些柱都不会变。作完任意部分改形的图 $g$ 仍满足 $d_g(y)\le d_h(y)+4J$。确实，原见证柱若被某个窗口替换，可改用该处的 $z_x$。这一估计在水平截断后保持，因外部置零只会减小原高度。故在每个待改的好中心，改形以前的图仍满足 (2)，只把 $K$ 换成 $K+4J$。

取 $D\mathbb Z^2$ 在 $D_N$ 内距边至少 $D$ 的点。将 $h\mathbf1_{D_N}$ 在其中所有好中心依次改成选定模板。作到 $x$ 时，旧图和未截断的 $h$ 在 $Q_{D/2}(x)$ 内仍然一致。由[局部改形 (2)](../obstacle/window.md)，两图的 $R_a$ 差至多 $C_{K,A,\alpha}D^{-\eta}$，$R_b$ 同样。取 $D$ 为充分大常数乘 $\epsilon^{-1/\eta}$ 再取整。因 $M$ 有统一上盖，每步至少使 $B_a-MB_b$ 增加 $\epsilon/2$。最后的有限支撑表允许无穷深，由截深单调极限仍有 $B_a-MB_b\le0$。因此
$$
  0\ge E[B_a(h\mathbf1_{D_N})-M B_b(h\mathbf1_{D_N})]
             +\tfrac12\epsilon\,\#\{\text{可选中心}\}\Pr(G_0).
$$
除以 $N^2$ 再送 $N\to\infty$，得 (4)。用可数的 $K,A,\epsilon^{-1}\in\mathbb N$ 以及 (2) 即得 (3)。这里没有把两份发散的全平面容量直接相减。

若取两条共同子列使每个有限支撑整数模板上的 $B_a,B_b$ 各自收敛，可先把这些有限模板的极限作为两份容量使用。对固定水平支撑的无穷深模板，按[截深代价](../cavity.md)一致逼近。增长图上的 $R$ 由[局部改形](../obstacle/window.md)一致逼近，平稳单位面积值由 (1) 及[周期 (3)](period.md)一致逼近。因此 (3)–(4) 的证明也适用于这两份极限容量，$M$ 改取它们在全部有限模板上的最大比上确界。仍须另证存在取得此比的非零平稳律，或排除有关的近极值律。
