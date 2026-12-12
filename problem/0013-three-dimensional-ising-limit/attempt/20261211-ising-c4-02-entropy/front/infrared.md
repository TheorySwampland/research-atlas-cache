# 共同光荷谱带的低能秩一项

Lacia，`ising-02`。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线 $X$。在其增广网上，采用[全角 (1)、(3)](hankel.md)、12 [球面提取 (1)、(2)](../../20261212-ising-12-scale-flow/legendre.md)、t16y [全重数系数 (1)–(6)](../../20261211-scale-rigidity/sphere/transverse.md)、06 [短长度 (1)–(4)](../../20261211-c4-06-exterior-response/disk/short.md)、t16w [单磁质量 (1)](../../20261211-conformal-locality/light/scalar.md)、[滑动幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)及各自候选前提。磁偶侧还用 t16y [真空实向量的递推 (2) 后](../../20261211-scale-rigidity/mirror/vacuum.md)的单镜版本、t16w [偶单镜 (1)](../../20261211-conformal-locality/fold/vector.md)。使用真实零时圆盘代数与楔交的识别，取正质量全重数。真空在以下各式先去掉，另保留 07 [非真空零壳排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)。未使用伸缩不变概率。

## 一对谱端

写 $K(t)=K_X(t),\ g(t)=\sqrt{K(t)},\ h(L)=g(1/L)/\sqrt L$，$K(1)=1$。用 $E$ 表物理能量，$P_\lambda=\mathbf1_{P\le\lambda}$ 为 t16y [全方向光荷的共同上谱投影](../../20261211-scale-rigidity/traceprobe/band.md)。记
$$
       B_L=\mathbf1_{0<E\le L},\qquad
       \Phi_L=B_L X(0)\Omega,\qquad
       \mathscr B=\bigcup_{\lambda>0}P_\lambda\mathcal H .
$$
在非真空空间上有一份复线性泛函 $c_X:\mathscr B\to\mathbb C$，在翻号偶部分取零。在 $\lambda L\le1$ 下，有
$$
 \boxed{\begin{aligned}
    v=P_\lambda v:\quad |c_X(v)|&\le C\|v\|/g(\lambda),\\
    \|B_L v-c_X(v)\Phi_L\|&\le C(\lambda L)^\eta
                               \frac{g(1/L)}{g(\lambda)}\|v\|,\\
    \|B_L P_\lambda\Pi_{\rm even}\|&\le
                         C\left(\frac{g(1/L)}{g(\lambda)}\right)^2 .
 \end{aligned}}                                                       \tag{1}
$$
$\eta>0$ 和常数对 $X$ 一致，$\Pi_{\rm even}$ 是中心化的翻号偶投影。若 $C_\lambda\in P_\lambda\mathcal H$ 是 $c_X$ 限在此带的 Riesz 向量，内积右线性，则
$$
 \boxed{\quad
    \|P_\lambda B_L-|C_\lambda\rangle\langle\Phi_L|\|
             \le C(\lambda L)^\eta\frac{g(1/L)}{g(\lambda)},\qquad
         C_\lambda=P_\lambda C_\mu\quad(\lambda\le\mu).
  \quad}                                                             \tag{2}
$$
各 $C_\lambda$ 为翻号奇、普通空间角零，不由此断言静止自旋零。下文有两侧同阶的归一。

## 从能量读数到内部读数

$\|\Phi_L\|^2=2\pi\int_{0}^L(L-M)\,d\rho_X(M)\asymp g(1/L)^2$。上盖由 Laplace 公式，下盖可对 $K(C/L)$ 在能带 $E>L$ 的部分用 $e^{-C/2}K(C/(2L))$，$C$ 固定充分大后由滑动幂吸收。同样有 $\rho_X([0,L])\asymp h(L)^2$。

在 $v=P_\lambda v$ 上先取普通空间角 $m=0$。其余全体以及 $m=0$ 中的非零静止自旋在 $E\le L$ 的总范数至多
$$
                        C(\lambda L)^{3/2}\|v\|                    \tag{3}
