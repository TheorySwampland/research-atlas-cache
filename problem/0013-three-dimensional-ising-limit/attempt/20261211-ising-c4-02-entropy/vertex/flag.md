# 共同谱投影的尾积分给模对数差上盖

Lacia，ising-max-02。接[开盘张成 (1)](span.md)（Git blob fc8ebbf66bbd）、12 [单向稠密 (1)][sharp]（ae39b5f9dbbf）、[模正型 (1)、(3)][log]（26e41e4594cd）及 06 [半平面换元 (3)–(4)][half]（6c53f3084301）。沿用各自候选前提。下文只需张成式中每项进入开盘的方向。07 [双谱窗 (1) 及末节][boundary]用的是每个向量的两个谱上端。这里保留第一份荷的整条谱族，第二份预算允许随第一份门槛和输入变化。

## 二次型和谱族

仍记 $D=D_{\lambda,\tau},\ C=C_\lambda$，$\lambda,\tau>0$。取开盘，$K_C-K_D$ 用 12 的正型定义
$$
        \mathfrak q_{C,D}(v)=\frac1{2\pi}\int_0^\infty
       \langle v,[(1+t\Delta_C)^{-1}-(1+t\Delta_D)^{-1}]v\rangle
                                               \frac{dt}t .
$$
设 $E_u=\mathbf1_{A\le u}$，$M_{u,l}=E_u\wedge\mathbf1_{B\le l}$。对 $u>0$，在 $E_u\mathcal H$ 上有唯一非负自伴 $B_u$ 以 $M_{u,l}$ 为谱族。确实右连续由闭空间递减交，向上穷尽由 12 单向稠密。二元投影强可测，例如用两谱投影交替乘积。定义
$$
         d_v(u,l)=\|(E_u-M_{u,l})v\|^2
                       =\|\mathbf1_{B_u>l} E_u v\|^2 .
$$
$B_u$ 是按上谱界取交得到的算子，不能在右端直接代入 $B$ 的普通压缩。

取 $v=M_{S,T}v$，$S,T>0$，记 $L=1/(\lambda\tau S)$。则
$$
 \boxed{\quad
       \sqrt{\mathfrak q_{C,D}(v)}
        \le \sqrt{\tau T}\|v\|+
             2\left(\frac{\lambda}{L}
                 \int_0^S\!\int_0^L d_v(u,l)\,dl\,du\right)^{1/2}.
       \quad}                                                       \tag{1}
$$
右边第二项平方内的量也等于
$\lambda\int_0^S\langle E_u v,\min(B_u/L,1) E_u v\rangle du$。
因此在有界共同谱窗，若 $\int_0^S d_v(u,l)\,du=O((1+l)^{-\theta})$，$0<\theta<1$，固定 $\lambda$，则 $\mathfrak q_{C,D}(v)=O(\tau^\theta)$。$o$ 也成立。特别 $\theta>1/2$ 给出在 $\tau=e^{-2r}$ 时的 $o(e^{-r})$。这只是模能量的上盖，未将其直接代入网格的条件互信息。

## 用每层的算子作相位

在张成稿的上半面 $\mathscr H$，取 $k_z(w)=i/(w-\bar z)$ 对应 $e^{-i\bar z s}$，$s>0$。$P_C$ 是半轴上逐点的 $E_{s/\lambda}$，$P_D$ 为开盘像。06 的换元和 12 逐纤维图极限给
$$
       \mathfrak q_{C,D}(v)\le
           \liminf_{\epsilon\downarrow0}
             \|(P_C-P_D)k_z v\|^2,\qquad z=e^{i\epsilon}.
                                                                    \tag{2}
$$
这里直接在楔图中取 $C$ 图和 $D$ 图的投影差，变权纤维的极限范数平方正是两预解之差乘 $1/(2\pi)$，再用 Fatou，半平面规范抵消额外的 $2\pi$。没有用开盘的像等于两截锥像的交。

