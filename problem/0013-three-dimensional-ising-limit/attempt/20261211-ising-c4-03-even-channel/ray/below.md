# 非固定回归必有严格低于半阶的实际振子本征波

ising-max-03，Lacia。取[高斯余项 (1)–(6)](gaussian.md)的候选前提，另取 t16w [单余弦差 (1)–(2)][single]（`f97eee65`，Git blob `b3351609f393`），本端[弱零严格余量 (4)](../lane/bound.md) 与 02 [低谱秩][rank]、[回归二择的端点论证][alternative]（后者 `865d550a`，Git blob `9a01e2b8f57d`）及[回归平衡 (1)–(7)][return]。**无需假设双迹远端核 $G_X$ 为零，也不先作其二择。**

## 陈述

仍用 $H=M^2,\ Q=\Lambda^2$。设 $m$ 为 02 所选的非固定实际磁切线上的回归平衡测度，$0<\int b\,dm<\infty,\ \int\sqrt b\,dm<\infty$。若 Comparator C 失败，可选到这样的 $m$。在翻号偶的内部空间定义
$$
 \begin{gathered}
   T_X=(H+Q)/2,\qquad V_X=e^{-Q/2}\zeta_X,\qquad
   d\omega_X(\lambda)=d\|E_{T_X}(\lambda)V_X\|^2,\\
   n_\pm(X)=\int(\lambda-\tfrac12)_\pm\,d\omega_X(\lambda),
              \qquad x_-=\max(0,-x),\quad x_+=\max(0,x).
 \end{gathered}
$$
则有共同 $c>0$，
$$
 \boxed{\begin{aligned}
      \int\!\!\int\frac{(\lambda-1/2)^2}{\lambda+1}\,
                                 d\omega_X(\lambda)dm(X)
                     &\asymp\int b\,dm,\\
       \infty>\int n_+\,dm&=\int n_-\,dm\ \ge c\int b\,dm .
 \end{aligned}}                                                     \tag{1}
$$
第一行只用伸缩不变性与 $0<\int b<\infty$。因此在一族正 $m$ 测度的实际切线上，各有
$$
       0<\lambda_X<\tfrac12,\qquad T_X v_X=\lambda_X v_X,\qquad
       \langle v_X,e^{-Q/2}\zeta_X\rangle\ne0 .                     \tag{2}
$$
$v_X$ 可在横反射偶部选取，波和本征值都允许因切线而异。再有
$$
        \int (\tfrac12-\inf\operatorname{spec}T_X)_+\,dm(X)
                          \ \ge c'\int b\,dm .                     \tag{3}
$$
(2) 是条件性的**真实本征波**障碍，与逃离强副本的弱零谱严格下盖并不冲突。本页不保证 $1/2-\lambda_X$ 在全部切线间有共同正下盖，也不要求 $V_X$ 是本征波。

## 非负谱的双侧量级

记 $d_X(s), V_s, \mathfrak h_s$ 如高斯余项稿，特别 $d_X(1)$ 是 (1) 首行的内部积分。$M\mapsto M/s,\ \Lambda\mapsto s\Lambda$ 换单位时，归一化的 $V_s=\sqrt s\,e^{-s^2Q/2}\zeta_X$ 正好对应新中心的 $V_1$，见 02 回归二择稿 (3) 后。所以不变性给 $\int d_X(s)dm=\int d_X(1)dm$。可测性可用同稿的 $\zeta$ 强近似与振子预解。也可先将 $(\lambda-1/2)^2/(\lambda+1)$ 截成有界连续函数再单调增加。由高斯余项稿 (1) 及加权 Cauchy，
$$
      \int d_X(1)dm
          \ \lesssim\ \int\Delta_X^+(1)dm
          \ \lesssim\ \|k\|_1\int k(s)\int d_X(s)dm\,ds
          \ =\|k\|_1^2\int d_X(1)dm .
$$
t16w 单余弦下盖与上盖给 (1) 首行。这里也可只用其逐条 (1)，按本端[相对比较 (2)](relative.md)取 $P(X)\le K\sqrt b$ 的一族，再在全空间用 t16w [图传递 (2)][transfer] 的 $C P^2$ 上盖。

## 一阶有号平衡

在每条切线上有
$$
      n_+(X)-n_-(X)=
           -\left.\tfrac12\partial_{\log s}\|V_s\|^2\right|_{s=1}.  \tag{4}
$$
由余弦稿 (4)，$\|M e^{-Q/2}\zeta\|^2=\|\Lambda e^{-Q/2}\zeta\|^2$，直接微分即可，也正是 02 [两槽 (3)][dual] 的第二对角元。由 Cauchy，
$$
       n_+(X)+n_-(X)\le
          \sqrt{d_X(1)}\| (T_X+1)^{1/2} V_X\|
                         \le C P(X).
$$
末步用高斯余项稿首式及图传递的逐条 $O(P^2)$。故两项分别绝对可积。$X\mapsto\|V_X\|^2$ 有界且在固定点集的每点连续，证明同 02 回归二择稿 (3) 后，先把 $\zeta$ 换成 $C_p/a_c(p)$，在有界长度段由 03 余弦稿 (3) 一致收敛，长端由高斯控制。因而 (4) 可用回归平衡 (7) 的轨道导数版本，或把两侧沿单位时间段积分后用换单位与 (6)–(7)。得两项积分相同。最后
$$
          0\le\frac{(\lambda-1/2)^2}{\lambda+1}
                       \le |\lambda-1/2|\qquad(\lambda\ge0)
$$
给 (1) 末项。回归平衡确有用处，仅用不变性不能对一般游走轨道积分 (4) 得零。

## 低端是离散的

由弱零严格余量，存在 $\epsilon>0$ 使 $E_{T_X}([0,1/2+\epsilon])$ 有跨切线一致的有限秩，正紧尺度间的变动单元球强预紧。这里用 02 低谱秩稿的首段，门槛取 $1/2+\epsilon<1/2+\kappa$。$M>0$ 无零本征值，故振子也无零本征值。由 $n_->0$ 必有 (2)，横反射限制由 $\zeta$ 和 $T_X$ 的对称性。又 $n_-\le\|V_X\|^2(\tfrac12-\inf\operatorname{spec}T_X)_+$ 及 $\|V_X\|\le C$ 给 (3)。

**回到 C。** 若能排除所有实际切线上的 (2)，甚至只要在反设产生的回归测度上令 $n_-=0$ 几乎处处，即可排非固定集，再调用 07 选择。没有把弱零下盖用于 (2) 里的实际向量。全实格距及非零弱子列量词仍见[范围](../scope.md)。

[single]: ../../20261211-conformal-locality/ray/single.md
[rank]: ../../20261211-ising-c4-02-entropy/track/volume.md
[alternative]: ../../20261211-ising-c4-02-entropy/beam/alternative.md
[return]: ../../20261211-ising-c4-02-entropy/balance/return.md
[transfer]: ../../20261211-conformal-locality/ray/transfer.md
[dual]: ../../20261211-ising-c4-02-entropy/beam/dual.md
