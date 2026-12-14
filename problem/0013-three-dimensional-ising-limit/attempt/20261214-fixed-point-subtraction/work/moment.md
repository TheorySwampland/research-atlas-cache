# 质量相关尾的次项与临界能量

采用[换向响应](response.md)的符号、全部前提和测度。这里的 $b_{\rm tr}$ 是**单个迹场的二点**。零双迹指 [02 的远端核][table] $G_X^{\rm tr}(p,q)$ 恒零，不指 $b_{\rm tr}=0$。

## 1　宽步的两项

记
$$
 m_j(X)=\langle r^j\zeta,C_1\rangle,\qquad j=0,1,2,\ldots,\qquad
 G_p=2p\|e^{-pr}\zeta\|^2,\qquad
 \dot G_p=\partial_{\log p}G_p.
$$
由[投影熵稿][ent]及其所引余弦传播，$m_0=1$，其余各项有限。对每条实际切线，
$$
 \boxed{\begin{aligned}
    \mathcal R_X(1)&=G_{1/2}-A_1 m_1,\\
    \mathcal R'_X(1)&=-\dot G_{1/2}+A_1(1-m_2/2).
 \end{aligned}}                                                     \tag{1}
$$
把 $s$ 从正侧送到零。因为
$$
    I(1,s)=s^{-1}\big(1+(s^2-1)F(s,1)\big)
             =m_1+s(1-m_2/2)+O(s^2),
$$
而 $G_{(1+s)/2}=G_{1/2}+s\dot G_{1/2}+O(s^2)$，[换向响应 (1)](response.md)即给 (1)。这里 $\mathcal R'_X$ 为普通导数；$r$ 长端的指数权可由[换向响应 (5)](response.md)用于 $w_1$，再以 $C_1=(E_1-w_1)/A_1$ 还原。

$\dot G_{1/2}$ 按中心可积且积分为零。具体地，由 $G=A+\Delta$、[图传递 (1)–(2)][transfer]和 Cauchy 导数估计，$p$ 在固定正紧段时两项的对数导数分别为 $O(P(X))$ 和 $O(P(X)^2)$，$P$ 是该稿的迹包络。对 $A$ 项用 $a_p$ 的正下界及实轴附近一致的解析控制，对 $\Delta$ 用 $w_p$ 的图平方。故可由不变性对 $\Delta$ 求导，对 $A$ 用[回归平衡 (6)–(7)][ret]的导数版本。于是
$$
       \mathcal R'(1)=\int A_1(1-m_2/2)\,dm .
$$
这和 [03 压力 (1)][pressure] 的无权有号矩有区别。除非另证去权，不能将 $A_1$ 提出。若测度支在零双迹分支，则由 [02 对偶二次矩 (1)][dual] 逐条有 $m_2=2$。因此[换向响应 (9)](response.md)中的真实质量相关满足
$$
 \boxed{\qquad L(t)=e^{-t/2}\mathcal R(1)+O(e^{-(3/2+\eta)t}d),
             \quad \mathcal R(1)\ge d/2,\qquad t\to+\infty .\qquad} \tag{2}
$$
这里是 $e^{-3t/2}$ 项整个消失，未把 $L$ 本身判为零。若另取支持在 (Z+) 上的不变概率，保持 $0<d<\infty$ 即可同样使用，不需要那份测度来自原格访问次数。

## 2　一枚波的亏损只能由短长度支付

仍用 $w=w_1$。由 $\langle U,w\rangle=0$ 和[长平台 (4)][index]，有
$$
  \int_{[0,l]}\frac1r\,d\|P_r w\|^2\le C l^{2\eta}\Delta_1\quad(0<l\le1)
$$
（分二幂环求和）。对所有 $r>0$ 置
$$
     V(r)=\frac{(3r+1)(r-1)}{4r} e^r,\qquad y=\sqrt r\,e^{r/2}w .
$$
逐条有精确的能量表达
$$
 \boxed{\qquad
       \mathcal R'_X(1)=\|M y\|^2+\int V(r)\,d\|P_r w\|^2 .
       \qquad}                                                       \tag{3}
