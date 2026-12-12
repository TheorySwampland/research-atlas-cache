# 不用时间轴宽的零质量方向系数

固定题定三维单位键最近邻、精确临界、零场无限自由态的一枚实际磁切线，在增广网上去真空。使用 12 [Casimir 筛阶 (1)–(5)][sieve]，特别是[同时保留长度与有限静止自旋][intersect]的证明，06 [短长度首项 (1)][short]，02 [全角 Hankel (3)][hankel]、[共同低能 (1)–(9)][infrared]和本端[能量传播 (1)–(5)][tube]及各自所列候选输入。不用[最高角稿](ladder.md)的时间轴有限宽，不要求二点幂或伸缩平均。

记 $P_l$ 为全方向二次光荷的共同低谱，$Z=\sqrt P$，$\mathscr B=\bigcup_l P_l\mathcal H$。物理能量动量 $(E,p_1,p_2)$，$p_\pm=p_1\pm i p_2$。单磁列的单位是 $X(0)\Omega$，即该列上恒一代表点波。其谱范数取 $d\rho_X(M)\,dE\,d\phi$，$E\ge M>0$，$\phi$ 为动量极角。$K_X(1)=1$，$g_X=\sqrt{K_X}$，$h_X(L)=g_X(1/L)/\sqrt L$。用 02 的
$\rho_X((0,L])\asymp h_X(L)^2$。$\alpha,\beta$ 是滑动下、上幂，$1/2<\alpha\le\beta<3/4$。

## 系数与尺度

