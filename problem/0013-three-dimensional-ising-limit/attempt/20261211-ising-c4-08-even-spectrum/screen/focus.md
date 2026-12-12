# 超过一次对数的位置分辨率

本端 ising-c2-08，Lacia。沿用[趋零虚度 (1)](logarithm.md)、t16x [固定分母下的短长度检验 (1)–(9)][central]及本端[固定频带 (1)–(6)](../charge/fejer.md)的原题模型和候选前提。这里改进这两处的对数幂。约定 $A_q=\mu(\cos(qx))$，$h_Y(L)^2=K_Y(1/L)/L$，$\Phi=J1$，$X^{[L]}$ 表长度单位改为 $1/L$。固定
$$
                         0<\theta<1/(2P),
$$
$P$ 来自趋零虚度稿。若所有阶的 $c_j(X)=1$，07 [共同复扇区 (1)][sector]和 Taylor 系数唯一性给 $b_X(d)=1$ 对全部正实 $d$。这个假设下才使用以下单位首项。

## 短长度与横窗

设 $K$ 为非空紧伸缩不变集，且 $c_j(X)=1$ 对每个 $X\in K,\ j\ge1$。令 $0<r<e^{-1}$，$N=\log(1/r)$。对任意固定 $a,B>0$、$0<\gamma<1$，定义
$$
  Q_r=\mathbf1_{\Lambda\le r},\qquad
  D_r=\mu\left(\mathbf1_{|x|\le a r/N^\theta}
                    \exp[-B(N^{1+\theta}|x|/r)^\gamma]\right).
$$
则对 $s>\delta_+=\beta-1/2$、$0\le p<2$，有 $c>0$ 和趋零的 $\varepsilon(r)$，使所有 $Y\in K$ 和 $W\in\operatorname{Dom}(1+M)^s$ 满足
$$
 \boxed{\quad
   |\langle W,\Phi\rangle|
      \le \varepsilon(r) h_Y(1/r)\|Q_r D_r^{p/2}W\|
                         + C r^c\|(1+M)^s W\|.
       \quad}                                                       \tag{1}
$$
$p=2$ 时可把 $\varepsilon(r)$ 换成常数。与[t16x (1)][central]相比，硬截半宽和指数窗半宽均额外缩小 $N^\theta$。由 $\gamma$ 可取到 $1/(1+\theta)$，软窗尤其可取 $\exp[-B N (|x|/r)^{1/(1+\theta)}]$。代价中的 $c$ 可依赖 $s$。

证明只需更新该稿 (4) 至 (7) 的统一性。令 $Q=C_0 N^\theta$，$C_0$ 为待定大常数，$Q\le q\le 2Q$。对 $X\in K$、$0<l\le1$、$z\in[-1/2,1/2]$，利用 $d=(1-z)/q^2$ 及换元，由[趋零虚度 (1)](logarithm.md)得
$$
 \frac{\|\mathbf1_{M\le l}\{A_q J[(1-z+m^2)^{-1}]
                              -(1-z)^{-1}\Phi\}\|}{h_X(l)}
              \le C\exp(C' N^{2P\theta})\, l^\eta .
$$
左侧在 $|z|\le3/4$ 的粗界为 $C l^{-\delta_+}$。在此圆盘去掉实段后用两常数定理，取足够小的固定 $z$ 圆使实段以外边界调和测度充分小。对数作用于向量范数，实段端点可缩入一点，调和测度在原点连续取零。由 Cauchy，存在与 $C_0$ 无关的 $C_1,\epsilon>0$，使
$$
    \|\mathbf1_{M\le l}\{A_q J[(1+m^2)^{-j}]-\Phi\}\|
      \le C C_1^j e^{C'N^{2P\theta}} h_X(l)l^\epsilon
                               \qquad (j\ge1).                      \tag{2}
$$
$C'$ 可依赖 $C_0$，$2P\theta<1$。

在[t16x (5)–(7)][central]取 $n=\lfloor c_2 N\rfloor$、$R=C_3 N$ 和 $t=r/R$，仍用同一 Fejér 多项式 $f_n$ 与 $Z_r=J_Y[f_n(tm)]$。以 $X=Y^{[1/t]}$ 使用 (2)。在 $Y$ 的输出带 $1\le L\le1/t$，误差至多
$$
           C(9C_1)^n e^{C'N^{2P\theta}}
                           h_Y(L)(tL)^\epsilon .
$$
先缩小 $\epsilon$ 至 $\delta_++\epsilon<s$，再选 $c_2$ 小使 $(9C_1)^n\le e^{\epsilon N/4}$；$C_3$ 按长度尾选大。于是该稿 (7) 仍有严格正幂，且
$$
      \|Z_r\|\le C h_Y(1/r),\qquad
                 \|(1-Q_r)Z_r\|\le C r^2 .
$$
最后才选 $C_0$。对 $A_{q/t}$ 在 $q\in[Q,2Q]$ 作该稿 (8) 前的频率平均。指数窗因子给 $C_\gamma e^{-c_\gamma(C_0 C_3 N^{1+\theta}|x|/r)^\gamma}$；次数 $\lceil C_4N\rceil$ 的 sinc 因子在 $|x|\ge ar/N^\theta$ 上至多 $r^4$，只需 $C_0 C_3 a\ge16(C_4+1)$ 且 $C_4$ 足够大。故可用这里的 $D_r$。按同稿 (9) 分权，另一槽的 $D_r^{1-p/2}Z_r$ 对 $p<2$ 是 $o(h_Y(1/r))$，亦可直接用原较宽窗的上盖。得 (1)。

## 只在一段上假设全一

固定 $I,w,G,V_t$ 如[固定频带稿](../charge/fejer.md)。只要求 $c_j(X^{[q]})=1$ 于 $q\in I,\ j\ge1$。令 $L=\log(1/t)$，则该稿 (1) 可加强为
$$
 \boxed{\quad
   \|\mathbf1_{M\le D}JJ^*G V_t\|
          \ge c\, h_X(t)^2/h_X(L^{-1-\theta}),\qquad
    \frac{h_X(L^{-1-\theta})^2}{h_X(t)^4}
                       \langle V_t,|G| V_t\rangle\to+\infty .
       \quad}                                                       \tag{3}
$$
$D$ 为固定足够大常数。证明在该稿取 $Q=L^{-\theta}$，$y=Q^2/(Q^2+m^2)$，仍对 $|z|$ 小的 $y/(1-zy)$ 取系数。实段上 $d=(1-z)Q^2/q^2$，按 (2) 的同一论证，所需低质量带上盖多付 $e^{C L^{2P\theta}}$，可由 $t$ 的任意小幂吸收。高带粗界中 $\|Jy\|$ 一致有界。该稿 (4) 的低频宽度此时是 $Q/n$，$n=\lfloor c_0L\rfloor$，普通范数至多 $C h_X(Q/n)$，任一固定 $D>0$ 处的高尾已按 $(1+D^2/Q^2)^{1-n}$ 衰减。归一后的紧性用变量 $u=mn/Q$，极限为 $\operatorname{sinc}^2 u$。这给 (3)，同样可将[物理剪切检验 (1)](../charge/detector.md)的下盖换成 $c\,h_X(t)^2/h_X(L^{-1-\theta})^2$。这些下盖仍趋零，未与已有强消失矛盾。

[central]: ../../20261211-ising-kac-fold/generator/central.md
[sector]: ../../20261211-ising-c4-07-radial-comparison/pole/sector.md
