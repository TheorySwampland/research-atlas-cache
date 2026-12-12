# 全部局部一次项的消去

采用[调和递推 (5)](ward.md#调和矩递推)、[零动量剪切 (1)](shear.md)、[调和矩 (1)](../../midpoint/harmonic.md)、[全角过去修正 (1)–(4)](../far/point.md#任意切线上的显式修正)及其候选上游。条件仍为 $Q$ 是短距尺度固定点，$w(r)=O_X(r^a)$，$1/2<a<1$。写
$$
     \mathcal P_\Delta(r,v)=P_X(r,v)+\mathcal E_\Delta(r,v),\qquad
     c=\frac{\Delta\mathcal B_X}{8C_{T,Q}} .
$$
取 $\beta(v)$ 为 $\mathrm{Beta}(5/2,5/2)$ 的概率密度。则对所有实多项式 $p$，
$$
   \boxed{\qquad
       \frac{1}{rK(r)}\int_0^1 p(v)\mathcal P_\Delta(r,v)dv
                   \longrightarrow c\int_0^1p(v)\beta(v)dv .
       \qquad}                                                      \tag{1}
$$
当 $2<d<5/2$ 时，02 [全角抵消](../../../20261211-ising-c4-02-entropy/ray/matrix.md#快速短距首项的抵消)在快速支上给的是 $o(r^{3-d}K(r))$。这里保留下一项 $r K(r)$ 及其系数，未要求有首能级展式。用的是两个迹的平方距离权。

## 一次递推

令 $x=\log r$，$\partial=d/dx$，$F(x)=r^{2\Delta}K(r)$，
$$
   B_\ell(x)=r^{2\Delta-\ell} C_\ell(r),\qquad
        L_\ell(x)=r^{2\Delta}\int_0^1(v-1/2)^\ell
                             (-\partial_v^2\mathcal E_\Delta(r,v))dv .
$$
由[二点速率 (3)](ward.md#双迹式)有 $F=A^2+O_X(r^a)$，$F'=O_X(r^a)$，且 $F''=O_X(r^{a'})$ 对任一 $0<a'<a$ 成立。最后一点在单位环带用磁谱的共同导数上盖和高阶插值。由[全角修正 (3)](../far/point.md#任意切线上的显式修正)可在两个端点取上述积分，且
$$
    L_\ell=\frac{1}{\pi\,4^{\ell/2}}\ k*g_\ell*F'',\qquad
          g_\ell(t)= (1-e^{-2t})^{(\ell-1)/2}\quad(t>0),
        \qquad k(t)=2/\sqrt{e^{2t}-1} .
$$
这里卷积只取正半轴的过去，用 $4v(1-v)=e^{-2t}$ 并合并两根。$k*g_0=\pi$ 在正半轴恒成立，例如取实 Laplace 变换，两个 Beta 积分之积为 $\pi/s$，$s>0$。又 $\ell\ge2$ 时 $g_\ell(0)=0$，$(\partial+\ell-1)g_\ell=(\ell-1)g_{\ell-2}$。故
$$
    L_0=F'=B_0,\qquad
                (\partial+\ell-1)L_\ell=\frac{\ell-1}{4}L_{\ell-2}.
$$

取 $D_\ell=B_\ell-L_\ell$，则 $D_0=0$，由[双迹递推](ward.md#调和矩递推)及[剪切系数](shear.md)得
$$
   (\partial+\ell-1)D_\ell
      =\frac{\ell-1}4D_{\ell-2}+r^{2\Delta-\ell}J_\ell(r),\qquad
      \lim_{r\downarrow0}r^{2\Delta-\ell-1}J_\ell(r)
                       =4A^2 c(\ell-1)\mu_{\ell-2} .                \tag{2}
$$
$\mu_i=\int_0^1 (v-1/2)^i\beta(v)dv$。这里每个 $B_\ell=O_X(r^a)$。在 $|x_{\rm pos}|\lesssim r$ 的部分用[短距稿 (6)](../length/short.md#调和矩的两份投影)，余下按半径 $V$ 取[分尺度 (3)](sum.md#角动量和径向幂)的 $N_\ell(r,V)$，在 $C_\ell/K$ 每层只需 $C V^\ell m(V)N_\ell(r,V)$，因 $a<1$ 即得。$L_\ell$ 在负无穷端也趋零。

因此 (2) 的逆算子为过去与 $e^{-(\ell-1)t}$ 的卷积。先按分布解，再用积分连续性取各点。逐步归纳得
$$
      \lim_{r\downarrow0}D_\ell(\log r)/r
                          = A^2 c\,\ell(\ell-1)\mu_{\ell-2},
                                    \qquad \ell=2,4,\ldots .        \tag{3}
$$
确实卷积把正比于 $r$ 的项除以 $\ell$，而
$\mu_n/\mu_{n-2}=(n-1)/(4(n+4))$ 对偶数 $n\ge2$ 成立。故 $\ell\ge4$ 时所需等式是
$\ell^2\mu_{\ell-2}-(\ell-2)(\ell-3)\mu_{\ell-4}/4=4\mu_{\ell-2}$，$\ell=2$ 直接成立。

## 回到线段

任意中点对称的多项式 $p$ 可写成 $-H''$，其中 $H$ 是中点对称且两端为零的多项式。将 $H=\sum h_\ell(v-1/2)^\ell$ 展开。由[调和矩稿](../../midpoint/harmonic.md)及端点分部，
$$
      r^{2\Delta}\int_0^1 p(v)\mathcal P_\Delta(r,v)dv
                             =-\sum_\ell h_\ell D_\ell(\log r).
$$
此处对 $P_X$ 先用 $H$ 在 $[v(1-v)]^j$、$j\ge1$ 上的展开，重写为 $C_\ell$。对 $\mathcal E_\Delta$ 则用 $L_\ell$ 的定义，因角二阶导数可积而两份函数的端值均为零。代入 (3) 即得 (1)。反对称部分由两侧中点对称直接消失。