$$
由全角 (1) 中 $q\ge2$ 及平方和。这一步没有将静止角投影后的向量放回共同上谱带。对普通角零整波取 12 球面提取，选固定实偶 $\chi$，$\chi(0)=1$，Fourier 原像光滑支在 $[-1,1]$，有 $e^{-c|M|^\alpha}$ 快降，$1/2<\alpha<1$。则
$$
 \begin{gathered}
     w=w_\lambda(v)=\chi(\lambda M)\int_{-1}^1 F_0(M s)\,ds/2,\\
        \Lambda\le\lambda,\qquad S=0,\qquad
                        \|w\|\le C\sqrt\lambda\,\|v\| .
 \end{gathered}                                                       \tag{4}
$$
$F_0$ 是 $m=j=0$ 的能量径向振幅，$w$ 属于内部空间。令 $I_L w$ 为在外动量取常值 $w$ 后截 $0<E\le L$，则
$$
    \|I_L w\|^2=2\pi\int_0^L(L-M)d\|\mathbf1_{M'\le M}w\|^2,\qquad
          \|B_L v-I_L w\|\le C(\lambda L)^{3/2}\|v\|.                \tag{5}
$$
为证第二式，按全角 (3) 在每个质量重数上有
$$
      F_0(E')=\int_0^\lambda J_0(2\sqrt{s(E'-M)})f(s)\,ds
$$
且 $f$ 的总二次范数至多 $C\|v\|$。对 $M\le L$ 及 $|E'|\le L$，由幂级数，该核与一之差至多 $C\lambda L$，再用 $|\chi(\lambda M)-1|\le C\lambda L$。因此每行误差至多 $C\sqrt{\lambda}(\lambda L)\|f\|_{L^2_s}$。对 $E\in[M,L]$ 积分，并加 (3)，得 (5)。

## 两个翻号扇区

在奇支对 (4) 用 06 短长度 (1)，取 $r=\lambda,\ R=1/L,\ j=2$。因为
$$
     \frac{\sqrt\lambda}{h(1/\lambda)}=\frac1{g(\lambda)},\qquad
    \sqrt{\lambda L}\frac{h(L)}{h(1/\lambda)}
                           =\frac{g(1/L)}{g(\lambda)},
$$
接 (5) 就得 (1) 前两行。取 $\eta$ 充分小，使得 $\eta+\beta<3/2$，其中 $\beta<3/4$ 为滑动上幂，则 (3) 可吸收。由
$$
         c_X(v)=\lim_{L\downarrow0}
                 \frac{\langle\Phi_L,v\rangle}{\|\Phi_L\|^2}        \tag{6}
$$
知系数与所用 $\lambda,\chi$ 等无关。

