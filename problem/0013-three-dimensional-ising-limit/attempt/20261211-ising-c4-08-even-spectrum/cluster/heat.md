# 单磁热波和线段中点密度的符号判据

本端 ising-c2-08，Lacia。固定[入口](../ATTEMPT.md)的模型和完整 C。采用 t16w 的[单磁质量支撑](../../20261211-conformal-locality/light/scalar.md)、[单切线线段公式 (1)](../../20261211-conformal-locality/light/single.md)、[比较维数的长度截断 (3)–(5) 及等号](../../20261211-conformal-locality/escape/length/upper.md)、[一阶调和矩的参考修正](../../20261211-conformal-locality/escape/length/average.md#计算参考修正)及[中点回归选择](../../20261211-conformal-locality/escape/length/README.md)的候选输入。特别包括 02 [端点平衡 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)和 07 [排除慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。以下不预设实际切线有尺度律，也不需要先在角空间上实现联络。

## 两个单值条件

取任意实际切线 $X$。用[单磁压力](magnet.md)的质量嵌入 $J_X$ 和谱 $\rho_X$，$H=\mathsf M^2$，$\Lambda$ 为真实截锥长度，$K_X(1)=1$。对 $t>0$ 置
$$
 \begin{aligned}
    f_a(m)&=e^{-a m^2},\qquad U_t=J_X f_{t/2},\qquad
       h_X(t)=\int_0^\infty e^{-t m^2}\,d\rho_X(m),\\
    j_X^{\rm heat}(t)&=\mathcal J_X(U_t,U_t)\\
       &=2\Re\langle\Lambda H^2 U_t,\Lambda U_t\rangle
                  -2\|\Lambda H U_t\|^2+8\|\mathsf M U_t\|^2 .
 \end{aligned}
$$
$P_X(r,w)$ 是 t16w 线段公式中两端为零的双原函数，$0<w<1$。下列任一项足以推出**完整 Comparator C**。

1. 对每枚实际切线都有 $j_X^{\rm heat}(1)\le0$。
2. 对每枚实际切线都有
   $$
          -\partial_w^2 P_X(1,1/2)=\Lambda_{X,a_0}(1,1/2)\le0.       \tag{1}
   $$
   这里右端是内段的分离密度，接触参数 $a_0$ 任意。它与真长度算子 $\Lambda$ 是不同对象。

因此，若 C 失败，至少一枚实际切线在热波的单个参数上给严格正压力，也至少一枚在双原函数的中点给严格负二阶导数。未要求两枚切线相同。比较 t16w [中点判据 (1)](../../20261211-conformal-locality/escape/length/README.md)，该判据测 $P_X$ 的值，本页 (1) 直接测**内段密度的值**。这两个单值条件目前都没有从物理网证明。

## 差方向的二阶导数

先省略 $X$。按 t16w 的记号，
$$
   D(a,b)=\langle f'_a,f'_b\rangle_{L^2(\rho)}
                     -\langle\Lambda J f_a,\Lambda J f_b\rangle .
$$
撇号为质量微分。$D$ 在正实参数上实对称。$\partial_-=\partial_a-\partial_b$。直接对两项求导，
$$
  \begin{aligned}
    -\partial_-^2 D(t/2,t/2)&=j^{\rm heat}(t),\\
   -\partial_w^2 P(r,1/2)
       &=2\sqrt\pi\int_0^\infty l^{1/2}e^{-r^2l}
                  \left.t^2 j^{\rm heat}(t)\right|_{t=1/(4l)}\,dl\\
       &=\frac{\sqrt\pi}{4}\int_0^\infty
                       t^{-1/2}e^{-r^2/(4t)}j^{\rm heat}(t)\,dt .
  \end{aligned}                                                     \tag{2}
$$
第一式中质量导数项为 $4ab\int m^2 e^{-(a+b)m^2}d\rho$，所以贡献 $8\|\mathsf M U_t\|^2$。第二式用 $a=tw,\ b=t(1-w)$。单磁支撑稿在正实轴附近复扇区的图上盖及 Cauchy 给
$$
      |j^{\rm heat}(t)|\le C\big(t^{-1-\delta_-}+t^{-1-\delta_+}\big),
           \qquad 0<\delta_-\le\delta_+<1/4 .                        \tag{3}
$$
这些上盖亦控制固定小中点邻域中相应导数，足以求导和换元。

## 参考修正的中点曲率

固定任意 $\delta>0$，比较维数为 $\delta+1/2$。按 t16w [长度上盖 (3)–(5)](../../20261211-conformal-locality/escape/length/upper.md)，令 $G_{a,T}$ 为参考长度平方超过 $T$ 的输入，$W_a(T)=\mathbf1_{\{\Lambda^2\le T\}}J G_{a,T}$，则
$$
 \begin{aligned}
  E_\delta(a,b)
     &=\int_0^\infty\langle G_{a,T},G_{b,T}\rangle_{L^2(\rho)}dT
                                         -\langle f'_a,f'_b\rangle_{L^2(\rho)},\\
         \langle W_a,W_b\rangle&=D(a,b)+E_\delta(a,b).
 \end{aligned}                                                       \tag{4}
$$
$W_a$ 的内积包括 $dT$ 积分。定义
$$
   k(l)=e^{-l/2}(1-e^{-l})^{-3/2},\qquad
   B_\delta(t)=\int_0^\infty k(l)\big[t^\delta h(t)
                          -(t e^{-l})^\delta h(t e^{-l})\big]\,dl .
$$
有
$$
       \boxed{\quad
       -\partial_-^2 E_\delta(t/2,t/2)
          =\frac8\pi\,t^{-1-\delta}(t\partial_t)B_\delta(t) .
       \quad}                                                        \tag{5}
$$
核 $k$ 在零端为 $O(l^{-3/2})$，必须保留差。$l$ 大时 $h(t e^{-l})$ 至多按 $e^{\delta_+ l}$ 增长，$k$ 给 $e^{-l/2}$，所有固定阶 $t\partial_t$ 导数可用同一指数。

先用幂测度 $d\rho_\eta=m^{2\eta-1}dm$，$0<\eta<\min(\delta,1/4)$。令 $\beta=\delta-\eta,\ a=tw,\ b=t(1-w)$。按所引一阶调和矩稿的[共同 Gamma 变量计算](../../20261211-conformal-locality/escape/length/average.md#计算参考修正)，
$$
    E_\delta(a,b)=4t h(t)\,\mathbb E\min(wU,(1-w)V),
         \qquad h(t)=\tfrac12\Gamma(\eta)t^{-\eta},
$$
$U,V$ 独立，均为率一、形状 $\beta$ 的 Gamma 变量。对固定 $U,V$，最小值在 $w=V/(U+V)$ 处的斜率下降 $U+V$。该比值与和独立，比值为对称 Beta 分布，和的均值为 $2\beta$。$\partial_-=t^{-1}\partial_w$，故左边为
$$
    \frac{8h(t)}{t}\,\beta
       \frac{2^{2-2\beta}\Gamma(2\beta)}{\Gamma(\beta)^2}
       =\frac{8h(t)}{\pi t}\,\beta
                   \int_0^\infty (1-e^{-\beta l}) k(l)\,dl .
$$
等式由 Gamma 倍元式及
$\int(1-e^{-\beta l})k(l)dl=2\beta\,\mathrm B(\beta+1/2,1/2)$，后者令 $x=e^{-l}$ 再对 $2\sqrt{x/(1-x)}$ 分部得到。右边正是 (5)。

向任意真实磁质量测度传递时，对每个固定 $t>0$ 将 (5) 两侧写成质量单点测度的核。下段说明两核在 $m>0$ 连续，并可按上述幂测度绝对换序。右侧在 $l$ 近零用对数导数，大端用 $\eta<1/4$。由已证的幂测度计算，差的 Mellin 积分在上述 $\eta$ 的实开区间为零。由 Mellin 变换的全纯唯一性与 Fourier 唯一性，差核恒零。

具体可在固定中点先求导。由上盖稿 (3) 的 $B_a(p,m)$ 和 (4) 的 Plancherel 式，$a\mapsto G_{a,\cdot}$ 在正轴附近的固定小复扇区全纯，且范数平方至多 $C_\delta(a^{1-\delta_-}+a^{1-\delta_+})$ 于实轴，复盘内以 $|a|$ 代 $a$。确实令 $u=|a|p$，当 $|u|\le c$ 时 $B_a-f_a$ 在 $L^2(\rho)$ 中的模至多 $C|u|(|a|^{-\delta_-/2}+|a|^{-\delta_+/2})$，由分母在小盘内的微分估计。余段用
$$
 |1-4iap|\asymp1+|u|,\qquad
       \Re\frac{a}{1-4iap}=\frac{\Re a}{|1-4iap|^2}
$$
得到 $B_a$ 的平方范数至多 $C(1+|u|)^{-2\delta+2\delta_+}(|a|^{-\delta_-}+|a|^{-\delta_+})$。以 $du/u^2$ 积分即可。Plancherel 式对复参数由原长度尾表达式或解析延拓成立。各阶 $a\partial_a$ 导数由 Cauchy 仍有此上盖。该证明同样适用于幂测度和局部一致的一族单点测度。因此直接把 (5) 两侧在固定 $t$ 的单点核作 Mellin 变换即可，所得各项可分别绝对换序，最终再对真实 $\rho$ 积分。这证明 (5)。

## 一份正的尺度平均

置 $w(t)=W_{t/2}$，$g(t)=\|w(t)\|^2$。由 (2)、(4)、(5)，
$$
     j^{\rm heat}(t)+\frac8\pi t^{-1-\delta}(t\partial_t)B_\delta(t)
                        =16\|w'(t)\|^2-4 g''(t).                   \tag{6}
$$
此处撇号为 $t$ 微分。因为 $\partial_-^2=(\partial_a+\partial_b)^2-4\partial_a\partial_b$，两槽同时以速度 $1/2$ 变化，故第一项的系数确为十六。

选 $r>0$，令 $b_r(t)=t^{1/2}/(1+t/r)$。有严格的下盖
$$
 \int_0^\infty b_r(t)(16\|w'\|^2-4g'')dt
            \ge 2\int_0^\infty b_r(t)t^{-2}g(t)\,dt .               \tag{7}
$$
事实上左边除以四，分部后等于
$$
       4\int\|(\sqrt{b_r}\,w)'\|^2dt+
                   \int b_r(\log b_r)'' g\,dt.
$$
第一项用半轴 Hardy 不等式下盖 $\int t^{-2} b_r g$，可直接展开 $\int\|u'-u/(2t)\|^2$。第二项用 $(\log b_r)''\ge-1/(2t^2)$。所有截断误差消失，因 $g,\|t w'\|^2,\|t^2w''\|^2$ 均受 $C_\delta(t^{1-\delta_-}+t^{1-\delta_+})$ 控制。特别在零端要求 $\delta_+<1/2$。若 (7) 右边为零，$W_a=0$ 对所有 $a>0$ 成立，由[上盖等号](../../20261211-conformal-locality/escape/length/upper.md#一处等号)知 $X$ 是磁维数 $\delta+1/2$ 的固定点。故非固定时右边严格正。

令
$$
     L_X(r)=r^{-1/2}\int b_r(t)j_X^{\rm heat}(t)dt,\qquad
     M_X(r)=\int_0^\infty \frac{v^{-1/2}}{1+v}h_X(rv)\,dv .
$$
由 (2) 的末行，对轴距 $s>0$ 乘 $s e^{-s^2/(4r)}$，再对 $s$ 积分，得到
$$
           \int_0^\infty s e^{-s^2/(4r)}
                       [-\partial_w^2P_X(s,1/2)]ds
                    =\frac{\sqrt{\pi r}}2 L_X(r).                  \tag{8}
$$
绝对换序用 (3)。此外取 $F_\delta(x)=e^{\delta x} M_X(e^x)$，在 (6) 两侧乘 $b_r(t)/\sqrt r$ 再令 $t=rv$，由 (7) 得非固定时
$$
     \boxed{\quad L_X(e^x)+\frac8\pi e^{-\delta x}
          \frac{d}{dx}\int_0^\infty k(l)
                [F_\delta(x)-F_\delta(x-l)]\,dl>0 .\quad}           \tag{9}
$$
换元中权为 $b_r(t)dt/(\sqrt r\,t)=v^{-1/2}dv/(1+v)$。小 $l$ 保留差，大 $l$ 用 $\delta_+<1/2$，可交换导数和积分。

## 从热尺度回到原格

对每个 $X$ 定义 $\Delta(X)>0$ 为唯一根
$$
       \int_0^\infty k(l)
        \left[1-e^{-\Delta(X)l}
                  \frac{M_X(e^{-l})}{M_X(1)}\right]dl=0 ,
      \qquad
       A(X)=\int_0^\infty l\,k(l)e^{-\Delta(X)l}
                      \frac{M_X(e^{-l})}{M_X(1)}\,dl .
$$
$\Delta=0$ 时严格负，因为 $M_X$ 严格递减。严格递增性显然。当参数趋于正无穷，近零段中 $\int k(l)(1-e^{-\Delta l})dl$ 无界增长，而 $\int k(l)e^{-\Delta l}(M_X(e^{-l})/M_X(1)-1)dl$ 有共同上界。故根存在唯一。$h_X$ 及对数导数在正轴紧段连续依赖于 $X$，由磁二点的 Laplace 唯一性、谱增长上盖和分离核连续性得到。上述共同界及小 $l$ 的一次差给根和 $A$ 连续，且 $A>0$。沿轨道导数连续有界。

令 $\sigma_s X=X(e^s\,\cdot)/\sqrt{K_X(e^s)}$，则 $M_{\sigma_s X}(r)=e^{-s}M_X(e^{2s}r)/K_X(e^s)$。在 (9) 取 $x=0$、$\delta=\Delta(X)$，先固定比较参数求导再用隐函数公式，得
$$
       \frac{L_X(1)}{M_X(1)A(X)}
                            -\frac4\pi\dot\Delta(X)>0
                   \qquad(X\text{ 非固定}).                          \tag{10}
$$
因热时间按长度平方缩放，这里有因子 $1/2$。若每枚切线 $L_X(1)\le0$，则 $\dot\Delta$ 在非固定集严格负。该集若非空，02 的[端点平衡 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)允许对有界连续函数的有界轨道导数使用仅一侧可积的零积分结论。对 $-\dot\Delta$ 使用，其负部为零，矛盾。这里用的是该稿从原格选出的不变测度，不能以任一游走轨道的长度测度代替。

最后 $\Lambda_{\sigma_s X}$ 按长度除以 $e^s$ 搬运，$j_{\sigma_s X}^{\rm heat}(t)=e^s j_X^{\rm heat}(e^{2s}t)/K_X(e^s)$，由磁质量测度变换及压力型逐项可见。因此第一条单值条件给所有 $t$ 上非正，第二条由 (2) 和同一缩放给所有轴距的中点密度非正。两者各自都推出 $L_X(1)\le0$，第二条用 (8)。由此排除非固定切线，再按所引[中点回归选择](../../20261211-conformal-locality/escape/length/README.md#平衡平均)的末步得到全正实格距的场律及全部混合矩收敛、非零性和任意确定正归一化的非零切线只差正常数。本页没有从这些条件推出或要求原格纯幂。
