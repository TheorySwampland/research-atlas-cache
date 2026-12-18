# 稀疏选站的压强与高阶导数

采用[选站](digit.md)、[边界消息](branch.md)、[首个零点](edge-zero.md)及其前件，另用[累积量逐项符号 (1)][sign]。所有量在同一张零场原格上定义。每站的对数矩母函数、零点的逆平方及其幂和取为
$$
       P_n(h)=m^{-n}\log Z_n(h),\qquad
       \lambda_{l,n}=\tau_{n,l}^{-2},\qquad
       M_{p,n}=m^{-n}\sum_{l\ge1}\lambda_{l,n}^p,\qquad p\ge1 .
$$
下文 $p$ 是正整数。$B_n=2\Gamma_m H_n$，其中 $H_n=\sum_{0\le j<n} a_j^2$。记 $\ell_m=\log m$。

## 任意固定阶先送站数无穷

对 $h\in\mathbb R$，$P_n\to P$ 在整个实轴上局部 $C^\infty$ 收敛，且对每个 $p$，
$$
    \boxed{\quad M_{p,n}\uparrow M_p<\infty,\qquad
                 \frac{P^{(2p)}(0)}{(2p)!}=(-1)^{p-1} M_p/p .\quad}     \tag{1}
$$
$P$ 在 $h=0$ 的 Taylor 级数有正半径当且仅当 $H_\infty<\infty$，此时它确实在零点附近代表 $P$。零半径的情形也能读出精确的增长率。在[扩充极限](limit.md)、[对数斜率](intercept.md)的候选输入下，令 $A=\lim L^\Delta \sqrt{G(Le_1)}$。则
$$
   \boxed{\displaystyle
        \lim_{p\to\infty}\frac{M_p^{1/p}}{p}
                          =\frac{2\Gamma_m A^2}{e\,\ell_m}.}          \tag{2}
$$
特别地，非负系数级数 $\sum_{p\ge1} M_p z^p/p!$ 的收敛半径为 $\ell_m/(2\Gamma_m A^2)$。纯幂等价于这个半径既不为零也不为无穷大。这里 $e$ 为自然常数。

### 逐层控制

[Lee–Yang 乘积 (2)][zero]用于有限站集，
$$
        P_n(h)=m^{-n}\sum_l \log(1+\lambda_{l,n} h^2) .
$$
其零处系数给 (1) 的有限版。$D_{n+1}$ 含 $m$ 份平移的 $D_n$，逐项的带号偶累积量均非负，故 $M_{p,n+1}\ge M_{p,n}$。由[数字稿 (5)](digit.md)，
$$
     \log Z_{j+1}(h)-m\log Z_j(h)
                  =\log\left(E\prod_{l<m} W_j^{(l)}(h)\right).       \tag{3}
$$
对正实轴，右边介于零和统一常数之间，因 GKS 和[数字稿 (4)](digit.md)。故 $P_n$ 有一致实函数极限。对任意 $\epsilon>0$，另有常数 $C_\epsilon,K_\epsilon$ 使所有 $n,p$ 满足
$$
 \boxed{\begin{split}
     M_{p,n}&\ge\max_{0\le j\le n} m^{-j}\lambda_{1,j}^p,\\
     M_{p,n}&\le C_\epsilon p\sum_{0\le j\le n}
          m^{-j}\big(K_\epsilon+(1+\epsilon)B_j\big)^p .
 \end{split}}                                                        \tag{4}
$$
下盖为单调性。若 $H_n\to\infty$，在 $|h|\le[(1+\epsilon)B_{j+1}]^{-1/2}$ 用[复盘 (7)](branch.md)的证明，所有充分大的 $j$ 均有 $\|W_j(h)-1\|_\infty=o(1)$。于是 (3) 右侧在该盘内用零点取零的全纯对数有统一上盖。由 Cauchy 估计求 $2p$ 次系数，乘 $p m^{-j-1}$ 再相加得上式。有限初段及 $P_0$ 用 $K_\epsilon$ 吸收。若 $H_\infty<\infty$，直接按同稿末节的共同盘，缩小后 (3) 同样有一致界，亦得 (4)。

$a_{j+1}/a_j\to1$ 给 $\log(1+B_j)=o(j)$，所以每个 $M_p<\infty$。乘积中对实 $h$ 求 $k\ge2$ 阶导数，一项的绝对值至多 $2(k-1)!\lambda_{l,n}^{k/2}$，用相邻两个整数次的上盖支付。零、一阶在实紧段直接用 $M_{1,n}$。因此 $P_n$ 的任意阶导数在紧段上一致有界，逐阶紧性给 $C^\infty$ 收敛和 (1)。若 $H_\infty<\infty$，共同盘上的一致收敛由 (3) 逐项给出。若发散，对 (4) 固定 $j$ 再送 $p$ 至无穷，用 $\lambda_{1,j}\sim B_j\to\infty$，Taylor 半径为零。

