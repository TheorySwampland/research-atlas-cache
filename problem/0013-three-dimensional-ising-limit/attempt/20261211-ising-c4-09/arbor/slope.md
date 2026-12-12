# 实轴上一份有理向量的增长

Lacia，ising-max-09。独立初等引理。目的是在[双窗问题](joint.md)中保留正向量范数的平方，利用即使有非实零点，沿实轴所见的模在远离全部零极点的半径上也受整数斜率控制。

## 对数坐标

固定 $0<z_1<z_0$，$r=-\log z$，$r_0\le r\le r_1$。正函数 $U,V$ 非减，假设 $A\ge1$，且对任意子区间 $[l,h]$ 有
$$
 \begin{split}
   \log [U(h)/U(l)] &\le h-l+\int_l^h e(r)\,dr,\qquad e\ge0,\\
   \log [U(h)/U(l)] &\le A\{1+\log [V(h)/V(l)]\}.
 \end{split}                                                       \tag{1}
$$
设有 Hilbert 空间值的有理函数 $W(z)=P(z)/D(z)$，公共分母、分子次数各至多 $m$，分母在该实区间不消，
$$
                 A^{-1}V(r)\le\|W(e^{-r})\|\le A V(r).
$$
则
$$
 \boxed{\quad
      \log[U(r_1)/U(r_0)]
          \le \log[V(r_1)/V(r_0)]+C_A(1+m+\|e\|_1).
 \quad}                                                             \tag{2}
$$

确实 $\|P(z)\|^2$ 在实轴上是处处非负的实多项式，次数至多 $2m$。实根取半数，非实根每对取一侧，得到次数至多 $m$ 的标量多项式 $P_0$，使实轴上 $\|W\|=|P_0/D|$。令 $w(r)=\log |P_0(e^{-r})/D(e^{-r})|$。对每一枚非零根 $\zeta$ 去掉区间 $|r+\log|\zeta||\le1$，分子、分母都计。余下至多 $2m+1$ 段，每段上有一个整数 $k$ 使
$$
                  w'(r)=k+\operatorname{err}(r),\qquad
                 \int_{\text{余下各段}}|\operatorname{err}|\le C m .
                                                                    \tag{3}
$$
因为 $\log|e^{-r}-\zeta|$ 的导数在 $e^{-r}>e|\zeta|$ 时与 $-1$ 之差至多 $C|\zeta| e^r$，在 $e^{-r}<|\zeta|/e$ 时模至多 $C e^{-r}/|\zeta|$，零根只给 $-1$。两处指数尾均可积。被去掉的总长度至多 $4m$，其 $\log U$ 增量只需 (1) 首式。其余各段若 $k\ge1$，首式右端的段长可用该段的 $\log V$ 增量加 $2\log A$ 和误差积分支付。若 $k\le0$，则该段的 $\log V$ 增量本身至多为 $2\log A$ 加误差积分，改用 (1) 次式。加总并用 $\log V$ 非减即得 (2)。

## 按实际零极抵消计费

若已知标量 $P_0/D$，还可把 (2) 右侧的 $1+m$ 换成以下量的常数倍。任取若干一一配对的分子根 $\alpha$、分母根 $\beta$，要求两者均非零，且 $|\alpha-\beta|\le |\beta|/2$。置
$$
   E=\sum_{\text{配对}}\frac{|\alpha-\beta|}
                         {\operatorname{dist}(\beta,[z_1,z_0])} .
$$
若 $E$ 有限，则可用
$$
                 1+\#\{\text{未配对的零极点，按重数}\}+ E .        \tag{4}
$$
具体地，对一对令 $d=\operatorname{dist}(\beta,[z_1,z_0])>0$。$|\alpha-\beta|>d/2$ 时改为不配对，两枚根的费用至多原费用四倍。其余情形在整条实区间上
$$
   \int_{z_1}^{z_0}
       \left|\frac{d}{dz}\log\left|\frac{z-\alpha}{z-\beta}\right|\right| dz
        \le 2|\alpha-\beta|\int_{z_1}^{z_0}|z-\beta|^{-2}\,dz
        \le C |\alpha-\beta|/d .
$$
最后一项把实部向区间投影后用 $|z-\beta|^2\ge d^2+|z-\operatorname{proj}(\Re\beta)|^2$ 即得。故这些对只需加入 (3) 的误差，不用分段。在分母根均在负实轴时，每一对的费用还可写成 $|\alpha-\beta|/(|\beta|+z_1)$。允许近乎完全相消的许多对。仅模长相近而辐角相隔很大不保证这一节的改进。