$$
确实在 $z=1$ 对 $\langle (H+1)w,e^{zr}w\rangle$ 求导时可在两槽间分配指数。严格地先以紧窗 $h$ 写
$$
 \langle(H+1)w,h^2w\rangle
              =\|M(hw)\|^2+\int(h^2-h'^2)\,d\|P_r w\|^2 .
$$
取 $h=\sqrt r e^{r/2}$ 乘平台，短端在 $[l,2l]$ 过渡，长端在 $[L,2L]$ 过渡。短端质量图误差用[图传递 (4)][transfer]，乘子上盖 $O(\sqrt l)$，导数平方以 $C/r$ 控制，二幂和收敛。长端用[换向响应 (5)](response.md)取 $\alpha>1/2$。左边的短端乘子 $h^2$ 导数有界，去短截断之差在图中趋零。长端可先把分配指数的配对写为 $\langle M(e^{zr/2}w),M(e^{zr/2}w)\rangle+(1-z^2/4)\langle e^{zr/2}w,e^{zr/2}w\rangle$，对乘过平台的波微分，再去平台。等价地在长端用 $h=e^{r/2}\sqrt r$ 的外侧分割，按局域性只配相邻段，每段两槽共同有 $O(\operatorname{poly}(L)e^{-(2\alpha-1)L})$ 余量。最后 $h^2-h'^2=V$ 给 (3)。

在零双迹测度上，(3) 的积分正好给
$$
     \int\left(\|M y\|^2+
               \int_{(1,\infty)}V(r)d\|P_r w\|^2\right)dm
       =\int\!\int_{(0,1)} |V(r)|d\|P_r w\|^2\,dm .                 \tag{4}
$$
所有项有限，同一 $\eta>0$ 给右侧 $r\le l$ 的贡献至多 $C l^{2\eta}d$。这把带号次项分成了两份各自非负、固定点各为零的量。以下给严格性及其尺度位置。

## 3　不能只在趋零的边界取负值

任意 $\Delta_1>0$ 的波有 $y\ne0$，因为短端上盖排除了零长度原子。由正质量，$\|M y\|>0$。还能对任一满足 (4) 的不变概率给出共同的定量下盖，只要 $\int b_{\rm tr}\,dm$ 有共同正下界。这包括前稿[零双迹回归 (Z+)][Z]。具体地，存在共同的 $l_0,c_0>0$，使
$$
     \boxed{\qquad
     \int\|M y\|^2\,dm\ge c_0,\qquad
     \int\|\mathbf1_{l_0\le r<1} w\|^2\,dm\ge c_0 .
            \qquad}                                                 \tag{5}
$$

先证 $\int\|w\|^2dm$ 有统一正下界。若否，对一列概率用不变性，$w_p$ 在任一正紧段的平均普通平方趋零。由于 $\Delta_1$ 一致有界且积分有正下界，可在每一份概率中选出 $X_i$，使 $\Delta_1\ge c>0$，且任意固定正有理 $p$ 上 $\|w_p\|\to0$，用有限前缀对角即可。令 $a_p,G_p$ 在这些点上取局部一致极限 $a(p),G(p)$。有理质量窗和长度上盖分别给出所需的紧性，$a$ 的正下界保持。$w_p=E_p-A_p C_p$ 普通趋零迫使
$$
  \frac{G((p+q)/2)}{p+q}
    = \frac{q A(q)-p A(p)}{q^2-p^2}\quad(p\ne q),\qquad A(p)=1/a(p),
$$
因右侧是 $\langle A_pC_p,A_q C_q\rangle$ 的极限。连续性给全部正实对。送 $q\to p$ 得 $G(p)=(pA(p))'$。因此 $G$ 在任意正区间的平均等于中点值。它仿射且有界，从而为常数。$pA(p)$ 在零端趋零，遂 $A=G$，违反所选 $\Delta_1=G_1-A_1\ge c$。

用[换向响应 (5)](response.md)的指数尾及本页第 2 节的短端上盖，$\int\|w\|^2 dm$ 的共同正份额落在某一正紧带 $[l,L]$。因此 $y$ 在此带也有共同正份额，且全轴上 $\int\|y\|^2dm$ 一致有界。由 [02 全偶首项 (1)][even] 的伴随，$\|P_L\mathbf1_{M\le a}\|\le C\sqrt{aL}$ 对 $aL\le1$ 成立。故
$$
       \|P_L y\|\le C\sqrt{aL}\,\|y\|+a^{-1}\|My\|.
$$
取足够小的固定 $a$，即得 (5) 首式。再用 (4) 和短端的 $C l^{2\eta}d$ 上盖，取足够小的 $l_0$，在 $[l_0,1]$ 上 $V$ 有界，得到次式。

因此若有非固定零双迹回归，投影熵的抵消必须由单位预解差本身在**一个固定的短长度带**上支付严格正量。这个条件比仅有符号不定的余弦响应或仅知某些紧带 Hardy 商为负更指定了试探波。未证明 (4) 两端严格失衡。一般双迹下 (3) 仍成立，不能删去 (1) 第二项。

[ent]: ../../20261213-bridge-entropy/work/entropic.md
[transfer]: ../../20261211-conformal-locality/ray/transfer.md
[ret]: ../../20261211-ising-c4-02-entropy/balance/return.md
[dual]: ../../20261211-ising-c4-02-entropy/beam/dual.md
[pressure]: ../../20261211-ising-c4-03-even-channel/ray/pressure.md
[table]: ../../20261211-ising-c4-02-entropy/beam/table.md
[index]: ../../20261213-bridge-entropy/work/index.md
[Z]: ../../20261213-bridge-entropy/work/return.md
[even]: ../../20261211-ising-c4-02-entropy/tile/even.md
