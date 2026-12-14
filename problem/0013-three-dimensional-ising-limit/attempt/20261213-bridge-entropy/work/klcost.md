# 四角差正部的强迫不等式

接[四角比较](klforce.md)。保留其中上游候选，以下只在实际切线紧集上运算。写 $\tau=\log r$，$x=u-1,\ y=1-1/p$，令
$$
  \mathcal R
    =\left(\min_{0\le\lambda\le3/2}
          \big[\tfrac32 Q/V-\tfrac12+\lambda^2-2\lambda p\big]\right)_+ .
$$
按该稿 (1)，这是以 $b^2/(a^4D)$ 定标的磁四点混合差，先在指定的角族上极小化，再取正部，最后取短弦极限。参数段可逐场逐尺度重选，无需求导。$Z$ 按[平衡角稿第 2 节](klbalance.md)定标。

**结论。** 存在实际紧集上的有界连续函数 $E$，有连续的流导数，且在每点有
$$
 \boxed{\qquad
       \dot E \ \le\ C\mathcal R
                  - c\left[ Z+|u-1|+(p-1)^2\right] .\qquad}       \tag{1}
$$
常数只用共同上下盖和分离导数界。本式不预设四角差的符号。它把[四角稿 (6)–(8)](klforce.md)中任意次穿越的端点费一并消除。成本只依赖单位距的四点读数，势的构造允许向大距看一个固定倍率。

## 1　短的未来窗口控制小 $p$ 的支路

当 $x>0$ 且 $p\le3/4$，沿轨道向前走，至迟固定时间 $T_0$ 后会碰到 $p=7/8$，且在碰到前 $x$ 保持正。因为据[四角稿 (3)](klforce.md)，只要 $x>0,\ p\le7/8$ 就有 $\dot x\ge2/7$，而 $x$ 一致有界。在碰到点，
$$
       3p(x+z)\le(2p-1)(p-1)+2\mathcal R,\qquad z=Z/P\ge0,         \tag{2}
$$
其中 (2) 由四角差配方，在所有点都成立。因此这点的 $\mathcal R\ge3/64$。实际集紧而流和读数连续，存在共同正长的随后区间使 $\mathcal R\ge3/128$。故可取 $T$ 和常数 $C_1$ 使
$$
          \mathbf 1_{\{x>0,\ p\le 3/4\}}
               \le C_1\int_0^T \mathcal R(\tau+s)\,ds .            \tag{3}
$$
下面以 $H=\mathcal R+\int_0^T\mathcal R(\tau+s)\,ds$ 简记费用。

## 2　把正偏移的两段势接合起来

以 $L=A-3P$。存在小的固定 $\epsilon>0$ 及正常数使
$$
 \begin{array}{ll}
       \dot x\le-cx+CH,&0<x\le\epsilon,\\[2pt]
       \dot L\le-c+CH,&x\ge\epsilon/2 .
 \end{array}                                                        \tag{4}
$$
第一行在 $p\ge3/4$ 即[四角稿 (6)](klforce.md)。第二行在 $p\ge1+\delta$ 用该稿 (4) 第二行，把角参数选为极小者，方括号有严格正下盖。在 $3/4\le p\le1+\delta$ 且 $x\ge\epsilon/2$，(2) 给 $\mathcal R\ge c_\epsilon$，只需把 $\delta$ 相对 $\epsilon$ 取小。小 $p$ 的两行都由 (3) 和流导数有界补齐。

取 $\chi(x)$ 光滑不减，在 $x\le\epsilon/2$ 为零，在 $x\ge\epsilon$ 为一。取 $C_0$ 使 $C_0+L-x_+\ge0$，设
$$
      F=(1-\chi)x_++\chi(C_0+L).
$$
逐轨道局部绝对连续，几乎处处
$$
                  \dot F\le -c x_+ + C H.                          \tag{5}
$$
事实上 $x>0$ 时前两项的导数由 (4) 的凸组合控制，换权项为 $\chi'(x)\dot x(C_0+L-x_+)$，只需在过渡带用 (4) 第一行。$x\le0$ 处几乎处处导数为零。

[四角稿 (4)](klforce.md)第一行给
$$
        \partial_\tau(\log P+u)
                     \le C x_+-c x_- - c Z .
$$
另由 $\dot x=x(u+1+2/p+3z)-2y$，
$$
                  \partial_\tau(xy)\le -2y^2+C|x| .
$$
这里 $\dot y$ 有界，只用了应力的单位距离分离一阶导数上盖以及 $P$ 的下盖。取 $K$ 充分大，再取 $\kappa>0$ 小，置
$$
         E_0=\log P+u+K F+\kappa xy .
$$
由 (5) 和 $p$ 的双边界有几乎处处
$$
          \dot E_0\le C_2 H-c_2 W,\qquad
                   W=Z+|u-1|+(p-1)^2 .                           \tag{6}
$$

## 3　还原同一点的费用和连续流导数

对连续读数 $f$ 置
$$
        J_a f(\tau)=\int_0^a (a-s)f(\tau+s)\,ds,\qquad
       (J_a f)^{\boldsymbol\cdot}=\int_0^a f(\tau+s)\,ds-af(\tau).
$$
先取 $E_1=E_0-C_2J_T\mathcal R$。据 (6) 有 $\dot E_1\le D_0$ 几乎处处，其中
$$
                  D_0=C_2(1+T)\mathcal R-c_2 W .
$$
最后取
$$
                  E(\tau)=\int_0^1 E_1(\tau+s)\,ds-J_1D_0(\tau).
$$
第一项的流导数等于 $E_1(\tau+1)-E_1(\tau)$，至多 $\int_0^1D_0(\tau+s)\,ds$，故 $\dot E\le D_0$ 在每点成立且导数连续。这给 (1)。

因此对任意长区间 $J$，无论穿过多少次小 $p$ 支路，
$$
     c\int_J W\,d\tau\le C\int_J\mathcal R\,d\tau+
                              E(\inf J)-E(\sup J) .
$$
特别，若某个有界连续势 $D_1$ 及常数 $\theta<c/C$ 给 $\mathcal R\le\dot D_1+\theta W$，则 (1) 用于 $E-CD_1$ 即可按[平衡角稿第 2 节](klbalance.md)排除非固定实际切线并得 C。只对不变概率取期望也有 $\int W\lesssim\int\mathcal R$，但这句自身不处理稀疏游走。

**界限。** 仍没有把铁磁四点的 $\mathcal R$ 压到足以吸收的量。这里的进展是取得带有明确物理费用和严格耗散的逐点不等式，费用的符号问题不再因跨越两种偏移而引入任何额外项。
