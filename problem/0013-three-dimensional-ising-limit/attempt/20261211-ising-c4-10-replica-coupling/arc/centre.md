# 两次位置采样在质心附近的集中

ising-max-10，Lacia。采用[转动图 (1)](graph.md)（d2a6f04c）、02 [半阶以下 (1)](../../20261211-ising-c4-02-entropy/pencil/feedback.md)（1f6ff1fadf9b）、[角通量稿中一次长度权 (4) 后](../../20261211-ising-c4-02-entropy/pencil/boundary.md)（eae437fe271b）、07 [内部标量 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md)（c359c2bde416）和同一奇扇区推广的候选前提。这里只用一次权的双交换恒等式，不假定 $MS\,\Lambda^2 V=0$，也不对三阶远端直接换极限。另用 t16v [短真长度 (1)](../../20261211-tangent-uniqueness/harnack/rotation/length.md)（8f6e0e418047）。

## 结论

任一实际切线，取 $V=I[(1+m^2)^{-1}]$，$I$ 为单磁嵌入。关于单位波 $V/\|V\|$ 的位置谱概率记为 $\mathbb P$，谱点上的真实横向位置概率记为 $p$，$p(x)=0$，$\kappa=p(x^2)=\Lambda^2$。写
$$
        p_r=p([-r,r]),\qquad P(r)=\mathbb E p_r,\qquad
        H(r)=\sup_{r\le t\le1}(r/t)^\theta (P(t)+t^\theta)
$$
其中 $0<\theta<1$ 任取。$H(r)\ge r^\theta$，且 $H(r)\le H(t)\le(t/r)^\theta H(r)$ 对 $r\le t\le1$ 成立。第一项单调性由 $P(t)+t^\theta$ 单调直接验证。

对任意 $\epsilon>0$，有
$$
 \boxed{\begin{aligned}
       \mathbb E[p_r(1-p_R)]
         &\le C_\epsilon r^{-\epsilon}
                  \sqrt{(r/R)\,H(r)H(R)} &&(0<r\le R\le1),\\
       \mathbb E[\kappa\, p_r]
         &\le C_\epsilon r^{1/2-\epsilon}\sqrt{H(r)}
                                                   &&(0<r\le1).
       \end{aligned}}                                               \tag{1}
$$
第一行是在**同一份**位置概率中独立采样两次，再对谱取平均。若沿某列 $P(r)\ge c H(r)$，则按 $p_r$ 加权之后，在任意固定 $0<\sigma<1$ 下，$1-p_{r^{1-\sigma}}$ 的期望有正幂衰减。按同一权，$\Lambda>r^\gamma$ 的概率也有正幂衰减，只要 $0<\gamma<(1-\theta)/4$。两者的长度尺度不同。

如 t16v 的近集中谱上盖使用幂 $\beta>0$，则
$$
             \boxed{\qquad
           P(r)\le C_b r^b\qquad
                       (0<b<\min(1,2\beta)).
                      \qquad}                                     \tag{2}
$$
这一条把大部分质量集中升级到一次采样，并未证明 $\beta$ 可达磁指数。

## 光滑位置窗的模长

令 $\mathcal J=MS$。对 $0<r\le1$，$g$ 固定 Schwartz，$G_r=\mu(g(x/r))$。有某个 $\eta>0$ 可依赖 $\epsilon$，使
$$
       \|(1+|\mathcal J|)^{1/2+\eta}G_r V\|
                  \le C_{\epsilon,g} r^{-1/2-\epsilon}\sqrt{H(r)}.
                                                                    \tag{3}
$$
先取固定 Fourier 环支撑的 $g$。置 $q=1/r$。由磁源消去和质量型，常数剖面以外直接保留源项，
$$
 \begin{aligned}
      \|G_r V\| &\le C\sqrt{H(r)},\\
      \|D_q G_r V\| &\le C q\sqrt{H(r)},\qquad D_q=\sqrt{q^2+M^2}.
 \end{aligned}                                                       \tag{4}
$$
第一行用 $|p(g)|^2\le p(|g|^2)$ 分环。第二行对实窗用
$\|(1+M^2)^{1/2}G_rV\|^2
  =g(0)^2\langle\Phi,V\rangle+\|V\|^2 q^2
                 \mathbb E[p(g'(x/r)^2)-p(g'(x/r))^2]$，
$\Phi=I1$，再加上 $(q^2-1)\|G_rV\|^2$。常数项由 $q^2 H(r)\ge1$ 支付，复窗分实虚。

由[环带图 (1)](graph.md)和该稿 (2) 所用的 02 固定输入图，任取足够大的固定 $l$，有固定 $a>0,c>0$ 使
$$
      \|D_q(1+q|\mathcal J|/D_q^2)^l G_r V\|\le C_l q^2,
                 \qquad \|D_q^{1+a}G_rV\|\le C q^c .
$$
在联合谱上以指数 $t=(1/2+\eta)/l$ 和 $u=2\eta/a$ 分别使用这两项，其余 $1-t-u$ 用 (4)。得到
$$
    \||\mathcal J|^{1/2+\eta} G_r V\|
       \le C q^{-1/2-\eta}
        (q\sqrt{H(r)})^{1-t-u}q^{2t+cu}.
