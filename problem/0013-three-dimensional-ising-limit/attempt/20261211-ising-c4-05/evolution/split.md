# 无穷远型的两项都占固定正比例

**条件证明，ising-c4-05。** 用[无穷远型](infinity.md)、[谱下盖](lower.md)、[三点平方下盖](triple.md)和本端 energy 的[三点融合 (3)](../energy/fusion.md)、[双点核 (1)–(4)](../energy/kernel.md)。径向磁窗采用[三点核](../energy/triple.md)的形状。对 $x\ne y$，记两个非负测度
$$
 \begin{split}
 P_N(dx,dy)&=e_N^{-1}E[k(x,y)b_{A_N}(x)b_{A_N}(y)\,M(dx)M(dy)],\\
 H_N(dx,dy)&=e_N^{-1}E[c_{A_N}(x,y)^2\,M(dx)M(dy)] .
 \end{split}
$$
这两个记号只在本页使用。则在离对角的紧集上，各自有弱极限 $P_X(|x-y|)\,dx\,dy$、$H_X(|x-y|)\,dx\,dy$。有
$$
   J_X=2P_X-H_X,\qquad
           0\le P_X(r),H_X(r)\le C r^{-3}.
$$
对核 $K$ 令 $\mathcal Q_K(f)=\tfrac12\iint |f(x)-f(y)|^2 K(|x-y|)\,dx\,dy$，$f$ 为实光滑紧支面权。存在统一 $\delta>0$，使
$$
 \boxed{\quad
     \delta\,2\mathcal Q_{P_X}(f)
        \le \mathcal Q_{H_X}(f)
        \le(1-\delta)\,2\mathcal Q_{P_X}(f).
 \quad}                                                            \tag{1}
$$
常数与切线和面权都无关。这是取差平方积分后的比较，没有推出 $H_X(r)\le 2P_X(r)$ 逐点成立。

## 两项分别送远

说明[融合 (3)](../energy/fusion.md)的适用方式。取 $s\le|x-y|\le2s$，$A=A_h^x,B=A_l^y$，$h,l\ll s$。取 $D=A_{K s}^x$，$K$ 大固定。若 $T(A,B;C)$ 取三项二点协方差的乘积期望，或者取三阶截断的平方期望，分别都有
$$
 \left|\frac{T(A,B;A_N)}{E\Gamma_\xi(D,A_N)^2}
        -\frac{T(A,B;A_{N'})}{E\Gamma_\xi(D,A_{N'})^2}\right|
     \le C(h/s)^3(l/s)^3(s/L)^\eta ,
                       \quad L\asymp\min(N,N') .
$$
这里 $x,y$ 在固定紧集内，$N,N'$ 充分大。原证明在近端作有界壁预测后，第一项是两份跨段协方差乘以近端系数，第二项分解为有限个同形项。各项的误差由绝对值上盖，不用两类项之间抵消。外端都取该稿的高磁窗版本，即在 $x$ 的半宽 $cL$ 壁预测，分别给两份只读外底面的振幅，平方期望分别至多 $C(L/N)^3,C(L/N')^3$。因此同一近端比值消去，与该稿 (3) 完全相同。

乘两端标定 $d_X(h)d_X(l)\asymp h^{-3}l^{-3}$，先送 $h,l\to0$，用[双点核极限](../energy/kernel.md)。然后 $E\Gamma_\xi(D,A_N)^2/e_N\to B_X^\circ(D,D)$，由[无穷远标定 (3)](infinity.md)。对 $x$ 在固定紧集内的一致性亦见[融合稿末段](../energy/fusion.md)。所以上述两族测度各自满足弱 Cauchy 条件。换远端水平中心至固定位置仍有同一比较，故两个极限都平移不变。旋转不变、密度上盖及相减给 $J_X$ 来自径向窗、[无穷远稿 (6)–(8)](infinity.md)和[二阶通量式 (1)](../energy/second.md)。

## 频率

由[三点平方 (1)](triple.md)，以略大的固定倍率 $K$ 及光滑截断取弱极限，平移不变性给
$$
             \int_{s/K<|x|<K s}H_X(|x|)\,dx\ge c/s .
$$
径向核 $H_X$ 的 Fourier 符号是
$$
             \int (1-j_0(\lambda |x|))H_X(|x|)\,dx ,
$$
其中 $j_0$ 为[圆周平均](frequency.md)。$1-j_0$ 在 $[1/K,K]$ 有严格正下界，因非零频率的余弦不在整个圆周为一。取 $s=1/\lambda$，得符号至少 $c\lambda$，且由 $H_X(r)\lesssim r^{-3}$ 上盖于 $C\lambda$。另一方面 $\mathcal Q_{J_X}=Q_X$ 也与 $\dot H^{1/2}$ 范数平方双向可比，由[逐频正下盖 (1)](lower.md)。两项相加即得 (1)。
