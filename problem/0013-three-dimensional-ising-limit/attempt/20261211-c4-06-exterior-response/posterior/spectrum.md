# 单频逆时间原函数的能量与平面上的对数项

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 沿用[单点能量转移 (1)–(2)](gradient.md)、[动量连续性 (1)](representative.md)、[单频稿 (1)](frequency.md)及其候选输入。后半另用 05 端[非定常不变测度][average]。取实际切线 $X$，$S_a(k)=\sum_j e^{-a\Lambda_k}C_{j,k}$，$p_X(a,k)=a^2\|S_a(k)\|_k^2$。$\Lambda_k$ 是水平动量 $k$ 处的时间生成元，不是内部长度。以 $\min(x,x^{-1})$ 记 $[x]$，写
$$
     B_X(s)=s^6 b_X(s),\qquad
       D_X(s)=\sup_{u>0}[u/s]^\delta\sqrt{B_X(u)}.
$$
下文只用充分小的固定 $\delta>0$。记
$$
      E_X(a,k)=\|\Lambda_k^{-1} S_a(k)\|_k^2,\qquad a>0,\quad k\ne0 .
$$

## 陈述

$E_X(a,k)$ 随 $a\downarrow0$ 单调增加。写 $L=1/|k|$。有
$$
 \boxed{\quad
      E_X(a,k)=\frac\pi3 \int_a^L B_X(s)\,\frac{ds}{s}
                              +O(D_X(a)^2+D_X(L)^2)
                    \qquad(0<a\le L).
 \quad}                                                            \tag{1}
$$
余项可在 $X$ 逼近固定点时同主项一起使用。若 $a\ge L$，有 $E_X(a,k)\le C D_X(a)^2 e^{-a|k|}$。特别地，

* 对任一 $k\ne0$，$E_X(0,k)<\infty$ 当且仅当 $\int_0^1 B_X(s)\,ds/s<\infty$，这里 $a=0$ 表单调极限。
* 若从零到无穷的总积分有限，则 $E_X(0,k)$ 有连续径向版本，在零点及无穷远分别趋于
$$
              \frac\pi3\int_0^\infty B_X(s)\,\frac{ds}{s},\qquad 0 .
$$
    此时 $f\mapsto\sum_j A^{-1} e^{-aA} C_j(f)$ 在 $a\downarrow0$ 时有从 $L^2(d^2x)$ 到 $L^2(\pi_X)$ 的有界强算子极限。和式先在水平谱中用 $\Lambda_k^{-1}S_a(k)$ 定义，$A$ 为真面的时间生成元。对 $X$ 非固定时，该极限映射单射。

最后设 $m$ 是伸缩不变正测度，$\int b_X(1)dm=1$，允许总质量无穷。对实光滑紧支 $f,g$，$fg=0$ 且支撑有正距，令
$$
                    H_{a,X}(f)=A^{-1}\sum_j e^{-aA}C_j(f).
$$
则
$$
 \boxed{\quad
   \int dm(X)\lim_{a\downarrow0}
           \langle H_{a,X}(f),H_{a,X}(g)\rangle
         =\frac16\iint\frac{f(x)g(y)}{|x-y|^2}\,d^2x\,d^2y .
 \quad}                                                            \tag{2}
$$
极限在 $L^1(m)$ 中也成立。这里不要求两份原函数各自在二次空间有极限。(2) 的符号适用于分离非负面窗。与 05 的[二次法向矩][moment]中一份 $C$ 和一份迹的有号配对相比，这里两边都只出现环带的逆时间原函数。

## 零动量密度和小频率检出

[能量转移稿末式](gradient.md)给
$$
 \begin{aligned}
    p_X(a,0)
       &=4a^2\int_{2a}^\infty (u-2a)k_X(u)\,du,\\
    k_X(u)&=2\pi\int_u^\infty v b_X(v)\,dv,\\
    p_X(a,0)
       &=4\pi\int_2^\infty(w-2)^2 w^{-5} B_X(aw)\,dw .
 \end{aligned}                                                      \tag{3}
