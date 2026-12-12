# 径向主项为门槛原子时的两岸上盖

Lacia，ising-max-02。题定实际切线的同一正质量表示。用[高能矩阵 (1)–(2)](../critical/matrix.md)（8a8892d3）、t16v [有号 Hankel 支撑 (4)][packet]（Git blob 720f29867cac）、[两岸 (2)][inner]、本端[全角 (3)](../front/hankel.md)及各自候选前提。只有涉及零质量系数时再取同一翻号奇逆权。这里在 $P/R$ 的主项为一时取 $P-R$ 的有限偏移。此前[普通四支 (2)](../outgoing/common.md)固定物理能量波包，不能直接用于这里的变动输入。

## 有号包络

沿用[高能角行](../critical/shell.md)的酉 $\mathcal R_R$、$j_m$、角号与静止标架。$R\to\infty$，整数普通角 $m=m_R$ 满足 $m_R/\sqrt R\to\gamma$。令 $\mathscr V=L^2(\mathbb R,dr;\mathcal K)$，$\mathcal K$ 表全部内部重数。定义 $\mathcal G_R:\mathscr V\to\mathcal L$，像在 $\Pi_m$ 内，规定 $e>0$ 上
$$
 j_m^*\mathcal R_R\mathcal G_R f(e)
    =\frac{\mathbf1_{M\le Re}}{\sqrt{2\sqrt e}}\left(
             e^{2iR\sqrt e}f(\sqrt e)+i e^{-2iR\sqrt e}f(-\sqrt e)
                                                      \right).
                                                                    \tag{1}
$$
$\mathcal G_R$ 在各固定输入上渐近等距，算子范数至多 $\sqrt2$。确实平方范数的两项按 $r=\pm\sqrt e$ 换元，交叉项先撤质量截断再用 Riemann–Lebesgue。取 $l_R\to l$ 实，令
$$
  d_\gamma(M)=M-|\gamma|\sqrt{2M},\qquad
  \mathcal B_{l,\gamma}=
    \{f:\ f(r)\in L_{1/|r|}\ \text{几乎处处},\
                 e^{-ilr+i d_\gamma(M)/r} f(r)\in H_-\}.
$$
$L_s=\mathbf1_{\Lambda\le s}\mathcal K$，$H_-$ 用 $e^{-iur}$ 号的 Fourier 变换，投到非正频率。上式的 $H_-$ 按其像读取。

对有界 $v_R=P_{R+l_R}v_R$，有
$$
   \boxed{\quad
       \mathcal G_R^* v_R\rightharpoonup f
               \quad\Longrightarrow\quad
          f\in\mathcal B_{l,\gamma},\qquad
           \|f\|\le\liminf_R\|v_R\| .
         \quad}                                                     \tag{2}
$$
在逆权下若 $v_R=Z_{R+l_R}v_R$，还可把 $L_s$ 换为[全零空间](../critical/wave.md) $N_s$，所得空间记 $\mathcal B^0_{l,\gamma}$。特别 $B=\infty$ 时这项附加条件自动，未据此把两个投影在原子门槛判为相等。

## 两份必要条件

首先固定 $\epsilon>0$，在 (1) 正负号分别用矩阵极限，令 $h=\pm1,\ \kappa=0$，谱门槛为 $1+\epsilon$。这两份的弱极限支在 $\Lambda\le\sqrt{1+\epsilon}/|r|$。对全零谱族同理，因为 $Z_{R+l_R}\le Z_{R(1+\epsilon)}$，不需要 $p$ 随门槛嵌套。送 $\epsilon\downarrow0$ 即得长度条件。

再令 $g_R(e)=j_m^*\mathcal R_R v_R(e)$。将 t16v 有号 Hankel 支撑用于 $\Pi_m v_R$，取其 $F=\sqrt{E-M}$ 变量为 $\sqrt R\,|r|$。静止角记 $j$，$n=|j-m|$，因普通角号已反转。写 $\omega(r)=1$ 于正轴，负轴取 $-i$。于是下式 Fourier 支在
$(-\infty,2\sqrt{R(R+l_R)}-2R]$，
$$
       e^{-2iRr}\omega(r)\sqrt{2|r|}
       \left(\frac{\sqrt R\,r-i\sqrt{2M}}
                    {\operatorname{sgn}(r)\sqrt{Rr^2+2M}}\right)^n
                         g_R(r^2+M/R).                              \tag{3}
$$
负轴没有额外的角号，因两枚根次数之和是偶数。无旋转标架中随 $j$ 固定的 $(-1)^j$ 两侧相同，可整体消去。式 (3) 的范数至多 $\sqrt2\|v_R\|$。

在离零的紧 $r$ 段、紧质量和有限静止行，用 $r'=\operatorname{sgn}(r)\sqrt{r^2+M/R}$ 换元。则
$$
    2R(r'-r)\longrightarrow M/r,\qquad
       \left(\frac{\sqrt R\,r-i\sqrt{2M}}
                    {\operatorname{sgn}(r)\sqrt{Rr^2+2M}}\right)^n
                   \longrightarrow e^{-i|\gamma|\sqrt{2M}/r}
$$
一致。把接近恒等的坐标变换移到光滑测试上，(3) 的弱极限为 $e^{i d_\gamma(M)/r} f(r)$。由一致有界和稠密性去掉所用截断。频率门槛趋于 $l$，证 Hardy 条件。范数下盖由 (1) 的渐近等距测试每个固定向量即得，未在变动输入上主张 $\mathcal G_R^*$ 等距。

因此对每个固定 $f$，
$$
 \boxed{\quad
     \limsup_R \|P_{R+l_R}\mathcal G_R f\|
                      \le\|\operatorname{proj}_{\mathcal B_{l,\gamma}} f\|.
       \quad}                                                       \tag{4}
$$
取实现上极限的子列，以单位投影向量作 (2) 的输入，提取弱子列即得。对 $Z,\mathcal B^0$ 亦然。

## 时间变量

令 $\lambda=-1/r$，$u(\lambda)=\lambda^{-1} f(-1/\lambda)$。在 $\gamma=l=0$ 时，条件即为
$$
      u(\lambda)\in L_{|\lambda|},\qquad
                   e^{-i\lambda M}u(\lambda)\in H_- .               \tag{5}
$$
因为这份换元为实轴二次空间的酉，且保持下半面 Hardy 空间，可作用于极点在上半面的简单 Cauchy 核及其闭张成验证。$\gamma\ne0$ 时指数改用 $d_\gamma(M)$，$l\ne0$ 时先乘 $e^{il/\lambda}$。本页只证必要性，未把所有 (5) 的向量当成可达波。

[packet]: ../../20261211-tangent-uniqueness/shell/arrival/packet.md
[inner]: ../../20261211-tangent-uniqueness/shell/arrival/inner.md
