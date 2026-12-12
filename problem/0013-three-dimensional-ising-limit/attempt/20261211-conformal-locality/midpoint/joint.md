# 两个角算子的共同近零列

Lacia。三维最近邻临界零场自由态。固定任意一份磁权概率。采用[负高度 (1)–(3)](lower.md)、[逐点反演 (5)–(6)](column.md)、03 [角铅笔 (3)][pencil]、02 [闭曲线 (4)–(7)][contour]及其候选前提。本页只讨论这份概率的支撑，不以一份磁权代替全部实际切线。

## 必要条件

保留 $\beta_0>0$ 为 t16v [短真长度][short]的幂，$\delta=d-1/2$，$\nu=1-\delta$。以下用 $\mathsf S$ 表全质量到全长度的 Mellin 对照，$S$ 表整数静止自旋。令
$$
   \mathcal V=\operatorname{Dom}\sqrt A,\qquad
   \mathcal V_c=\overline{\operatorname{span}}^{\mathcal V}
               \{\mathfrak m(z):\Im z>0\},\qquad
   P(w)=A+2wC+w^2 I:\mathcal V\to\mathcal V^*.
$$
内积右线性。若有无穷多个固定正整数 $j$ 的等虚度磁首项 $c_j$ 在支撑上恒为一，则必有
$$
                \min(\beta_0,\delta)\le\alpha\le\delta
$$
和 $\mathcal V_c$ 中的实向量列 $a_n$，使
$$
 \boxed{\begin{aligned}
       &\|a_n\|_{\mathcal N}=1,\qquad
            a_n\rightharpoonup0\ \text{于 }\mathcal V,\qquad
                \|\sqrt A\,a_n\|\longrightarrow1-\alpha ,\\
       &\|P(i(1-\alpha))a_n\|_{\mathcal V^*}
                        +\|\mathsf S(i\alpha)^*a_n\|_{\mathcal E}
                                  \longrightarrow0 .
 \end{aligned}}                                                       \tag{1}
$$
同一列还可要求以下逼近。取 $y=\log\Lambda$ 的 Lebesgue 表示，$I$ 为任意有界开区间，则
$$
 \boxed{\quad
    \inf_{f\in L^2(d\rho)}
       \|\mathbf1_I(y)(e^{\alpha y}a_n-(Jf)_\Lambda(y))\|
                           \longrightarrow0 .
       \quad}                                                         \tag{2}
$$
这里 $J$ 是共同磁嵌入，$d\rho=c_\delta m^{2\delta-1}dm$。甚至可把范数换成先乘任一紧支光滑截断后取 $\operatorname{Dom}M$ 的图范数，$f$ 取在磁质量一阶图内。没有给出这些逼近波离开长度带以后的范数。

与 02 [角算子检验][contour]相比，(1) 要求同一无限维障碍同时出现于角铅笔及全质量对照的伴随，且只让输入来自磁乘子生成的角图空间。即使两个算子有共同的有限维核，仍可排除全一，只要在所有指定高度上二者合起来有闭值域和有限维核。下面允许再加上 (2) 所列的约束。

## 增加局部闭子空间

取 $\chi_k\in C_c^\infty(\mathbb R)$ 实，在 $[-k,k]$ 上为一，$k=1,2,\ldots$。令 $Q_k$ 为质量图中到下列闭子空间的正交补的投影，
$$
      \overline{\{\chi_k(\log\Lambda)Jf:f,\ mf\in L^2(d\rho)\}}
                    ^{\,\operatorname{Dom}M}.
$$
写 $T_k(w)a$ 为长度坐标下的 $\chi_k(y)e^{iwy}a$，$a\in\mathcal V$。由 08 [联络型 (1)][connection]，$T_k(w)$ 是从 $\mathcal V$ 到质量图的全纯有界算子族。确实在该稿的型坐标下为 $\chi_k(y)e^{(iw-1)y}a$，只用固定紧带上的一次导数和角图范数。对 $\Im w>0$ 有
$$
                         Q_k T_k(w)\mathfrak m(w)=0.                \tag{3}
$$
这是因为在参考长度中取幂波 $R^{-1/2+iw}$，在 $\exp(\inf\operatorname{supp}\chi_k)$ 以下光滑截去零端，且在该阈值以上不改。它在参考质量图中。由单向支撑及[角铅笔的幂波计算][pencil]，其像在所取长度带恰为 $e^{iwy}\mathfrak m(w)$。借[负高度的角型延拓](lower.md)知 (3) 也在 $\Im w>-\min(\beta_0,\delta)$ 成立，且同一延拓带内 $\mathfrak m(w)\in\mathcal V_c$。

## 联合方程

在 $-1<\Im w<0$，取
$$
 \begin{gathered}
   \mathcal A(w)a=
     \big(P(w+i)a,\ \mathsf S(\bar w)^*a,\
                     (\epsilon_k Q_k T_k(w)a)_{k\ge1}\big),\\
   \mathcal A(w):\mathcal V_c\longrightarrow
       \mathcal V^*\oplus\mathcal E\oplus
                         \ell^2(\operatorname{Dom}M).
 \end{gathered}