在偶支说明一次空间导数的用法。对任一 $S=0,\Lambda\le\lambda$ 的偶波 $w$，先分成楔反酉内部实结构下的两份实波，再按横反射分解。由 [06 短长度的单侧实性](../../20261211-c4-06-exterior-response/disk/short.md#正长度的一侧) 与[方向多项式 (2)](source.md)，只取一次纵导，得到
$$
              z=i p_x\widehat f(\lambda p) w\in V_{16\lambda},
                         \qquad \|z\|\le C\lambda^{-3/2}\|w\|.
$$
取 $f$ 为旋转不变的实小菱形窗，积分一。这一版本只须 $w$ 为普通向量，不需点源条件。具体先在 $u=0$ 用两枚宽 $\lambda$ 以内的实窗，依 06 (2) 及 $j=1$ 的低纵频可积性，再对全时空小平移磨光。因 $S=0$，各轴截面在无旋转推进标架相同，光向因子线性，故开弧实性可延拓到全方向，取两轴差给空间导数。对反射标量该波在 $x$ 镜奇，对赝标量在另一张空间镜奇。两者均可用 t16w 偶单镜 (1) 及 t16y 递推。得到
$$
             \|B_{3L} z\|\le C\lambda L
                     \frac{g(1/L)^2}{g(\lambda)^2}\|z\| .           \tag{7}
$$
这里只需 $\lambda L$ 充分小。说明保留实际比值的理由。有界元经欧氏替身后，单镜 (1) 的因子为 $(r/R)g(R)^2/g(r)^2$。在递推的第 $i$ 层 $r=16\cdot3^i\lambda$，代价相对首层至多 $C3^{(1+2\beta)i}$。取 08 的[实向量递推](../../20261211-ising-c4-08-even-spectrum/screen/compact.md)中 $n>1+2\beta$、$\epsilon 3^n<1/2$，真空小余项及末层的范数亦可吸收。可取阻尼时间 $R=1/(3L)$，乘回一次有界因子得 (7)。

反向在 $M\le L,\ L\le|\mathbf p|\le2L$，$\widehat f(\lambda p)$ 模有正下界。对角度积分，$p_x^2$ 的平均至少 $L^2/2$。故左侧至少为 $c L^{3/2}\|\mathbf1_{M\le L}w\|$，得
$$
       \|\mathbf1_{M\le L}w\|\le
          C(\lambda L)^{-1/2}
                       \frac{g(1/L)^2}{g(\lambda)^2}\|w\| .
$$
代回 (4)–(5)，因为 $2\beta<3/2$，得 (1) 末行。$\lambda L$ 与一可比时直接放大常数。取 $\eta<\alpha_0$，其中 $\alpha_0>1/2$ 是滑动下幂，即可在合并两支后取伴随得 (2)。

## 热核读出的对偶向量

$t>0$ 时记 $\psi_t=e^{-tE}X(0)\Omega$。对 $\lambda>0,\ R\ge\lambda$，
$$
 \boxed{\begin{aligned}
     \left\|\frac{P_\lambda\psi_R}{K(R)}-C_\lambda\right\|
           &\le C(\lambda/R)^\eta/g(\lambda),\\
        c_0/g(\lambda)\ \le\ \|C_\lambda\|&\le C/g(\lambda).
 \end{aligned}}                                                      \tag{8}
$$
第一式把 $e^{-RE}$ 写为 $\int_0^\infty R e^{-RL}B_L\,dL$，对 $X(0)\Omega$ 逐带读。在 $L\le1/\lambda$ 把 (2) 乘 $\|\Phi_L\|\le C g(1/L)$。在 $L>1/\lambda$，$g(1/L)\gtrsim g(\lambda)$，平凡界即可。两段的误差均至多
$$
        Cg(\lambda)^{-1}\int_0^\infty
                   R e^{-RL}(\lambda L)^\eta K(1/L)dL
               \ \le Cg(\lambda)^{-1}(\lambda/R)^\eta K(R).
$$
主项用 $\int R e^{-RL}\|\Phi_L\|^2 dL=K(R)$。

由 (1)，在 $P$ 的二幂带上绝对求和可将 $c_X$ 延至 $\operatorname{Dom}(1+P)^d$，任意 $d>\beta$。式 (6) 在此图仍成立，因 (6) 的每个商在 $P_\mu$ 上都受 $C/g(\mu)$ 控制，$\mu L>1$ 时由单调性直接得。显然 $c_X(\psi_t)=1$。由 t16y 谱带 (2)，高于 $\lambda$ 的 $P$ 尾对这个泛函的费用至多
$$
       C\sum_{j\ge0}
           \frac{g(t)}{g(2^{j+1}\lambda)}
            (1+2^j\lambda/t)^{\beta-1/2}e^{-2^j\lambda/t}.
$$
取 $t=c\lambda$，$c$ 为充分小的固定常数，则不超过 $1/2$。于是 $|\langle C_\lambda,\psi_t\rangle|\ge1/2$，由 $\|\psi_t\|=g(2t)\le C_c g(\lambda)$ 得下盖。

## 换元

在 $\mathscr B$ 上 $c_X$ 在保时向连通 Lorentz 群下不变。该群元将原共同谱带送到固定倍共同谱带，见 t16y [平方根传播 (5)](../../20261211-scale-rigidity/traceprobe/tube.md)。原低能误差在变换后只需放宽能量固定倍，且磁点是标量，故由 (6) 得出。还对每个未来因果平移生成元 $H_v$ 满足
$$
                  c_X(\cos(t\sqrt{H_v})w)=c_X(w)
                              \qquad(w\in\mathscr B).
$$
同稿 (2) 保证左侧可用，低带上的乘子与一之差为 $O_{t,v}(L)$。这两种恒等式都按相容谱带分布读。特别 $C_\lambda$ 不一定在推进下不变。

若一份波同时支在 $Q_+\le A,Q_-\le B$，$A,B>0$，由 12 [双上端 (1)](../../20261212-ising-12-scale-flow/cone/triangle.md)及沿轴推进得到
$$
                |c_X(w)|\le C\|w\|/g(2\sqrt{AB}) .                  \tag{9}
$$
取 $\tau=\sqrt{B/A}$ 使 $\tau A+B/\tau=2\sqrt{AB}$ 即可。没有得到只以单侧上端控制的泛函，也未把 $C_\lambda$ 从物理空间直接当成内部空间的调和初值。
