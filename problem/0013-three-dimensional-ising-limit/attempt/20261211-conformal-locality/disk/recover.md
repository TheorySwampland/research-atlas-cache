# 只有根本身滞留时的无损指数

Lacia。改进 12 [恢复 (1)–(5)][recovery]、[有限测量 (3)–(7)][probe]和[缓冲 (1)–(3)][collar]。复用这三稿的模条带，根的几何只在时刻零相对**大代数的交换子**使用。既不要求缓冲盘一同滞留，也不要求在时刻零相对小代数的交换子有正几何间隙。两个改动分别用[内条带核 (1)–(3)](nuclear.md)和上边的态序。保留这些候选前提。

## 定量结论

设 $F\subset M$ 在同一 $\mathcal H$ 上对真空 $\Omega$ 标准，$\sigma_M^t=\operatorname{Ad}\Delta_M^{it}$，$A\subset F$。假设
$$
     \sigma_M^t(A)\subset F\quad(|t|<\tau),\qquad \tau\ge3,             \tag{1}
$$
且 $A:M'$ 满足核稿 (1)、(3)，成本为 $H\ge1$。例如取 $A\subset\mathcal M(D_R),\ \mathcal M(D_{(1+g)R})\subset M$，则 $H=1/g,\ 0<g\le1$。下文先取 $A$ 为任一有限矩阵因子，用于完整胞解除矩阵时取 07 [单侧差 (3)][intrinsic]的逼近条件。使用相对熵链式时按 12 取另一侧可由有限维内逼近。

取真空保持的嵌入 $E(y)=J_M J_F y J_F J_M\in M'$，$y\in F'$。在 $A\bar\otimes F'$ 上，记
$$
         \rho(a\otimes y)=\omega(ay),\qquad
         \sigma(a\otimes y)=\omega(a E(y)).
$$
则
$$
 \boxed{\begin{aligned}
       &|\sqrt{\rho(P)}-\sqrt{\sigma(P)}|
                   \le C H e^{-2\pi\tau}\qquad (0\le P\le1),\\
       &0\le I(A:F')-I(A:M')
                  \le C H^2 e^{-2\pi\tau}.
 \end{aligned}}                                                        \tag{2}
$$
对所有有限矩阵根常数相同。$M=B',F=(B\vee Y)'$ 时第二行直接给 $d(A:Y\mid B)$ 的上盖。对完整胞在根上取矩阵上确界即可，无需先假设 $A:F'$ 分裂。若有分裂和内部逼近，第一行也传到联合态。结果没有保证实际相切网格具备 (1)。

## 边值和核估计

对自伴 $P=\sum_i a_i\otimes y_i$，有限矩阵根下可写成有限和。设 $\|P\|\le1$。沿用 12 的函数
$$
        f(z)=\sum_i\langle\Delta_M^{i\bar z} a_i^*\Omega,
                                      \Delta_F^{iz}y_i\Omega\rangle ,
                          \qquad 0\le\Im z\le1/2 .
$$
下边在 $|t|<\tau$ 是 $\sum_i\omega(\sigma_M^t(a_i)\sigma_F^t(y_i))$，上边在**全轴**是
$$
               \sum_i\omega(\sigma_M^t(a_i)E(\sigma_F^t(y_i))).
$$
这里 $\sigma_F^t$ 也按同一酉作用于 $F'$。下边在所示段内、上边在全轴都为态的读数，根为矩阵已足够。$f(0)=\rho(P)$，$f(i/2)=\sigma(P)$。若 $P$ 是正收缩，两条边的读数都在 $[0,1]$ 内。

在开条带内用 $v=\Im z,\ d=\min(v,1/2-v)$，由核稿 (2) 得
$$
                          \log^+ |f(z)|\le C H d^{-2}.                \tag{3}
$$
事实上第一槽在实时间酉后核范数不变。第二槽的 $y\mapsto\Delta_F^{-v} y\Omega$ 为收缩，因为 $y\in F'$。每个秩一配对在空间张量积上范数至多两份系数范数之积。不需要实时间下 $A$ 及任何缓冲一起变换后的秩分解。

先说明实边附近的统一估计。在 $|\Re z|<\tau$ 内反射两边，得周期 $i$ 的全纯函数。设 $u=\log^+|f|$，在半径 $1/4$ 的圆内 (3) 给 $\int u^{1/4}\le C H^{1/4}$，即使圆穿过某条实边。故 $|\Re z|\le\tau-1$ 时 $u\le C H$。细节是对半径 $r<R\le1/4$ 的同心圆上确界 $U(r)$ 用次调和平均，得
$$
         U(r)\le C(R-r)^{-2} H^{1/4} U(R)^{3/4}.
$$
从 $1/8$ 到 $1/4$ 按二幂间隔迭代，$\sum_{j\ge0}(j+1)(3/4)^j<\infty$，外圆有限上界的幂趋零。未把小于一的幂当成次调和函数。

对宽半径 $\tau-1$ 原条带，两水平边 $u=0$，两竖边上盖 $CH$。12 有限测量稿的矩形调和测度给
$$
        u(z)\le C H e^{-2\pi(\tau-1-|\Re z|)}
                               \qquad(|\Re z|\le\tau-2).            \tag{4}
