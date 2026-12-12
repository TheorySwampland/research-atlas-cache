# 单磁点波的两份严格余量和回归平均

ising-03，Lacia。版本 1，2026-12-12 UTC。采用本端[外函数](outer.md)、[整锥判据](cone.md)、[单点严格性](axis.md)及其候选输入。平均另取 02 [回归稿 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)。只用磁场网。$G_X(1)=1$，$F_X(x)=\log G_X(e^{-x})$。本页的相对熵在单条切线的能量轴上，07 [迹中心熵](../../20261211-ising-c4-07-radial-comparison/orbit/entropy.md)在另一份中心空间上。

## 单条结论

固定 $r>0$，令 $x=-\log(2r)$。在 $z>0$ 上取概率密度

$$
      w_x(z)=e^{x-z-F_X(x)}S(e^x z),\qquad
      S(E)=2\pi\rho_X([0,E]).
$$

令 $f_\lambda(u)=u/(1+(\lambda-1)u)$，定义

$$
 \begin{aligned}
    E_X(x)&=\int_{\mathbb R}\frac{\cosh t}{\pi\sinh^2 t}
                  \operatorname{Ent}(w_x\mid w_{x+t})\,dt,\\
    B_X(r)&=\frac1{\pi G_X(2r)}
       \int_0^\infty\left\langle\psi_r,
              \big(f_\lambda(R_X)-f_\lambda(R_0)\big)
                              \psi_r\right\rangle d\lambda.
 \end{aligned}
$$

$R_0$ 仍是[外函数稿](outer.md)经外函数校正的时间轴图。相对熵用自然对数。按扩展非负积分，有**等式**

$$
     \boxed{\quad
      \frac{2K_X(r)}{G_X(2r)}
          =(L F_X)(x)+ E_X(x)+B_X(r) .
      \quad}                                                        \tag{1}
$$

$E_X(x)=0$ 蕴含二点纯幂，$B_X(r)=0$ 蕴含整场尺度律。特别任何非固定切线在每个给定 $r$ 都有 (1) 的右端严格大于第一项。若 $K_X(r)$ 在一个 $r$ 有限，则 $\log S(e^y)\in H^{1/2}_{\rm loc}(dy)$，所以磁质量谱不能在任何正质量有原子。

## 几何平均的变分

