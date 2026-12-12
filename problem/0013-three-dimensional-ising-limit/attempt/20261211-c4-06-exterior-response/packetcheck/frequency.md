# 奇剪切压力的高频上盖与短端平方

Lacia，ising-06。采用本端[奇剪切的截锥比较 (3)–(4)](../pencil/comparison.md#逐条位置投影的正平方)、[剪切差核 (2)](hardy.md#结论)、02 [固定切线右逆 (1)–(3)](../../20261211-ising-c4-02-entropy/infinite/ordinary.md)、[可积小幂 (1)–(5)](../../20261211-ising-c4-02-entropy/infinite/weight.md)及上游候选。先在单枚切线上计价，允许回归测度总量无穷。这里只用反射奇的一行 $V_X=J_{w,X}\mathcal S$，其中 $\mathcal S$ 是归一正弦变换。$\sigma=\sqrt{\pi/2}$。

## 结论

沿用截锥比较稿的 $K=P_--P_+$，$K(u)=\int e^{i u\xi}d\tau(\xi)$。令
$$
     f_s(r)=\mathbf1_{r>1}r^{-s},\qquad
     k_X(s)=\|\mathbf1_{\Lambda_X<1} V_X f_s\|_X^2,\qquad
     k(s)=\int k_X(s)dm(X) .
$$
在 $s=3/2+i\xi$ 上有
$$
 \boxed{\qquad
          d\tau(\xi)=4\sigma^2|\Gamma(3/2+i\xi)|^2
                                k(3/2+i\xi)\frac{d\xi}{2\pi}.
         \qquad}                                                    \tag{1}
$$
设 $0<\alpha<1$ 为 02 可积小幂中的指数，即 $\int b^{\alpha/2}dm<\infty$。则
$$
 \boxed{\quad
       \int_\mathbb R (1+|\xi|)^{-3-\alpha}
                       e^{\pi|\xi|}d\tau(\xi)<\infty,\qquad
      \int_{|\xi|\le L}e^{\pi|\xi|}d\tau(\xi)=o(L^{3+\alpha}).
       \quad}                                                       \tag{2}
$$
$m$ 有限时直接有 $O_m(L^3)$。第一式相对于 02 [单零槽的九次上盖](../../20261211-ising-c4-02-entropy/pencil/axis.md#一份正谱)利用了正损失。仅用[边界乘子](boundary.md#结论)也可得带 $-4$ 次权的可积性，见下节。(2) 的加强用到单条尺度上的消去。它尚未达到[整锥比较 (1)](../pencil/comparison.md#结论)的二次门槛。

## 正谱的识别

在截锥比较稿中以 $\mathscr L$ 表对中心积分后的奇正损失。对长度函数 $f$，先把损失中的门槛 $u$ 变到一，得到
$$
          \mathscr L(f)=2\int_0^\infty u^3
            \|\mathbf1_{\Lambda<1} V[\mathbf1_{r>1} f(ur)]\|^2
                                                            \frac{du}u .
$$
在 $\log u$ 上用 Fourier 等距，仍可先在变换后的中心乘[公共窗](center.md#公共的中心窗)的平方根，按[两行比较 (6)](comparison.md#与单枚幂波比较)证明中的有界性去窗。于是
$$
          \mathscr L(f)=2\int |\mathcal M f(3/2+i\xi)|^2
                                       k(3/2+i\xi)\frac{d\xi}{2\pi}.
$$
和[截锥比较 (4)](../pencil/comparison.md#逐条位置投影的正平方)相比即为 (1)。具体只需 $f=e^{-pr},\,e^{-qr}$ 的极化，$p,q>0$ 任意。两份极化都乘 $(pq)^{3/2}$，得到关于 $\log(p/q)$ 的有限测度 Fourier 变换，唯一性给 (1)。

按[边界式 (1)、(3)](boundary.md#结论)，仅用 $H=H_w$ 已有
$$
        k(3/2+i\xi)\le\frac1{2\pi}
             \int\frac{\|H(1/2+i t)\|^2}{1+(\xi-t)^2}dt .
$$
故 $\int k(3/2+i\xi)(1+\xi^2)^{-1}d\xi<\infty$，因为两个 Cauchy 权卷积仍有同阶尾。由 (1) 及 $|\Gamma(3/2+i\xi)|^2=\pi(1/4+\xi^2)/\cosh(\pi\xi)$，对应四次逆权。以下改在逐切线的 $k_X$ 上估计。

## 固定一枚实幂的代价

取 $0<\delta<1/2$，用 02 的包络
$$
     W(X)=\sum_{n\in\mathbb Z} e^{-\delta|n|}
                           \sqrt{b(\sigma_n X)},\qquad
      \langle u\rangle_\delta=\max(u^\delta,u^{-\delta}).
$$
有 $W(\sigma_t X)\le C_\delta e^{\delta|t|}W(X)$、$\int W^\alpha dm<\infty$。写 $\phi(t)=\pi^{-1/2}e^{-t^2}$。本节证明
$$
       \boxed{\qquad
          \int_\mathbb R \phi(t)k_{\sigma_t X}(2)dt
                                      \le C_\delta W(X).
               \qquad}                                              \tag{3}
$$
所用模型条件都逐切线成立。在 $X$ 上写 $V=V_X$，$\Lambda=\Lambda_X$。对 $R=e^t$ 用换单位，
$$
       k_{\sigma_t X}(2)
          =\|\mathbf1_{\Lambda<R}V g_R\|^2,\qquad
          g_R(r)=R^{-1/2} f_2(r/R)=R^{3/2}\mathbf1_{r>R}r^{-2}.
                                                                    \tag{4}
$$
取平均时端点 $\Lambda=R$ 不贡献，故可从完整范数平方减去 $\Lambda>R$ 的部分。

### 长端的指数波

由[逐条右逆 (2)](../../20261211-ising-c4-02-entropy/infinite/ordinary.md#逐条分解)的两符号差，除以 $2\sigma$ 后有
$$
        V e^{-pr}=e^{-p\Lambda}b_*+l_p,\qquad
       \|e^{-p\Lambda} b_*\|\le C p^{-1/2},\qquad
       \|l_p\|\le C p^{-1/2}\langle p\rangle_\delta W(X).
$$
这里 $b_*$ 是单条右逆的局部向量，无需和[全中心指数系数](center.md#两种偏振)一致。关键是
$$
         \|\mathbf1_{\Lambda>R}l_p\|
              \le C p^{-1/2}\langle p\rangle_\delta W(X)(1+pR)^{-2}.
                                                                    \tag{5}
$$
给出两个降幂的核对。按[右逆积分](../../20261211-ising-c4-02-entropy/infinite/ordinary.md#常微分方程)，第一份积分 $G_p$ 在 $\Lambda>R$ 上的上盖至多
$$
     C p^{-1/2}\langle p\rangle_\delta W(X)
             \int_1^\infty a^{-5/2+\delta}e^{-(a-1)pR}da
               \le C p^{-1/2}\langle p\rangle_\delta W(X)/(1+pR).
$$
若 $pR\ge2$，第二份积分只剩 $a<1$ 的部分。在 $a\ge1/2$ 处 $G_{ap}$ 已有一份降幂，$e^{-(1-a)pR}$ 积分再给一份。在 $a<1/2$ 处还有限制 $ap\Lambda\ge1$，用
$$
     e^{-(1-a)p\Lambda}\le e^{-pR/4} e^{-1/(4a)}
$$
即可积去 $a$ 的负幂。$pR<2$ 直接用原上盖。两符号均成立，证 (5)。

在 $\lambda>R$，$V g_R$ 由单向正弦支撑等于 $R^{3/2}\int_0^\infty p V e^{-pr}dp$ 的长端限制。严格地，积分中先取 $\mathbf1_{r>R}e^{-pr}$，质量系数模至多 $C e^{-pR}/\sqrt{p^2+M^2}$，再用支撑换成原波。故
$$
    \|\mathbf1_{\Lambda>R}(Vg_R-R^{3/2}\Lambda^{-2}b_*)\|
                 \le C_\delta\langle R\rangle_\delta W(X).
                                                                    \tag{6}
$$
这是将 (5) 乘 $R^{3/2}p$，以 $u=pR$ 积分，$\int_0^\infty u^{1/2}\langle u\rangle_\delta(1+u)^{-2}du<\infty$。两份长端范数均有绝对上盖。第一份由正弦变换和 $D_X([0,L])\le CL$，第二份由 $\|\mathbf1_{\Lambda\le L} b_*\|\le C\sqrt L$ 按二幂段求和。故 (6) 的右边也控制两平方之差。

### 在一条轨道上消去常项

设 $dD_X(M)$ 是真质量谱，$dB_*(\lambda)=d\|\mathbf1_{0<\Lambda\le\lambda} b_*\|^2$。对任意标量输入函数 $G$，下列两式的误差均至多 $C_\delta W(X)\int |G(u)|\langle u\rangle_\delta du$，
$$
 \begin{aligned}
     \int\phi(t)\,R\!\int G(RM)dD_X(M)\,dt
                  &=\frac{4a(X)}\pi\int G(u)du+\mathrm{err},\\
     \int\phi(t)\,R^{-1}\!\int G(\lambda/R)dB_*(\lambda)\,dt
                  &=\frac{4a(X)}\pi\int G(u)du+\mathrm{err}.
 \end{aligned}                                                       \tag{7}
$$
此处 $R=e^t$。在[两个密度的还原](center.md#对数轴上的还原)中分别用 $M^{-1}dD_X$ 和 $\lambda^{-1}dB_*$ 的对数推前。两份均平移有界。第一份与 $k(x)=1/(\pi\cosh x)$ 在 $t$ 卷积得到 $(4/\pi)a(\sigma_{-t}X)$。第二份与 $k_*(x)=2 e^{-x} e^{-2e^{-x}}$ 在 $t$ 卷积得到 $2p\|e^{-p\Lambda}b_*\|^2$，$p=e^{-t}$。由右逆，
$$
     2p\|e^{-p\Lambda}b_*\|^2
         =2p\|V e^{-pr}\|^2+O(\langle p\rangle_\delta W(X))
         =\frac4\pi(a-\dot a)(\sigma_t X)
                             +O(\langle p\rangle_\delta W(X)).
$$
又 $|\dot a(Y)|\le C W(Y)$，故这两份卷积和 $4a(X)/\pi$ 的差均至多 $C_\delta e^{\delta|t|}W(X)$。还原核 $\widehat\psi=\widehat\phi/\widehat k$ 或 $\widehat\phi/\widehat k_*$ 的逆变换有任意指数衰减。事实上两个比值全纯，在任一固定水平闭带有 Gaussian 衰减乘固定指数与多项式，由余弦双曲函数和 $1/\Gamma(1+i\xi)$ 的竖带估计即可。任意固定移线后 Fourier 反演给断言。因此两个对数推前与 $\phi$ 的卷积仍有同一误差。由 $\phi$ 偶，还原到原变量即为 (7)。

分别在 (7) 取 $G=|\mathcal S f_2|^2$ 和 $G=|f_2|^2$。二者有同一普通积分，均有上述权次的绝对可积性，第一份用变差和一次范数界。于是由 (4)、(6) 作差即得 (3)。

## 变动频率的平方积分

有每条切线一致的
$$
    0\le k_X(3/2+i\xi)\le C .
                                                                    \tag{8}
$$
事实上令 $L=1+|\xi|$。在 $0<M\le2L$，正弦变换的模至多 $C L^{-1/2}$。当 $|\xi|\ge1$，在 $r\asymp A\ge1$ 上相位 $\pm Mr-\xi\log r$ 的二阶导数模至少 $c L/A^2$，由二阶振荡积分上盖，每段至多 $C L^{-1/2} A^{-1/2}$，二幂求和即可。$|\xi|<1$ 直接积分。$M>2L$ 时相位的一阶导数模至少 $M/2$，且单调，分部得 $C/M$。按 $D_X([0,L])\le CL$ 得 (8)。

对 $\rho=1/2$，Poisson 平均有
$$
 \begin{split}
    \int_\mathbb R k_X(3/2+i\xi)
                    \frac{\rho\,d\xi}{\pi(\rho^2+\xi^2)}
       &=2\rho\int_0^\infty u^{2\rho-1}
            \|\mathbf1_{\Lambda<1} V_X[
                     \mathbf1_{r>\max(1,u)} r^{-3/2-\rho}]\|^2du\\
       &\le k_X(2)+\int_1^\infty u^{-3} k_{\sigma_{\log u}X}(2)du .
 \end{split}                                                         \tag{9}
$$
第一行按 $\exp(-\rho|\log r-\log t|)=(rt)^{-\rho}\min(r,t)^{2\rho}$ 分解。可先截质量谱到紧带，在正弦积分中作 Fubini。解除截断时左边用 (8) 中完整质量波的一致界，右边用 $u>1$ 时完整范数平方 $O(u^{-3})$ 的上盖，均给支配收敛。第二行只把长度门槛扩大到 $u$，再用换单位。这里没有要求单枚切线的 $V_X$ 在全 $L^2(dr)$ 上有界。

记 $k_X^*(\xi)=\int\phi(t)k_{\sigma_t X}(3/2+i\xi)dt$。将 (3) 代入 (9)，并用包络换元得
$$
        k_X^*(\xi)\le C,\qquad
              \int\frac{k_X^*(\xi)}{1+\xi^2}d\xi\le C_\delta W(X).
$$
若 $0<W(X)<1$，于 $L=1/W(X)$ 分段。内段以第二式乘 $C L^{1-\alpha}$，外段直接用第一式，故
$$
        \int \frac{k_X^*(\xi)}{(1+|\xi|)^{1+\alpha}}d\xi
                                           \le C_{\alpha,\delta}W(X)^\alpha .
$$
$W(X)=0$ 或 $W(X)\ge1$ 时直接得到。按 $m$ 的不变性，积分 $k_X^*$ 与积分 $k_X$ 一致。由 $\int W^\alpha dm<\infty$ 及 (1) 得 (2)，其中小量结论用带权有限测度的支配收敛。若 $m$ 有限，直接用 (8) 和 (1)。

**范围。** 这是高频代价的上盖。即使 $m$ 有限，它仍允许固定倍率频带上 $\int k(3/2+i\xi)d\xi$ 有正下界，故与[整锥等号排除](../pencil/subnet.md)相容。