$$
换成 $w=e^{2\pi z}$ 的 Laurent 变量，在 $L^{-1}\le |w|\le L$ 有绝对常数上盖，$L=e^{2\pi(\tau-2)}/H$。先设 $L\ge8$。对 $F_0(w)=f(z)$，有
$$
     F_0(w)=a_0+a_1 w+a_{-1}/w+\cdots,\qquad
                      |a_k|\le C L^{-|k|}.
$$

## 正效应的平方根

现在 $0\le P\le1$。两个实半轴在环内均有 $F_0\ge0$。在 $w=\pm r$，$1\le r\le L/2$，得
$$
      |a_1 r+a_{-1}/r|\le a_0+C r^2/L^2 .
$$
再用 $w=\pm1/r$。置 $a_*=\max(0,a_0)$。取 $r$ 为 $L\sqrt{a_*+L^{-2}}$ 截到 $[2,L/2]$，可得
$$
       |a_1|+|a_{-1}|\le C L^{-1}\sqrt{a_*+L^{-2}} .
$$
系数均实，$a_0$ 本身不要求非负。再由 $a_*\le(\rho(P)+\sigma(P))/2+CL^{-2}$，得到
$$
      |\rho(P)-\sigma(P)|
        \le C L^{-1}(\sqrt{\rho(P)}+\sqrt{\sigma(P)})+C L^{-2}.
$$
两根之和不超过 $L^{-1}$ 时直接取该上盖，否则相除。若 $L<8$，取平凡界即得 (2) 第一行。

## 只在上边控制尾

核稿 (3) 给一对正规态 $\chi,\psi$，使上边在每个 $t$ 都满足
$$
            f(t+i/2)\le e^{CH}
           \big(\chi\otimes(\psi\circ\sigma_M^{-t}\circ E
                                   \circ\sigma_F^t)\big)(P).
$$
用 $\sigma_M^{-t}$ 搬回后才使用时刻零的态序。关于下边反射，在矩形 $|\Re z|<1,\ |\Im z|<1/2$ 用原点的调和测度。竖边的 $\log^+$ 已由 (3) 的局部结论控制。上、下水平边权重之和是绝对常数 $p>0$，读数互为共轭。对两水平边的对数上盖用 Jensen，取其归一平均作为第二边际的参考，另以一半权重加入 $t=0$ 的参考。于是有同一正规乘积态 $\chi_*$ 使
$$
          \max(\rho(P),\sigma(P))\le e^{CH}\chi_*(P)^p                 \tag{5}
$$
对任意正收缩成立，常数可放大。零值可用 $\log(|f|+\epsilon)$ 后取极限。$\chi_*$ 不依赖 $P$。此步骤无需对 $\rho$ 预设任何 $A:F'$ 上的乘积支配。

## 相对熵

写 $\epsilon=\min(1,C H e^{-2\pi\tau})$ 为 (2) 第一行上盖。按 t16x [相对熵积分 (11)][split]，比较 $\rho,\sigma$ 相对同一 $\chi_*$ 的相对熵。对态 $\eta,\chi$ 用 $E_t(\eta,\chi)=\sup_{0\le P\le1}(\eta(P)-t\chi(P))$。极大值可取到，$t\ge1$。若 $P$ 为第一项的极大测试，$\eta=\rho$ 或 $\sigma$，则 $t\chi_*(P)\le\eta(P)$，由 (5)
$$
             \eta(P)\le \min(1,e^{CH/(1-p)}t^{-p/(1-p)}).
$$
比较时用较大值的极大测试，只需以 $2\epsilon\sqrt{\eta(P)}$ 上盖。故
$$
    \int_1^\infty |E_t(\rho,\chi_*)-E_t(\sigma,\chi_*)|\,\frac{dt}t
                 \le C H\epsilon .
$$
反向使用 $E_t(\chi_*,\eta)$，在极大测试上 $\eta(P)\le1/t$。比较较大值再用平方根差，所需上盖为 $\min(1,2\epsilon\sqrt t+\epsilon^2 t)$，对 $dt/t^2$ 积分为 $O(\epsilon)$。因此没有 $\epsilon\log(1/\epsilon)$ 的损失。两态相对 $\chi_*$ 的相对熵均有限，由同一公式及 (5) 可见。

因两态的两边际完全相同，乘积参考的两份边际相对熵在差中相消。$\sigma$ 的互信息不超过 $I(A:M')$，因为 $E$ 是到 $M'$ 的嵌入。由此得 (2) 第二行。上述链式可先对另一侧作有限维逼近，或直接用 12 恢复稿的版本。

[recovery]: ../../20261212-ising-12-scale-flow/cone/recovery.md
[probe]: ../../20261212-ising-12-scale-flow/cone/probe.md
[collar]: ../../20261212-ising-12-scale-flow/cone/collar.md
[intrinsic]: ../../20261211-ising-c4-07-radial-comparison/cone/intrinsic.md
[split]: ../../20261211-ising-kac-fold/modular/split.md