$$
第一行把 $\Lambda_0^{-2}$ 写成正半群积分即可，最后一行用 Tonelli 和 $v=aw$。核的总质量是 $\pi/12$。由 $b_X$ 非增，限制在 $3\le w\le4$ 还给 $p_X(a,0)\ge c B_X(4a)$。

联合[连续性 (1)](representative.md)及[能量转移 (1)](gradient.md)，得到对所有 $a,k$ 的上盖
$$
 \begin{aligned}
       p_X(a,k)&\le C D_X(a)^2 e^{-a|k|},\\
       |p_X(a,k)-p_X(a,0)|
                 &\le C D_X(a)^2\min(1,a|k|)^\eta .
 \end{aligned}                                                      \tag{4}
$$
取 $2\delta<\eta$。为说明参数选择，能量转移 (2) 的指数可先固定于 $(0,2\alpha-1)$，连续性稿 (10) 的 $\sigma$ 取该指数及 $1/2$ 中较小者的一半。其余局部费用的固定幂也与 $\delta$ 无关。因此可在它们之后选 $\delta$，允许 (4) 的常数依赖最终的 $\delta$。

这里有一份逐轨道的反向估计。对足够小的固定 $\lambda>0$ 及任一单位向量 $e$，
$$
    \boxed{\qquad
       \sup_{v>0}[v/s]^{2\delta}
                   p_X(v,\lambda e/v)\asymp D_X(s)^2 .
    \qquad}                                                        \tag{5}
$$
上盖用 (4) 首行。下盖将 $B_X(4v)$ 按 (3) 和 (4) 次行以上式左边的相应单项及 $C\lambda^\eta D_X(v)^2$ 控制。乘 $[v/s]^{2\delta}$ 取上确界，左侧至少为 $c D_X(s)^2$，而误差至多 $C\lambda^\eta D_X(s)^2$，可吸收。故无需让 $\lambda$ 随切线趋零。

## 逆时间的平方

对 $k\ne0$，生成元有下界 $|k|$，且 $S_{a+h}=e^{-h\Lambda_k}S_a$，故
$$
     E_X(a,k)
          =4\int_a^\infty(1-a/t)p_X(t,k)\,\frac{dt}{t}.            \tag{6}
$$
这来自 $4\int_a^\infty(t-a)e^{-2(t-a)u}dt=u^{-2}$，也给出所说的单调性。$a\ge L$ 的估计由 (4) 即可。若 $a<L$，把右侧改成 $4\int_a^L p_X(t,0)dt/t$。因 $D_X(t)\le [t/u]^{-\delta}D_X(u)$，小端丢掉 $a/t$ 费用至多 $C D_X(a)^2$，大端截断和换动量的费用至多 $C D_X(L)^2$，此处用 $2\delta<\eta$。按 (3) 最后一个积分等于
$$
        16\pi\int_2^\infty (w-2)^2 w^{-5}
                            \int_{aw}^{Lw} B_X(s)\frac{ds}{s}\,dw.
$$
水平内区间的改动只花 $[a,aw]$ 与 $[L,Lw]$ 两端的费用，分别至多 $C_\delta w^{2\delta}D_X(a)^2$ 及 $C_\delta w^{2\delta}D_X(L)^2$。故得到 (1)。

若总积分有限，$D_X^2$ 在 $dt/t$ 下可积，由[鞅差稿 (2) 后的估计](slab.md)即得。于是可在 (6) 先取 $a=0$，再用支配收敛及 (3) 得连续性和两个端点。按[动量稿 (7)](momentum.md)作谱反演，取两个高度之差，在每个 $k\ne0$ 上强收敛由单调性及谱定理保证。二次范数的共同上界使积分也收敛。单射性由[单频稿 (1)](frequency.md)给出。$a>0$ 时若只知 $B_X$ 有界，(1) 的低频增长至多 $C_a(1+|\log|k||)$，在两维水平空间可积，所以 $H_{a,X}(f)$ 仍对紧支光滑窗定义。

## 无穷测度下先相减

固定单位向量 $e$。对每条 $X$，记
$$
  R_X(k)=4\int_0^\infty[p_X(t,k)-p_X(t,e)]\,\frac{dt}{t},
                       \qquad k\ne0 .