$$
用 $H(r)\ge q^{-\theta}$，先取 $l$ 大，再取 $\eta$ 小即得 (3)。

一般 Schwartz 窗按物理横频 $Q$ 的二幂带分割，$Q\ge1$。在单位频带坐标中各固定半范数为 $O_N(Qr(1+Qr)^{-N})$，故按 $H(1/Q)$ 的比较可绝对求和。单位以下取一份低频窗，半范数 $O(r)$。此处需对固定 Schwartz 有界族有一个超过半阶的图，用 02 [任意横窗 (1)](../../20261211-ising-c4-02-entropy/pencil/profile.md)取 $1/3<b<1$，由 $D_1^{-b}\mathcal J,D_1^{2-b}$ 插值有 $|\mathcal J|^{1-b/2}$ 图。必要时减小 $\eta$。

还需要一枚原函数。取 $0\le h\le1$ 光滑偶窗，在 $[-1,1]$ 取一，支在 $[-2,2]$。令
$$
   f_r(x)=\chi(x)\int_0^x h(y/r)\,dy,
$$
$\chi$ 在 $[-3,3]$ 恒一，光滑紧支。则
$$
       \boxed{\qquad
        \|(1+|\mathcal J|)^{1/2+\eta}\mu(f_r)V\|
               \le C_\epsilon r^{1/2-\epsilon}\sqrt{H(r)} .
                       \qquad}                                     \tag{5}
$$
其单位低频片仍为 $O(r)$。其余片由 $f_r'$ 的 Fourier 变换除以 $i$ 乘频率得到，各阶归一半范数是 $O_N(r(1+Qr)^{-N})$。因此在 $1\le Q\le1/r$ 处按 (3) 的和中只需 $\theta<1$，上端以外用迅降。这是原函数取平台直到固定半径的原因。

## 交换子

任意实光滑紧窗 $f,g$，在 $V$ 上用 $\mathcal J V=0$ 及 07 内部标量的链式得
$$
 \begin{aligned}
  2\Re\langle \mathcal J \mu(f)V,\mu(g)V\rangle/\|V\|^2
        =\mathbb E\{p(x f'g')-p(f'g)-p(g'f)
                            +p(f')p(g)+p(g')p(f)\}.
 \end{aligned}                                                       \tag{6}
$$
右端 $p$ 内是函数相乘。取 $r<R/8$，$g=h(2x/R)$，$f=f_r$。此时 $f'g'=0$，$f'g=h(x/r)$，$|f|\le C r$，且 $f'-h(x/r)$ 一致为 $O(r)$。故
$$
      \mathbb E[p_r(1-p_R)]
         \le 2|\langle\mathcal J\mu(f_r)V,\mu(g)V\rangle|/\|V\|^2
                 +C(r/R) H(R)+C r.
$$
配对用 (3)、(5) 各取半阶，误差按 $H(R)\le (R/r)^\theta H(r)$ 吸收，得 (1) 第一行。$r\ge R/8$ 时用普通概率上盖即可。

在 (6) 取 $g$ 为 $x^2$ 的紧截断，按 02 一次长度权稿的图收敛，达
$$
       2\Re\langle\mathcal J\mu(f_r)V,\kappa V\rangle/\|V\|^2
              =\mathbb E p((x^2+\kappa) f_r'-2x f_r).
$$
用 02 [半阶以下 (1)](../../20261211-ising-c4-02-entropy/pencil/feedback.md) 的 $|\mathcal J|^{1/2-\eta}$ 与 (5)，以及 $\mathbb E\kappa<\infty$ 和 $\|f_r\|_\infty\lesssim r$，得到 (1) 次行。这里只在固定 $r$ 先取图极限，再用分数阶 Cauchy 估计。$x^2$ 项在中心区非负，远端截断误差为 $O(r)$。

## 从大部分质量到一次采样

若 $d_0>0$ 是 t16v 短长度稿 (1) 的允许亏损，则
$$
                  \mathbb P(p_R\ge1-d_0)\lesssim R^{2\beta}
$$
可先减小 $\beta$ 到小于一。确实 $V$ 零自旋且有一阶质量图，按 $M$ 二幂带求和，最后平方。对给定 $b$ 取 $b<\theta<1$，再取足够小的 $\sigma>0$ 使 $2\beta(1-\sigma)>b$。在 (1) 首行取 $R=r^{1-\sigma}$，得
$$
   P(r)\le C r^{2\beta(1-\sigma)}
         + C_\epsilon r^{\sigma(1-\theta)/2-\epsilon}H(r).
$$
取末幂严格正。在任意 $t\ge r$ 上用同式，乘 $(r/t)^\theta$，利用 $H(t)\le(t/r)^\theta H(r)$。先在充分小的 $t$ 区间使末项上盖为 $H(r)/2$，其余区间以 $C r^\theta$ 计。取上确界并吸收即可得 (2)。