<!-- dag
id: mirror-casimir-charge
claim: 每枚实际切线，无需时间轴谱宽或二点幂，共同有限谱波的单磁投影在零质量方向有每个固定次数 j、角频 m 的相容系数。按系数在 Z 不超过 r 上的 Riesz 平方范数，量级为 r 的 4j 次幂除以 K_X(r²)，常数允许依赖 j。用 12 的 Casimir 筛阶后的特定 Laurent 系数送 06 的静止有限自旋首项。
use: [../../20261212-ising-12-scale-flow/casimir.md#真实长度与有限静止自旋同时保留, ../../20261211-c4-06-exterior-response/disk/short.md#低质量首项, ../../20261211-ising-c4-02-entropy/front/hankel.md, ../../20261211-ising-c4-02-entropy/front/infrared.md, ../traceprobe/tube.md]
-->

取整数 $j\ge0,\ |m|\le j$，$l=|m|$，$q=j-l$。对 $v\in\mathscr B$，其单磁分量的普通角 $e^{im\phi}$ 行按 02 的整性写作
$$
       e^{im\phi}(E^2-M^2)^{l/2}F_m(M,E)
                =p_{\operatorname{sgn}m}^{\,l} F_m(M,E).
$$
$l=0$ 时前因子为一。$F_m$ 只要求逐物理质量对 $E$ 整。定义
$$
 \boxed{\quad c_{j,m}^X(v)=
    \lim_{\epsilon\downarrow0}
       \frac{\displaystyle\int_{(0,\epsilon]}
                   [E^{q}] F_m(M,E)\,d\rho_X(M)}
            {\rho_X((0,\epsilon])}.\quad}                            \tag{1}
$$
这里 $[E^q]$ 是 Taylor 系数，含 $1/q!$。此极限存在，且在每个共同带内连续。记 $C_{j,m}^X(r)$ 为其在 $Z\le r$ 带上的 Riesz 向量，内积对第二槽线性。它们按投影相容。置 $N_{j,m}^X(r)=\|C_{j,m}^X(r)\|^2$，则
$$
 \boxed{\qquad
        N_{j,m}^X(r)\asymp_j \frac{r^{4j}}{K_X(r^2)},
                     \qquad 0<r<\infty .\qquad}                     \tag{2}
$$
常数在实际切线间共同，未作 $j$ 增长估计。若另有[有限宽下的整展开](mode.md)，(1) 就是该稿的 $c_{j,m}$。一般不主张 $M$ 有逐点解析延拓。

### 无负质量幂的筛选

先在 $Z\le1$ 工作，取偶质量窗 $\chi(0)=1$，Fourier 原像光滑紧支于 $[-1,1]$，快降如 $C e^{-c M^\gamma}$，$1/2<\gamma<1$。在 12 筛阶稿用 Casimir 指标 $h=j$，将普通角 $m$ 行在**全静止重数**上的径向整函数换成该稿的正交分量 $\mathcal P_j^{ln}$。此处上标 $l,n$ 在该稿按每个静止自旋重新计算，静止零行才两者均为本文的 $l$。取光坐标 $b=(E-p_1)/2,\ k=p_2,\ \zeta=(2b)^{-1}$。在消去 $k^2=2E/\zeta-\zeta^{-2}-M^2$ 后，取偶部的
$$
                       [\zeta^{-l}E^q] .
$$
乘 $\chi(M)$ 后所得 $w$ 有 $\Lambda\le1,\ |S|\le j$ 两份**同时的**支撑，$\|w\|\le C_j\|v\|$。这里用 12 [保留交的证明][intersect]中在对筛阶指标求和**之前**的结论。该页 (5) 给逐质量上盖，乘窗后可平方求和。若普通角记号反向，代入该稿 $-m$ 即可。可先留翻号奇，因为单磁在该扇区。

静止零行上直接看多项式 $(E-\zeta^{-1}\pm i k)^l$。化为关于 $k$ 的一次余式后，其偶部的 $\zeta^{-l}$ 系数为
$$
              d_l=1\quad(l=0),\qquad
              d_l=(-1)^l2^{l-1}\quad(l>0).
$$
确实只须将 $k^2$ 换成 $-\zeta^{-2}$ 并略去 $E$，剩余偶二项式系数和即得。于是 $w$ 的单磁内部投影等于
$$
       d_l\chi(M) [E^q]\big(\mathcal P_j^{ll} F_m\big)(M,E).
$$
投影先在变元 $x=E/M\in[-1,1]$ 上用权 $(1-x^2)^l$ 取次数 $q$ 的正交层，再写回 $E$。在 $0<M\le1$，
$$
   [E^q]\big(\mathcal P_j^{ll} F_m\big)(M,E)
        =[E^q] F_m(M,E)+O_j(M D_m(M)),\qquad
   \|D_m\|_{L^2(d\rho_X)}\le C_j\|v\|.                              \tag{3}
$$
因为次数小于 $q$ 的项被消去，$E^q$ 经此投影的首项系数仍为一。在 $E=Mx$ 上的 Taylor 余项至多 $C_j M^{q+1}D_m(M)$，由 12 [筛阶稿 (3) 后][sieve]的 Hankel 整延拓上盖，$D_m$ 可取这一行的能量二次范数乘常数。固定 $j$ 的投影及取 $x^q$ 系数有界，换回 $E$ 后恰余一次 $M$。这说明为何没有对真实长度向量施加任何负质量幂。

### 取磁首项及换单位

对 $w/d_l$ 用 06 [短长度 (1)][short]，静止带上端不足二时用二。再投到单磁内部列，存在复系数 $c$ 使 $|c|\le C_j\|v\|$，且在 $0<\epsilon<1$ 上
$$
        \|[E^q]F_m-c\|_{L^2((0,\epsilon],d\rho_X)}
              \le C_j\big(\epsilon^\eta h_X(\epsilon)+\epsilon\big)
                                               \|v\| .              \tag{4}
$$
用到了 (3) 和 $\chi(M)-1=O(M^2)$。因 $h_X(\epsilon)\gtrsim\epsilon^{\beta-1/2}$，右侧是 $o(h_X(\epsilon))$。Cauchy 给 (1)，$c$ 正是该极限。规范 $j=m=0$ 时，02 [共同低能 (4)–(6)][infrared]用同样的常数项平均，所以是同一个泛函。

若 $Y=X_{[s]}$ 是按长度 $s$ 换单位的场，则 $Z'=Z/\sqrt s$，物理能量动量乘 $s$，$X(0)\Omega$ 换成 $X(0)\Omega/g_X(s)$。在同一向量上
$$
  c_{j,m}^Y=g_X(s)s^{-j} c_{j,m}^X,\qquad
  N_{j,m}^Y(r)=K_X(s)s^{-2j} N_{j,m}^X(\sqrt s\,r).                 \tag{5}
$$
确实 $F_m^Y(M',E')=g_X(s)s^{-l} F_m^X(M'/s,E'/s)$，质量测度除变量推前外只变一个常数，(1) 中抵消。取 $s=r^2$ 即得 (2) 上盖。

下盖仍只须做 $Z\le1$。按 02 [低能 (8)][infrared]，取 $Z\le1/2$ 且普通角零的 $v$，$c_{0,0}(v)=1,\ \|v\|\le C$。先用[能量传播 (3)][tube]乘一枚 $h(\sqrt E)$，其中 $h(0)=1$，$h$ 为实偶 Schwartz 函数，Fourier 支撑充分小。再乘 $p_{\operatorname{sgn}m}^{\,l}E^{j-l}$。全部向量仍在 $Z\le1$，因每一固定次动量微分保持共同带，范数至多 $C_j$。按 (1)，新向量的 $c_{j,m}$ 恰为一，证下盖。

## Lorentz 作用

<!-- dag
id: mirror-casimir-boost
claim: 无时间轴有限宽假设，零质量方向的第 j 阶系数在保时向实 Lorentz 群下恰按零向锥上的 j 次齐次多项式变换。因此相邻角行的精确推进配对仍成立。没有将非零质量系数当作 m 的解析延拓。
use: [mirror-casimir-charge, mirror-angular-shift]
-->

令 $c_j(\theta)=\sum_{m=-j}^j e^{im\theta}c_{j,m}$。若
$g^{-1}(1,\cos\theta,\sin\theta)=b(1,\cos\theta',\sin\theta')$，
则
$$
               c_j(\theta)(U_g v)=b^j c_j(\theta')(v).              \tag{6}
$$
先取有限多个普通角。单磁投影与实 Lorentz 变换对易。对每个输入角，在 $E$ 上将 $F_m$ 展到总次数 $j$，连同 $p_{\operatorname{sgn}m}^{\,l}$ 一起看成三动量的多项式，系数允许依赖 $M$。代入 $g^{-1}$ 后仍按总次数分层。取输出角 $m'$，$l'=|m'|$，在任一单项中以 $p_+p_-=E^2-M^2$ 化简后，剩下 $p_{\operatorname{sgn}m'}^{\,l'}$ 乘 $E$ 的多项式。总次数低于 $j$ 不贡献 $E^{j-l'}$，总次数等于 $j$ 只用以 $E^2$ 替换每次配对的首项，正是零质量方向的代换。

核对高次项对 (1) 的影响。对固定 $M$ 在 $|E|=2M$ 上按角作 Fourier 提取，$p_\pm=\sqrt{E^2-M^2}\,e^{\pm i\phi}$，变换前后所有坐标模至多 $C_g M$。在正实壳识别后可用这些代换作整延拓，因逐项配对后只有 $E^2-M^2$，有限输入角的 Taylor 展开在复紧集绝对收敛。余项在此圆上为 $O_{g,j,v}(M^{j+1}\sum_m D_m(M))$，实际只需固定的角数与门槛。除以输出角前因子再用 Cauchy，$E^{j-l'}$ 系数至多 $C M\sum_m D_m(M)$，由 (4) 同一归一化可去掉。于是 (6) 对有限输入角成立。普通角截断保持原共同带，$U_g$ 把它送到一份固定更宽带，故按连续性给一般情形。

由 (6)，[相邻角移 (3)–(5)](shift.md#反厄米性给出的精确配对)的推导完全保留，即使没有该稿的宽度前提。这里只复用从推进到谱量配对的算子推导，不使用该稿 (1) 的 $j$ 一致上盖。应用见[长段](long.md)。

[sieve]: ../../20261212-ising-12-scale-flow/casimir.md
[intersect]: ../../20261212-ising-12-scale-flow/casimir.md#真实长度与有限静止自旋同时保留
[short]: ../../20261211-c4-06-exterior-response/disk/short.md
[hankel]: ../../20261211-ising-c4-02-entropy/front/hankel.md
[infrared]: ../../20261211-ising-c4-02-entropy/front/infrared.md
[tube]: ../traceprobe/tube.md
