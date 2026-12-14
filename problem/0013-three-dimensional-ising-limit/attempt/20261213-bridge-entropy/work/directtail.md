# 原格磁精度在所有充分远处都给严格正的跳率

## 1　结论及前提

只取题定临界三维最近邻零场无限自由态。设 $G(z)=E\sigma_0\sigma_z$，写
$$
     g(r)=G(\lfloor r\rfloor e_1),\qquad V(r)=r^3g(r),\quad r\ge1,
     \qquad Q=\mathcal F^{-1}(1/\widehat G).
$$
$g$ 此处是二点本身。在 $[0,1)$ 将 $V$ 延为常数一。格上 Fourier 反演用环面 $[-\pi,\pi]^3$ 及规范 Haar 测度。$Q$ 的主子阵作用见[精度稿第 4 节](precision.md)。采用[磁滑动界][scale]、[任意阶磁差分 (1)][diff]、[单条磁质量 (1)][mass]所用的候选前提和实际切线紧性。明确地，对 $R\ge r\ge1$，
$$
 c(R/r)^{b_-}\le V(R)/V(r)\le C(R/r)^{b_+},\qquad
           1<b_-\le b_+<2 .
$$
还用 $G(z)\asymp g(|z|)$ 和每条单位二点切线 $K_X$ 的径向性及正质量表示。以下结论均为纸面候选。

**原格的严格符号。** 令 $J_*(z)=-Q(z)$，$z\ne0$。有
$$
 \boxed{\quad J_*(z)\asymp \frac1{|z|^3 V(|z|)}
                 \quad(|z|\ge r_0),\qquad
 |\nabla^j Q(z)|\le\frac{C_j}{|z|^{3+j}V(|z|)}\quad(|z|\ge1).
 \quad}                                                            \tag{1}
$$
第一项特别给出统一的严格正下界。对任意固定 $j\ge0$，取正向差分 $\nabla_1=\tau_{e_1}-1$，则
$$
      (-1)^j\nabla_1^j J_*(n e_1)\asymp_j\frac1{n^{3+j}V(n)}
                                 \qquad(n\to\infty).                \tag{2}
$$
充分大门槛可依赖 $j$。不预设近处的符号。完整卷积满足 $\sum_z Q(z)=0$。

**加独立噪声的全尺度公式。** 取 $D>0$，$Q_D=\mathcal F^{-1}(1/(\widehat G+D))$。有固定 $D_0<\infty$，使对所有 $D\ge D_0$ 及所有 $z\ne0$，
$$
        \boxed{\qquad -Q_D(z)\asymp
                \frac{g(|z|)}{(D+V(|z|))^2} .\qquad}                \tag{3}
$$
$D$ 是每站协方差上加的常数，不需要界定总观测站数。$Q_D$ 因而是长跳对称游走的非负生成元，号取负生成元的约定。另见[有限修补](directrepair.md)，那里甚至能保持自方差及所有充分远的协方差完全不变。

## 2　真实精度的符号极限

先列 Fourier 估计。写 $\ell=|p|^{-1},\ p\ne0$，在零外有
$$
   \widehat G(p)\asymp V(\ell),\qquad
   |\partial^j\widehat G(p)|\le C_j \ell^j V(\ell),\qquad
   |\partial^j (1/\widehat G)(p)|\le C_j\ell^j/V(\ell).              \tag{4}
$$
对空间二幂片 $|z|\asymp l$，磁差分给 $|\nabla^m G|\lesssim_m l^{-m}g(l)$。确实在一端用带差分的半径 $cl$ 球外预测，另一端同半径普通磁预测。于是片 Fourier 的 $j$ 阶导数用分部求和和体积上界，至多
$C_{j,N}l^j V(l)(1+l|p|)^{-N}$。求和给上盖，并给出局部光滑性。片关于 $p$ 的一次范数至多 $C g(l)$，故全谱由该密度给出。正下盖在离零紧集上由棋盘条件方差给出，零附近也可直接由下文的紧性论证 得出。

具体地，若 $R\to\infty$ 取到实际切线 $X$，单位取 $G(Re_1)$ 的约定（取整无影响），则 $G(\lfloor R x\rfloor)/g(R)$ 在离零紧集上一致趋于 $K_X(|x|)$，这是二点分布收敛、差分界及单位选择的结果。按上段的片估计，
$$
         \widehat G(p/R)/V(R)\longrightarrow
               F_X(|p|^2)=8\pi^2\int_0^\infty
                            \frac{d\rho_X(m)}{|p|^2+m^2}
                                                                    \tag{5}
$$
在 $p\ne0$ 的紧集上按任意有限阶导数收敛。确实先保留 $\epsilon R\le l\le A R$ 间的光滑截断，用 Riemann 和，余项按滑动界与任意次分部求和一致消失。右方是[磁质量式][mass]的 Fourier 变换。它处处严格正，故在 $|p|=1$ 上用反证和切线紧性得 (4) 的第一式下界。最后一式由逆函数微分。特别地，$F_X(s)$ 在 $s\to\infty$ 趋零，$sF_X(s)$ 趋无穷，在 $s\downarrow0$ 时 $F_X(s)$ 趋无穷，均由 (4) 和严格滑动幂传递。

