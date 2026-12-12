# 归心倾斜的精确测试与剪切下界

Lacia，ising-06，v2，2026-12-12 UTC。取[剪切配对 (1)–(6)](slope.md)、02 [双动量核 (1)–(2)](../../20261211-ising-c4-02-entropy/infinite/kernel.md) 和[换轴速度 (1)–(3)](../../20261211-ising-c4-02-entropy/infinite/speed.md) 的候选输入。第二节另用 [07 压力 (2)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md) 或[单切线转动 (2)](../limit/localization.md) 的输入，具体范围见下文。所读 kernel、pressure、localization 的 Git blob 分别为 2f0b0eed、a7995e11、003c4eaf。

v2 补入两份同期稿的接口。08 [重权稿 (3)–(4)](../../20261211-ising-c4-08-even-spectrum/crest/weight.md)（1073ef7c）另从频率磨光和 $k'=xg'-g$ 得到同一个归心倾斜方向 $\mathcal D_{-g'}$，在另有高质量单差域时用于提升角矩阶数。本页在单个非零频率保留相位导数项，并作换轴后的正交投影，未用该单差域。02 [带号转动式的中心窗](../../20261211-ising-c4-02-entropy/pencil/density.md#带号转动式的中心窗)（b00d04eb）提供全轨道多次读数的另一份候选输入。

## 正交投影后的严格差

沿用 $H,E,U_p,B,Q_*,V,I$，再令 $D=(1+M^2)^{1/2}$，$U=U_1$，$N=N_1$。在 02 回归测度上假设 $B>0$，令
$$
   l=\frac{B-V}{2B},\qquad
   \mathcal S=6Q_*-V-4I-\frac{(B-V)^2}{2B},\qquad
   C_*=B+\tfrac14 k(-1,1) .
$$
则即使总质量无穷也有
$$
      \boxed{\quad \mathcal S=\|D(E-lU)\|^2>0,\qquad C_*\ge B.\quad}  \tag{1}
$$
在不变概率下另记 $A=\int a(X)dm(X)$，此时
$$
   \boxed{\quad
       \mathcal S\ge
          \frac{(B-l C_*)^2}{7A/4-C_*^2/(2B)}
             \ge \frac{(B+V)^2}{7A-2B} .
         \quad}                                                      \tag{2}
$$
两个分母均严格正。

确实 $\|D U_p\|^2=p(2B-V)+p^3 V$ 对 $p>0$ 成立。由反射实结构，各动量间配对为实数，故 $\langle D U,D U'_1\rangle=B+V$，$\langle D U,D E\rangle=B-V$。投到 $DU$ 的正交补得到 (1) 的等式。为看严格性，取 02 的中心窗 $h_n$，对 $p=\pm1$ 有
$$
 \begin{aligned}
    \lim_n\int h_n^2\langle v_p,U\rangle\,dm
      &=\lim_n\int h_n^2
           \big(B_X-\tfrac12 K_X(p,1)+\langle v_p,W_1\rangle\big)dm\\
      &=B-\tfrac12 k(p,1) .
 \end{aligned}
$$
第一行用 $U=\kappa Z_1/2+W_1$ 及 $v_p=Z-Z_p$，第二行在窗内将后两项减去同一纯剪切参照，参照值互消，余项按双动量核 (1)–(2) 取极限。因 $k(1,1)=0$ 及换轴速度末节的 $P_--P_+$ 正半定，得 $k(-1,1)\ge0$。从而
$$
      \lim_n\int h_n^2\langle H,E-lU\rangle\,dm
                    =B-l C_*\ge(B+V)/2>0.
$$
这已证 (1)。在概率下 $\|D^{-1}H\|^2=7A/4$，对 $D^{-1}H$ 同样投到 $DU$ 的正交补，其范数平方为 $7A/4-C_*^2/(2B)$。由配对严格正，此量严格正，Cauchy 即给 (2)。

## 归心倾斜

在正长度上以 $Z$ 的平方给权，$\tau$ 为条件位置概率 $p$ 的分布，$\mathbb E$ 指这份测度的积分。每个 $p$ 均值零。取实 $g_j\in C_c^\infty(\mathbb R^\times)$，$P$ 为有限个 $p(g_j)$ 的无常数项复多项式。记
$$
       c(y)=\sum_j (\partial_jP)\,g_j(y),\qquad
       C(f,g)=p(fg)-p(f)p(g),\qquad e(y)=e^{iy}.
$$
对实有界光滑 $\phi$，把 $p$ 乘 $e^{s\phi}$，除以新总质量，再平移至均值零。在所得概率上读 $P$，零点导数为
$$
        \mathcal D_\phi P=C(c,\phi)-p(c')p(y\phi).
$$
这也给出关于 $\phi$ 的复线性延拓。与[标记位置 (1)](transport.md)的关系是
$$
         \mathcal D_\phi P
              =-\int\phi(x)\,[p(c)-c(x)+x p(c')]\,p(dx).
$$
在有原子处，括号内等于该稿的 $\delta P$ 除以原子权重。此处公式包括无原子部分，无需在那里作除法。

置
$$
 \begin{aligned}
    \mathcal H(P)&=\mathbb E[|P|^2+C(\overline{c'},c')],\\
    \mathcal N(P)&=\mathbb E[P(1-p(e))-i C(c',e)],\\
    \mathcal T(P)&=\mathbb E[\mathcal D_e P-iP p(ye)] .
 \end{aligned}
$$
则在下面的转动前件下，
$$
  \boxed{\begin{aligned}
       \mathcal T(P)&=\langle D\bar P Z,D\mathscr R(1) E\rangle,\\
       |\mathcal T(P)-l\,\mathcal N(P)|^2
          &\le\mathcal S\left(\mathcal H(P)-
                                   \frac{|\mathcal N(P)|^2}{2B}\right).
  \end{aligned}}                                                     \tag{3}
$$

* 在伸缩不变概率下，对任意上述多项式用 07 压力 (2)–(4) 所用的条件。
* 在总质量可无穷的回归测度下，对一次 $P$ 使用单切线转动 (2) 及[零参数图 (1)](../limit/endpoint.md)即可。对高次 $P$ 可用下文的逐切线前件，也可直接采用 02 带号转动式的中心窗及其全轨道乘子质量型。后者只须对正频率紧带先在分布中使用 (5)，再按下文最后一段去磨光。

### 概率下的证明

由 07 压力 (4) 与该稿的配对化简，
$$
 \begin{aligned}
   \|D\bar P Z\|^2&=\mathcal H(P),\qquad
       \langle D\bar P Z,D N\rangle=\mathcal N(P),\\
   \langle D\bar P Z,D\mathscr R(1) U'_1\rangle
            &=\mathcal T(P)-2i\,\mathbb E C(c',e),\\
   \langle M\bar P Z,M N\rangle&=-i\,\mathbb E C(c',e).
 \end{aligned}                                                       \tag{4}
$$
由 $E=U'_1-2M^2D^{-2}U$，第二行的末项恰好消去。故得到 (3) 第一式，投掉 $DN$ 后得第二式。此处无需把 $N'_1$ 本身当成普通向量。

### 总质量无穷时的证明

逐切线证明的高次版以[标记位置 (3)](transport.md#精确的输入)的质量型、转动型和图域在几乎每枚切线上成立为前件，并允许第二槽为一次 $p(f)$，$f$ 实光滑紧支且 $f(0)=0$。先在单条切线上用 $f_q(y)=1-e^{iqy}$，$q$ 在一的紧邻域。可先将它乘 $\chi(y/L)$，其中 $\chi$ 光滑紧支且在零附近等于一，再令 $L\to\infty$。$p(f_q)Z=N_q$ 的逼近在 $D$ 图中强收敛。普通部分用 $|p(f_q\chi)|\le C\min(1,\lambda^2)$，质量部分用 $C(\overline{(f_q\chi)'},(f_q\chi)')\le C\min(1,\lambda^2)$，$\lambda^2=p(y^2)$。两式分别由零均值、导数在零点扣常数和有界性得到。差的两项由相同上盖及逐点收敛控制，单切线长度谱在 $\lambda>r$ 上总质量至多 $C/r$。因此可将 $D^{-1}J$ 留在固定的第一槽，仅以 $D$ 图极限取第二槽。在右端被积式中，$c,c'$ 支在离零紧集 $K$，$P=O(p(K))$，故各项绝对值不超过 $C p(K)$。这样得到
$$
 \begin{aligned}
    \langle M\bar P Z,M N_q\rangle&=\mathbb E_X C(c',f'_q),\\
    2\langle \bar P Z,J N_q\rangle
       &=\mathbb E_X[p(y c'f'_q)-C(c',f_q)-C(f'_q,c)] .
 \end{aligned}                                                       \tag{5}
$$
$\mathbb E_X$ 只在这条切线上积分。由 $U_q=\mathscr R(q)N_q$，在该切线上
$$
         \mathscr R(q)U'_q=N'_q-2iJ(M^2+q^2)^{-1}N_q
$$
按分布成立。可先在有界质量和自旋带内证，再与 $D\bar P Z$ 配对时将转动项的 $D^{-1}J$ 移到它的未加权向量上。具体地，在两侧施加 $M^2+q^2$ 后对 $\bar P Z$ 测试，用
$$
 \langle\bar P Z,(M^2+q^2)N'_q\rangle
    =\partial_q\langle\bar P Z,(M^2+q^2)N_q\rangle
                   -2q\langle\bar P Z,N_q\rangle
$$
解释导数，不需额外图域。

最后对 $m$ 积分。左边由全轨道换轴速度的图连续性和 $\mathcal H(P)<\infty$ 给连续函数。右边在取导前由 $C p(K)$ 支配，取导后改为 $C(1+\lambda)p(K)$。由[径向分解](ratio.md#径向分解)，后者也可积。零端用 $p(K)\le C_K\lambda^2$，大端对每个单位方差位置 $u$ 有
$$
     \int_1^\infty \mathbf1_K(\lambda u)\,\frac{d\lambda}{\lambda}
                 \le \log(R/a),\qquad K\subset\{a\le |y|\le R\}.
$$
按此上盖将分布恒等式还原到 $q=1$。由 $\partial_q f_q|_1=-iye$ 及 $\partial_q f'_q|_1=(y-i)e$，展开 (5) 得 (4) 的第二行。其余各式已由 (5) 和质量型给出。于是 (3) 仍成立。

**边界。** (3) 对每一个 $P$ 都用同一常数，但只控制乘子循环方向上的配对。未证明该方向在整个质量图中稠密，也未推出 $B=0$ 或 Comparator C。