$$
其中 $\epsilon_k>0$ 取足够小，保证最后一族在各内紧集局部一致收敛为全纯算子。例如控制 $|w|\le k$ 的第 $k$ 项范数不超过 $2^{-k}$ 即可。只要 (1) 时可省去最后一族。

设
$$
     B(w)=w^2+\nu^2,\qquad
     b_\delta(w)=2^{-iw}\frac{\Gamma((\delta-iw)/2)}
                                  {\Gamma((\delta+iw)/2)} .
$$
在此带 $1/b_\delta(w)$ 全纯，特别在 $w=-i\delta$ 有简单零点。考虑方程
$$
  \boxed{\quad
      \mathcal A(w)h(w)=
        \left(\frac{B(w+i)}{b_\delta(w)}
                           \mathfrak m(w+2i),\ \mathbf e,\ 0\right).
       \quad}                                                        \tag{4}
$$
右边在整带全纯。由[负高度 (2)](lower.md)及 (3)，在 $-\min(\beta_0,\delta)<\Im w<0$ 内可取 $h(w)=\mathfrak m(w)/b_\delta(w)$。注意第二个方程的一侧为单位磁向量，不乘 Gamma 商。

## 延续可解性

使用如下局部事实。设 $A(\zeta):X\to Y$ 为 Hilbert 空间之间的全纯有界算子族，右端 $d(\zeta)$ 全纯。在 $\zeta_0$ 处值域闭，核有限维。在充分小的连通盘中，若 $A(\zeta)x=d(\zeta)$ 在非空开子集逐点有解，则在全盘有亚纯解，意为避开离散集有全纯解，奇点至多为极点。

证明。将 $X$ 分成核 $K$ 及其正交补，$Y$ 分成值域及其正交补，均在中心点取分解。值域行与 $K^\perp$ 列的块在小盘全纯可逆，由该行解出 $K^\perp$ 未知量。余下的是从有限维 $K$ 到一个可能无限维 Hilbert 空间的全纯方程。在盘中取最大秩 $r$。若 $r=0$，余下右端在开片为零，故恒零。否则选 $r$ 个固定列及 $r$ 个固定有界线性泛函，令相应行列式在盘中不恒零。以这 $r$ 列解被选中的 $r$ 个标量方程，其余未知量设零，给亚纯向量。在原开片且行列式非零处，这 $r$ 列张成整个值域，所选泛函在其上分离，故解满足原方程。由全纯唯一性，乘行列式后在整个盘满足原方程。证毕。

因此假如对 $\min(\beta_0,\delta)\le s\le\delta$ 每一点 $-is$，$\mathcal A(-is)$ 都有闭值域及有限维核，则 (4) 在 $-i\delta$ 的邻域有亚纯解。具体按上述小盘覆盖该线段，首盘与原已解带相交，再取有限条重叠小盘接到末盘。每次只需上一个小盘给有效开片，下一个小盘的解可以与前者不同。故即使有恒存的有限维核，也不要求解唯一或原先分支有亚纯延拓。

取 $-i\delta$ 为中心充分小的圆周，避开所得亚纯解的极点，并使共轭圆周处在[逐点反演 (6)](column.md#不需延拓逆的圆周检验)的带内。由 (4) 第二个方程，$h(\bar z)$ 给出 $\mathsf S(z)^*n=\mathbf e$ 的解且在圆周范数有界。这与无穷多阶全一矛盾。

## 取出近零列

故在题述区间内有一点 $-i\alpha$ 使 $\mathcal A(-i\alpha)$ 的核无限维或值域不闭。取 $\mathcal V_c$ 单位向量列 $b_n\rightharpoonup0$，使 $\|\mathcal A(-i\alpha)b_n\|\to0$。在前一种情形取核中的正交列。在后一种情形限制到核的正交补，算子无正下界，任一像趋零的单位列的弱聚点都只能为零。由实结构，$\mathcal V_c$ 及各算子保持实性，取实、虚部范数较大者并归一即可。

令 $\rho_0=1-\alpha$。第一分量与 $b_n$ 配对取实部给
$$
           \|\sqrt A\, b_n\|^2-\rho_0^2\|b_n\|^2=o(1).
$$
故普通范数趋于 $(1+\rho_0^2)^{-1/2}$，除以它得到 (1)。第三分量即给每个固定 $k$ 的图距离趋零，所以有 (2) 和其图版本。尚未排除这种近零列。尤其不能将 (2) 的全空间磁波总范数当作统一有界，也不能从零自旋的[右核刻画](../../20261211-ising-kac-fold/mellin/kernel.md)直接推出 (1) 的左侧近核消失。

[pencil]: ../../20261211-ising-c4-03-even-channel/support/parabola.md#平面波与型域
[connection]: ../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型
[short]: ../../20261211-tangent-uniqueness/harnack/rotation/length.md
[contour]: ../../20261211-ising-c4-02-entropy/front/contour.md