$$
积分在零端由 (4) 次行，另一端由首行，逐条绝对收敛。它是 $E_X(a,k)-E_X(a,e)$ 的逐点极限。对任意满足上述条件的 $m$，有
$$
 \boxed{\quad
        \int R_X(k)\,dm(X)=-\frac\pi3\log |k| .
 \quad}                                                            \tag{7}
$$
说明可测性。真实面双位移读数由[磁配对][score]在磁多项式上的全部内积确定，这些内积是可测函数，分离的各阶导数可用差商取得，碰撞集按该稿可删。用一列可数稠密磁多项式依次正交化，零范数项置零，即得到各个有限投影及其配对的可测版本。正高度内积在有限投影上由两张水平面上的磁矩得到。再用[动量稿 (3)](momentum.md)作水平平移积分、正高度环带的绝对收敛及 (6)，即可对上述量积分。

由 $b_X$ 非增的逐点上盖 $B_X(v)\le C\int_{v/e_0}^v B_X(u)du/u$，这里 $e_0=\exp(1)$，及 $\int B_X(v)dm=1$，有
$$
                        \sup_t\int D_X(t)^2dm\le C_\delta .
$$
即使 $m$ 有无穷总质量也成立。把 $t$ 分在 $1,1/|k|$ 的较小者以下、中间、较大者以上，分别用 (4) 的小频差、两项上盖、指数尾，得
$$
   \int dm(X)\int_0^\infty |p_X(t,k)-p_X(t,e)|\,\frac{dt}{t}
                          \le C (1+|\log |k||).                     \tag{8}
$$
同式不取 $m$ 积分而保留任一单条切线也成立。

设 $\Psi(z)=\int p_X(1,z e)dm(X)$，$z\ge0$。它连续、指数衰减、在零点值为 $\pi/12$。按水平转动及[连续性稿末节](representative.md)的尺度换元，$\int p_X(t,k)dm=\Psi(t|k|)$。于是 (7) 左侧为
$$
                 4\int_0^\infty[\Psi(t|k|)-\Psi(t)]\,\frac{dt}{t}.
$$
先保留两个正有限端点，在第一项中换元合并，再去掉端点，结果正是 $-4\Psi(0)\log |k|$。证明中未对 $E_X(0,k)$ 单独积分。

## 分离面窗

由 $\langle f,g\rangle=0$，在 $H_{a,X}$ 的谱内积中可先把 $E_X(a,k)$ 换成 $E_X(a,k)-E_X(a,e)$。由 (8) 可在每条切线和 $L^1(m)$ 中送 $a\downarrow0$，再用 (7) 得
$$
       -\frac\pi3\int \overline{\widehat f(k)}\widehat g(k)
                               \log|k|\,d\bar k .
$$
为核对常数，按
$$
           -\log|k|
              =\frac12\int_0^\infty(e^{-u|k|^2}-e^{-u})\,\frac{du}{u}
$$
计算。此式来自在两个正端点间对指数核的参数积分。两项之差不换号，故对 $k$ 的绝对支配为 $|\log|k||$ 乘窗的 Fourier 乘积。在每个 $u$ 常数项消去，热核在支撑分离时给
$$
          \frac12\int_0^\infty
                   \frac{e^{-|x-y|^2/(4u)}}{4\pi u}\,\frac{du}{u}
                        =\frac1{2\pi|x-y|^2}.
$$
于是有 (2)。若只要求 $\langle f,g\rangle=0$，同一 Fourier 比较仍成立，不能直接把 (2) 右侧当作局部可积核。

**范围**　候选输入的对象为单点能量转移 fd9b5342e7e9、动量连续性 0c42cc6c38bf、单频稿 361d37655cbd。式 (2) 是在假设的非定常测度下逼出的精确值，尚无原格上相反的不等式。特别不能将每条切线上的平方非负性直接用于分离积分的符号。

[average]: ../../20261211-ising-c4-05/average.md
[moment]: ../../20261211-ising-c4-05/energy/sum.md
[score]: ../../20261211-ising-c4-03-even-channel/plane/score.md