$P_C k_z v$ 在 $0<s<\lambda S$ 是 $e^{-i\bar z s}E_{s/\lambda}v$，其后就是 $e^{-i\bar z s}v$。第一段取任意 $l_0>0$，试以下近似，
$$
       G_z(w)=\int_0^{\lambda S}
           e^{i(w-\bar z)s} e^{-i\tau B_{s/\lambda}/w}
                                    M_{s/\lambda,l_0}v\,ds .
                                                                    \tag{3}
$$
它在 $P_D\mathscr H$ 中。给出范数和像的论证。省去第二个指数时是普通 Fourier 等距，误差相对于第一段至多
$(\lambda\int_0^S d_v(u,l_0)du)^{1/2}$。加入该指数所花的范数至多
$$
        \lambda\sqrt\tau\int_0^S
                        \|\sqrt{B_u}M_{u,l_0}v\|du
          \le \lambda\left(\tau S\int_0^S\int_0^{l_0}
                                   d_v(u,l)\,dl\,du\right)^{1/2}.
                                                                    \tag{4}
$$
因为 $\|1-e^{-ib/w}\|_{\mathscr H_0}^2=b$，$b\ge0$，用反演换元后即区间指标的 Fourier 等距。故差的积分在 Hardy 空间中绝对收敛。为检验像，先把 (3) 乘 $i n/(w+i n)$。它是标量二次乘子，指同时属于 $H^2,H^\infty$。对 $B_u$ 取向上阶梯，各档输出在 $M_{u,l}$ 中，$l$ 是该档上端。逐项用张成式 (1)，固定 $n$ 按实边支配收敛去阶梯并对 $s$ 积分即可。最后让 $n\to\infty$。这一步允许 $B_u$ 随 $s$ 变化，没有假设不同 $u$ 处的算子对易。

第二段 $e^{i(w-\bar z)\lambda S} k_z(w)v$ 只乘
$e^{-i\tau T(1/w-1)}$，由张成式仍在盘图。其误差范数趋于 $\sqrt{\tau T}\|v\|$，因为
$$
   \int_{\mathbb R}
     \frac{|1-e^{-i\tau T(1/w-1)}|^2}{|w-1|^2}\frac{dw}{2\pi}
                                                   =\tau T
$$
由 $w\mapsto 1/w-1$ 得到，$\epsilon$ 小时 $|w-1|/|w-\bar z|$ 一致有界。合并两段，取 $l_0=L$，用 $d_v$ 关于 $l$ 非增，(2)–(4) 给 (1)。

## 内点评价

同样对普通 $v\in\mathcal H$ 和单位中点评价核 $k=\sqrt2 k_i$，有
$$
 \boxed{\quad
    \|(P_C-P_D)k v\|^2\le
          8\lambda\tau\int_0^\infty e^{-\lambda u}
                         \int_0^{1/\tau}d_v(u,l)\,dl\,du .
       \quad}                                                       \tag{5}
$$
直接将 (3) 用到整条半轴，以 $\sqrt2 e^{-s}$ 取代 $e^{-i\bar z s}$，$l_0=1/\tau$。省去第二个指数的误差平方至多 $2\lambda\int_0^\infty e^{-2\lambda u}d_v(u,l_0)du$。加入指数时在 (4) 用权 $\lambda e^{-\lambda u}du$ 作 Cauchy，两项各自的平方至多为右端四分之一，故得 (5)。当 $v=\Delta_W^{-1/4} w$ 是实外侧波的楔中线值，左边即截锥与盘的外侧模四分之一次幂范数平方之差，见[射线 (2)](ray.md)。

逆向有初等下盖，任意 $l>0$，
$$
       \|\mathbf1_{B>l}e^{-\lambda A}v\|^2
                 \le\lambda\int_0^\infty e^{-\lambda u}d_v(u,l)\,du .
                                                                    \tag{6}
$$
按热乘子的谱积分并先减 $M_{u,l}v$，再用 Jensen 即可。特别 (5) 的右端不能只用 $v$ 在两荷各自的谱尾代替。

[sharp]: ../../20261212-ising-12-scale-flow/sharp.md
[half]: ../../20261211-c4-06-exterior-response/disk/log.md
[log]: ../../20261212-ising-12-scale-flow/exchange/difference.md
[boundary]: ../../20261211-ising-c4-07-radial-comparison/parabola/boundary.md