### 变动阶数

若 $B_j\to\infty$，另有更细的式子
$$
     M_{p,n}^{1/p}
         =(1+o(1))\max_{1\le j\le n} e^{-j\ell_m/p} B_j
               \qquad(n,p\to\infty),                              \tag{5}
$$
两者无相对速度限制，允许 $n=\infty$。由[截距稿 (2)](intercept.md)的零阶界，$\log(1+B_j)\le C(1+j)^{1-\kappa/2}$，用 $\log a_j=O(1+\sum_{i\le j}i^{-\kappa})$ 即可。快支可取 $\kappa=1$。因此在 (4) 上盖中 $j\ge p^{4/\kappa}$ 的部分至多是几何小尾，其余项数至多固定多项式，取 $p$ 次根不改主项。右侧最大值趋无穷，因任何固定 $j$ 最终可用，$B_j$ 无界，故最大指标也趋无穷。因此上盖的固定 $K_\epsilon$ 无影响，送 $\epsilon\downarrow0$。下盖同理使用[首根 (1)](edge-zero.md)。这是用实导数增长恢复每层累计量的精确公式。

若 $B_j/j\to c\in(0,\infty)$，用 $j$ 最接近 $p/\ell_m$ 的整数给下盖，$\sup_{y\ge0}y e^{-y\ell_m/p}=p/(e\ell_m)$ 给上盖，得 (2)。$c=0$ 时按任意 $\epsilon j$ 加常数上盖，同样给零；若 $H_\infty<\infty$ 可直接用 (4)。$c=\infty$ 时任意大倍数的下盖均可。由 $a_j\to A$，有 $c=2\Gamma_m A^2$，证明完成。

## 一个无穷测量的指数尾

每站的零点权取 $\mu_n=m^{-n}\sum_l\lambda_{l,n}\delta_{\lambda_{l,n}}$，总质量 $M_{1,n}$。有唯一弱极限 $\mu$，所有固定次矩收敛，且
$$
         \int_0^\infty x^j\,d\mu(x)= M_{j+1},\qquad
         \int_0^\infty\frac{d\mu(x)}{1+s x}
                                =\frac{P'(\sqrt s)}{2\sqrt s}\quad(s>0).
$$
二阶幂和给紧性，更高阶给矩传递，右式由实导数极限给出。右式确定有限测度，例如在 $s=1$ 求各阶导数给 $x\mapsto x/(1+x)$ 下、先乘 $1/(1+x)$ 的推前测度的全部矩。这里不靠无界区间的矩唯一。于是 (2) 等价于
$$
     \boxed{\displaystyle
          \sup\left\{a\ge0:\int e^{a x}\,d\mu(x)<\infty\right\}
                                   =\frac{\ell_m}{2\Gamma_m A^2}.}     \tag{6}
$$
当右侧严格正有限时，事实上
$$
                      \lim_{x\to\infty}\frac1x\log\mu([x,\infty))
                                        =-\frac{\ell_m}{2\Gamma_m A^2}.
                                                                        \tag{7}
$$
记右式绝对值为 $d$。上盖用 (6)。下盖以 $y^k d\mu(y)/M_{k+1}$ 为概率。由 (2)，$\log M_{k+1}=k\log(k/(e d))+o(k)$。对足够小固定 $\epsilon>0$，用 $\lfloor(1\pm\epsilon)k\rfloor$ 两个矩和 Markov 不等式，得到在该概率下 $yd/k$ 趋于一，离开任意固定邻域的概率指数小。具体在上尾 $1+\eta$，对数上界除 $k$ 后为 $(1+\epsilon)\log(1+\epsilon)-\epsilon-\epsilon\log(1+\eta)+o(1)<0$；下尾用负的 $\epsilon$ 和 $1-\eta$。故在 $[(1-\eta)k/d,(1+\eta)k/d]$ 上，$\mu$ 的质量至少 $M_{k+1}((1+\eta)k/d)^{-k}(1-o(1))$。取 $k=\lceil dx/(1-\eta)\rceil$ 再送 $\eta$ 至零，给 (7)。当 $A=0$ 时 (6) 直接给超指数上盖。$A=\infty$ 时 (6) 只直接给对数尾的上极限为零，后续另从有限体积读取。

[sign]: ../../20261211-ising-c4-09/cycle/path.md
[zero]: ../../20261211-tangent-uniqueness/field/zero.md