先计算 $N_X(\theta,r)$ 的一阶差商。令 $y=x-\log\cos\theta$，记 $P=P_\theta$。在 $N_X$ 公式中作变量代换 $z=2rE\cos\theta$，同[整锥二点上盖](cone.md#二点上盖)有

$$
 \begin{aligned}
  \log N_X(\theta,r)
         &=(P*F_X)(y)+\log Z_\theta,\\
  Z_\theta&=\int_0^\infty
         \exp\left(\int_{\mathbb R} P(t)\log w_{y+t}(z)\,dt\right)dz .
 \end{aligned}
$$

用 $q_\theta$ 表第二式被积函数除以 $Z_\theta$。则

$$
         -\log Z_\theta
            =\int P(t)\operatorname{Ent}(q_\theta\mid w_{y+t})\,dt
            \le \int P(t)\operatorname{Ent}(w_y\mid w_{y+t})\,dt .   \tag{2}
$$

第一式直接展开，第二式差恰为 $\operatorname{Ent}(w_y\mid q_\theta)$。所有换序可由[质量累计量 (2)](outer.md#质量累计量)保证，实际有 $|\log(w_{y+t}/w_y)|\le C(1+|t|)$，在该 $r$ 的小 $\theta$ 范围一致。

当 $\theta\downarrow0$，$q_\theta\to w_x$ 于一次范数。事实上 $w_y(z)$ 在几乎每个固定 $z$ 的 $y=x$ 连续，因 $S$ 的不连续点至多可数。$P$ 是近似单位且尾部有统一指数界，上述对数比给被积函数由 $Cw_x$ 支配，故 $Z_\theta\to1$ 并得到该收敛。对固定 $t$ 同样有 $w_{y+t}\to w_{x+t}$。将 (2) 第一式除以 $\theta$，由相对熵的下半连续性及 Fatou，得下极限至少 $E_X(x)$。下半连续性可先取几乎处处收敛子列，用非负被积函数 $u\log(u/v)-u+v$。

若 $E_X(x)=\infty$，此处已得极限。有限时，需避免把移动的 $y$ 在有奇核的积分中直接换成 $x$。设 $h=y-x\ge0$，对两份密度同时作 $z'=e^h z$，则

$$
   e^{-h} w_{y+t}(e^{-h}z')
        = w_{x+t}(z')
           \exp\big((1-e^{-h})z'+F_X(x+t)-F_X(y+t)\big).
$$

因此

$$
 \left|\operatorname{Ent}(w_y\mid w_{y+t})
        -\operatorname{Ent}(w_x\mid w_{x+t})\right|
           \le C h(1+|t|) .
$$

确实对数比中新加的 $z'$ 项抵消，剩余归一常数差至多 $2h\|F_X'\|_\infty$。在 $t=0$ 那份密度的变动按一次范数为 $O(h)$，由指数尾和上式即可。故 (2) 右端除以 $\theta$ 后，替换 $y$ 为 $x$ 的代价为 $O(\theta)$。$P_\theta(t)/\theta\le C\cosh t/\sinh^2 t$，故支配收敛给

$$
          \lim_{\theta\downarrow0}(-\log Z_\theta)/\theta=E_X(x).
$$

同[整锥稿 (3)](cone.md#二点上盖)，遂有 $(G_X(2r)-N_X(\theta,r))/(\theta G_X(2r))\to (L F_X)(x)+E_X(x)$。

## 实图差与严格性

对 $R_X,R_0$ 在 $\psi_r$ 上的谱测度，两份对数负部均由一个固定的分数矩控制。由 (1) 所用的预解表示，在 $\lambda\ge1$ 时

$$
  \int_1^\infty
     \left(\frac1\lambda-f_\lambda(u)\right)d\lambda=-\log u .
$$

故差的尾部可积。$\lambda\le1$ 时 $f_\lambda(u)\ge0$，积分给 $-\log(1-u)$。因此两份对数模期望满足扩展值的加法恒等式，全图期望等于时间轴图期望加上非负差的预解积分除以 $2\pi$，无需相减两个无穷数。时间轴图期望由上一节的 $N_X$ 差商得到，全图期望按定义为 $K_X$，即得 (1)。若 $B_X(r)=0$，按[单点严格性](axis.md#结论)得整场尺度律。

若 $E_X(x)=0$，几乎每个 $t$ 的两份概率密度相同，故 $\log S(e^{u+t})-\log S(e^u)$ 与 $u$ 无关，按分布微分即得纯幂。若仅有 $E_X(x)<\infty$，$|t|<1$ 时两份密度的比有双侧统一上盖，故

$$
   \operatorname{Ent}(w_x\mid w_{x+t})\ge
           c\int_0^\infty w_x(z)
                     |\log w_x(z)-\log w_{x+t}(z)|^2\,dz .
$$

这是 $-\log b+b-1\ge c|\log b|^2$ 在正紧区间上的应用。取任意紧对数能量区间，令 $u=x+\log z$，$w_x(z)dz/du$ 在其上有正下盖。对数比中除 $\log S(e^u)-\log S(e^{u+t})$ 外的常数为 $O(|t|)$。乘 $1/t^2$ 后积分给局部 $H^{1/2}$ 半范数有限。任一正质量跳跃都会使跨该点的双积分发散，因此不可能有原子。

## 回归平均的版本

若 C 失败，则在[整锥判据](cone.md)的上游下存在非固定切线。取 02 [端点平衡 (1)、(6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)的任一非零回归测度 $m$，它只在非固定集上取，允许总量无穷。对于

$$
     Y(X)=2K_X(1/2)
             \quad\text{或}\quad
     Y(X)=-\log M_X\left(\theta,\frac1{2\cos\theta}\right)
                    \quad(0<\theta<\pi/2\text{ 固定})
$$

总有以下二择，

$$
 \boxed{\qquad
           \int Y_+\,dm=\infty
       \quad\text{或}\quad
           Y\in L^1(m),\quad \int Y\,dm>0 .
       \qquad}                                                      \tag{3}
$$

可测性由 02 [轴稿](../../20261211-ising-c4-02-entropy/axis.md#图投影)的可数图投影约化，以及扩展值谱函数截断给出。证明如下。两种情形分别取 $B=L$、$B=I-P_\theta*$，由 (1) 或[整锥上盖](cone.md#二点上盖)及[单点严格性](axis.md)有 $Y(X)>G(X):=(BF_X)(0)$。按[整锥稿的原函数](cone.md#两端聚点)，$G$ 是紧切线集上连续函数 $(J_B*F_X')(0)$ 的轨道导数。若 $Y_+$ 可积，则 $G_+$ 可积。将端点平衡稿 (6) 后的推广用于 $-G$，得 $G$ 可积且积分为零。因此 $Y_-\le G_-$ 也可积，严格性给 (3)。此处没有声称任一无穷不变测度都具有原格端点平衡。