对 $1/\widehat G$ 在 $|p|\asymp1/l$ 作二幂分片，由 (4) 积分分部，其 $j$ 阶**空间**差分的 Fourier 逆至多
$$
             C_{j,N}\frac{(1+|z|/l)^{-N}}{l^{3+j}V(l)} .            \tag{6}
$$
这也包括零外最粗一片。几何求和给 (1) 的差分上盖，故绝对可和，零频值等于总和。令 $z/R\to x\ne0$，按 (5)–(6) 同样取尺度极限，得到
$$
    R^{3+j} V(R)\nabla^j Q(z)
            \longrightarrow
             \partial^j\mathcal F^{-1}_{\mathbb R^3}
                  [1/F_X(|p|^2)](x).                               \tag{7}
$$
这里 $j$ 也可用多指标，连续反演含 $(2\pi)^{-3}$。两端非绝对可积的大频部分都按光滑二幂片积分分部，(6) 给出小于 $\epsilon R$ 的片在此归一化后一致趋零。如此只在 $x\ne0$ 上读，零距离处的接触项无影响。

## 3　严格负号的由来

对每个 $d\ge0$，
$$
        \frac1{d+F_X(s)}
          =a+b s+\int_{(0,\infty)}\frac{s}{s+t}\,d\nu(t),
                \qquad a,b\ge0,\quad \int(1+t)^{-1}d\nu<\infty .
                                                                    \tag{8}
$$
可不调用外部函数论。先用有限正原子逼近 (5) 的质量谱，使 $F_X$ 在正轴逐点收敛。所得 $d+F$ 的实负极点之间严格递减，一隙一零，$d>0$ 时最左侧另有一零，次数已足。每个倒数函数的极点留数为负，分式分解即 (8)，其中 $a$ 是零端值、$b$ 是无穷端斜率。按 $s=1$ 的值，将 $a,b$ 视作 $[0,\infty]$ 两端原子，内部用 $d\nu(t)/(1+t)$。对这一族有限正测度取弱极限，核 $s(1+t)/(s+t)$ 在两端连续，给出 (8)。按第 2 节的幂界有 $a=b=0$，故 $\nu$ 非零。

于是离原点，
$$
 \mathcal F^{-1}_{\mathbb R^3}[(d+F_X(|p|^2))^{-1}](x)
       =-\frac1{4\pi |x|}\int t e^{-\sqrt t|x|}\,d\nu(t) .           \tag{9}
$$
对紧支离零位置测试，用 $s/(s+t)=1-t/(s+t)$，接触项消失。换序一侧由 (8) 的可积权及测试的 Fourier 快降，另一侧由指数衰减。右端取负后在半径上任意阶导数严格交错，因 $e^{-\sqrt t r}/r$ 为 $[\sqrt t,\infty)$ 上 Lebesgue 测度的 Laplace 变换。若 (1) 的下界或 (2) 不成立，取 $R=|z|$，沿反例列抽出方向与切线，(7)–(9) 给出严格正数，矛盾。这个论证容许每条列有不同谱。

## 4　全噪声交叉区间

要证 (3)，反设 $D\to\infty$ 时有坏点 $z$。若 $z$ 固定，则 $D^2[(D+\widehat G)^{-1}-D^{-1}]\to-\widehat G$，有可积控制，故 $-D^2 Q_D(z)\to G(z)>0$。否则取 $R=|z|\to\infty$，再抽取使 $D/V(R)\to d\in[0,\infty]$。

若 $d<\infty$，(6) 的 $j=0$ 上盖对 $(D+\widehat G)^{-1}$ 一致成立，因为 (4) 的逆微分中分母只增大。故 $R^3V(R)Q_D(z)$ 的极限就是 (9) 在单位向量处的值。若 $d=\infty$，去掉常数频率函数 $1/D$，考察
$$
                   T_D=\frac{D\widehat G}{D+\widehat G}.
$$
对 $z\ne0$ 有 $\mathcal F^{-1}T_D(z)=-D^2Q_D(z)$。$T_D$ 满足 (4) 中 $\widehat G$ 的导数上盖，且在 (5) 的尺度下有相同极限。在 $|p|\asymp1/l$ 的片上用 $C_N l^{-3}V(l)(1+R/l)^{-N}$ 作上盖，$b_+<3$ 保证 $l\gg R$ 的尾可和。故 $\mathcal F^{-1}T_D(z)/g(R)\to K_X(1)=1$。这覆盖全部相对尺度并证得 (3)。按 (4) 或 (3)，$Q_D$ 绝对可和且总和为零。

[scale]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[diff]: ../../20261213-single-source-dynamics/work/difference.md
[mass]: ../../20261211-conformal-locality/light/scalar.md

