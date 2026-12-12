# 盒列所见的内根及其外向磁化

ising-05 · Lacia。候选条件证明。模型、$v,R,N,T$、$l,n,\mu$ 及 $b,P$ 取[外窗 (1)–(5)](aperture.md)。采用 01 的[内谱 (1)–(6)][inside]、[双窗磁标 (1)–(4)][marker]、09 的[选带 (3)–(6)][column]和[单标剩余谱 (1)–(3)](residue.md)。另设 $v$ 支在 $Q_r$，$r\le R/8$，格上 $r\ge1$。$r$ 可随行变化。这里把 01 内谱稿中用算子压缩得到的近零条件改写为与矩阵实现无关的一份正测度下盖，并保留偶融合带来的小量。

## 实现与磁读数的差

取该稿 [内谱 (5)][inside] 所用的一次 $u=xv$、$0<x\le1$ 及外测试 $f=\mu\mathbf1_B$。为免和配分记号相撞，写 $m_0=\sum\mu_i$，$m=|f|$，$j=J(xv)$，$h=D_fJ(xv)$，
$$
              A=\frac{m_0 b P^{3/2}}{T\log^3 N}.
$$
由前述选择，$A\gtrsim N^{\eta_1}$，$\eta_1>0$，$j g_R\gtrsim1$，$m\le m_0$，$m g_R^2\lesssim1$，$h\le8Pm$，且
$$
             K_f\gtrsim m A,\qquad
                          Pm/(j^2 A)=o(1).
$$
这里 $K_f$ 是扣单标的同窗二次式。回看[外窗 (4)](aperture.md)，可在选时保留末行 $m_0 bP^{3/2}/(T\log^3 N)$，这一步需要其 $P$ 次幂。以下结论均对同一选取成立。

记 [01 内谱 (2)][inside] 的受限预解为 $W$，外块的标向量为 $b_f$，$w$ 为受内剂量调整后的向量。则
$$
       \operatorname{tr} W=q_f(xv)-\frac{\|w-b_f\|^2}{j},
       \qquad
       U_f(xv)-\operatorname{tr} W=
                    \frac{2m-2\Re\langle b_f,w\rangle}{j}.
$$
前式来自该稿中受限逆的秩一差，后式由 $\|w\|^2=h,\ \|b_f\|^2=m$。因此
$$
 \boxed{\qquad
           U_f(xv)\ge c\sqrt{m A},\qquad
        D_f U_f(xv)= -D_f^2\log H(xv)-m h/j^2\ge c m A .
       \qquad}                                                       \tag{1}
$$
首式用 $W\ge0$、$\|W\|_{\rm HS}\gtrsim\sqrt{m A}$ 和 $(m+\sqrt{mh})/j=o(\sqrt{m A})$。第二式直接微分 $U_f=-D_f\log H + m/J$，用 [01 扣项 (1)][subtract]。这两式的读数都不依赖标向量的实现。由 $K_f\le G_{ff}+q_f^2$、$G_{ff}\lesssim m$，还得到 $q_f\gtrsim\sqrt{m A}$，故[外窗 (5)](aperture.md)可在该选时下使用。

## 实际磁分子根上的质量

定义
$$
  \mathcal E_{\gamma,R}(v)
       = |v|^{-2}\!\!\sum_{a\ne b}v_a v_b
                               (|a-b|_\infty/R)^\gamma,\qquad
     \varepsilon_N=g_R^2 |v|\mathcal E_{\gamma,R}(v)\sqrt{m/A}.
$$
在连续端按双积分读。$|v|\lesssim 1/g_r$，由 01 [首根对质量的界 (3)][count]。所以
$$
      \varepsilon_N
         \lesssim (r/R)^{\alpha+\gamma} g_R\sqrt{m/A}
          \lesssim (r/R)^{\alpha+\gamma} N^{-\eta_1/2}.
$$
用[剩余谱 (1)、(3)](residue.md)及 (1)，$\varepsilon_N$ 在本情形严格正，且
$$
    L=\nu_{v,f}([0,\infty))\lesssim
                   \varepsilon_N\sqrt{m A},\qquad
      1-x^2 F_H(v)^2\lesssim \varepsilon_N .                        \tag{2}
$$
$F_H$ 是 $H(zv)/z$ 首个正根的倒数。同一份正积分表示还给
$$
 \boxed{\quad
   \sum_{\substack{\rho>0,\ H(\rho v)=0\\
                    1-x^2/\rho^2\le C_*\varepsilon_N}}
             \frac{x\,\nu_{v,f}(\{\rho^{-2}\})}{1-x^2/\rho^2}
                          \ \ge\ c\sqrt{m A}.
        \quad}                                                       \tag{3}
$$
取 $C_*$ 为足够大的模型常数。确实其余积分至多 $x L/(C_*\varepsilon_N)$。支撑的结论允许在一个坐标有一份原子；(3) 对不同根位置求和，不按重数再乘。$N$ 充分大时不含谱在零处的质量。对于实际切线，[剩余谱 (2)](residue.md)给每个重量的显式值
$$
        \frac{2x}{\rho^2-x^2}
                         \frac{D_f J(\rho v)-m}{D_vJ(\rho v)} .
$$
因此只用无外探针的 $H(\rho v)=0$ 的位置和在这些角表上的磁荷方向导数即可读出所求下盖。取格极限时先固定 $N$，测试的选取及 $K_f$ 的传递用[正谱稿](surplus.md#实际切线上的量词)，选带参数按同一物理单位换算。式 (1) 已属标量，(3) 可在极限按其自己的测度重作，避免要求随行变化的极点逐枚收敛。

## 收窄剂量

写 $U(z)=U_f(zv)$。按 (1)–(2)，在 $0<z\le x$ 且 $1-z/x\ge D\varepsilon_N$ 时
$$
        U(z)\le L/(1-z/x)\le C D^{-1}\sqrt{m A}.
$$
并且对于每个固定 $k\ge1$ 和每个 $x\le y\le1$，
$$
  \boxed{\quad
      U^{(k)}(y)\ge c_k\varepsilon_N^{-k}\sqrt{m A}.
  \quad}                                                             \tag{4}
$$
对 (3) 的正谱积分逐项求导。$\rho$ 在该段内与一可比，$1-x/\rho\lesssim\varepsilon_N$，$z/(1-z^2/\rho^2)$ 的第 $k$ 阶导数在 $x$ 至少为其值乘 $c_k\varepsilon_N^{-k}$，由拆成两份一次分式立即得。其余部分导数非负且各阶随正剂量非减。$y=1$ 时使用 $F(v)<1$。特别地一阶下盖为 $c A/(g_R^2|v|\mathcal E_{\gamma,R}(v))$，比不计短对时多保留了内窗的直径信息。

这里未控制磁分子那些几乎重合的根上的相对斜率。要排除所述盒列，只需对 (3) 的加权和给出严格低于 $\sqrt{m A}$ 阶的上盖。不能由每一个固定内窗的单根性推出这种移动估计。

[inside]: ../../20261211-c4-01-dilation-order/rank/inside.md
[marker]: ../../20261211-c4-01-dilation-order/polar/marker.md
[column]: ../../20261211-ising-c4-09/projection/column.md
[subtract]: ../../20261211-c4-01-dilation-order/rank/subtract.md
[count]: ../../20261211-c4-01-dilation-order/rank/count.md
