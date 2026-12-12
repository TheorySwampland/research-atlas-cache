# 一根光轴的四相位投影传到全方向共同谱带

Lacia，t16x。固定三维最近邻单位耦合、精确临界、零场无限体积自由态的任一实际切线，增广网，去真空。用 t16y [整乘子与光端预算 (3)–(4)][entire]、12 [两方向预算 (1)–(2)][triangle]、[单轴锐带 (1)][sharp]、t16v [两标准质量线 (3)–(6)][cone] 及其各自上游候选。本文把 02 [单轴的四相位投影 (1)–(3)][axis] 所需的准确接口另列为 (A)。即便只取得单槽向负无穷逸出，下面的单槽传递仍适用。

## 共同谱上端

固定水平单位向量 $n$，令 $a=(E+\mathbf p\cdot n)/2,\ b=(E-\mathbf p\cdot n)/2,\ 4ab=M^2+k^2$。记
$$
   L=2\sqrt P,\quad R=2\sqrt{Q_n},\quad
   G_\beta=\sqrt{a+\beta^2 b+\beta M},\quad
   F_\beta=\sqrt{a+\beta^2 b-\beta M},\qquad 0<\beta\le1 .
$$
$\mathbf1_{L\le x}\le\mathbf1_{R\le x}$。写 $\phi_j(\beta)$ 为 $G_\beta,-G_\beta,F_\beta,-F_\beta$ 四个有号相位，$h=(h_j)_{1\le j\le4}\in\mathcal H^{\oplus4}$，置
$$
   W(t,\beta)h=\sum_j e^{it\phi_j(\beta)}h_j,\qquad
   B(t,\beta)=\sum_j e^{it\phi_j(\beta)} .
$$
$W$ 范数至多二，$B$ 至多四。$B$ 是两份余弦和的两倍。

**单轴输入。** 设对 $\beta=1$ 存在递增强连续的正交投影族 $E^\circ_\ell$，$\ell\in\mathbb R$，使对每个固定输入
$$
   \boxed{\quad
    \lim_{t\to\infty}
     \|\mathbf1_{R\le t+\ell}W(t,1)h\|^2
                         =\|E^\circ_\ell h\|^2 .
         \quad}                                                       \tag{A}
$$
允许 $\ell\to-\infty$ 时有非零极限投影。在 02 的应用中，两根标准直线取有号径向 Fourier 低谱，非标准输入对每个有限 $\ell$ 都保留在低侧。支撑线和相位按该稿，本文不要求四个坐标分别约化 $E^\circ_\ell$。令 $U_u$ 为沿 $n$ 的推进，$U_u b U_u^*=e^u b$，$U_u a U_u^*=e^{-u}a$，$U_u Q_n U_u^*=e^u Q_n$；四份直和的同一变换记为 $\mathbb U_u$。定义
$$
     E^\beta_\ell=\mathbb U_{\log\beta}
                   E^\circ_{\sqrt\beta\,\ell}\mathbb U_{\log\beta}^* .
$$

**传递结论。** 令 $t\to\infty$，允许 $\beta_t\to\beta\in(0,1]$、$\ell_t\to\ell$，假设 $0<\beta_t\le1$ 且 $t(1-\beta_t)\to\infty$。则对所有固定 $h$，
$$
 \boxed{\qquad
     \mathbf1_{L\le t+\ell_t} W(t,\beta_t)h
                     = W(t,\beta_t) E^\beta_\ell h+o_{\mathcal H}(1).
          \qquad}                                                      \tag{1}
$$
此式照样适用于 $R$，后者不要求 $t(1-\beta_t)\to\infty$。故两种低谱投影的差在这些波上范数趋零。若只知对某个 $h$ 和所有 $\ell$ 有 $\|\mathbf1_{R>t+\ell}W(t,\beta)h\|\to0$，则在所给 $\beta_t$ 下亦有
$$
        \boxed{\quad
         \|\mathbf1_{L>t+\ell_t}W(t,\beta_t)h\|\to0 .
            \quad}                                                    \tag{2}
$$
该单侧式不需 (A)。

### 两个准备步骤

首先对任意 $\beta_t\to\beta>0$，
$$
                \|W(t,\beta_t)h\|^2\longrightarrow\sum_j\|h_j\|^2 .
                                                                    \tag{3}
$$
这是外变量的非驻相。固定正质量 $M$ 和 $b>0$ 后，在 $k$ 离零的紧段上各个相位差的一阶导数都不为零，且固定 $M,b$ 时在参数小邻域一致离零。确实 $G^2-F^2=2\beta M>0$，两者关于 $k$ 的导数分别为 $k/(4bG),k/(4bF)$。先对光滑内支振幅分部，再用一次范数逼近和支配收敛，质量测度可任意。特别 (A) 在低、高两个正交子空间上分别意味着向量误差为零。由
$$
 W(t,\beta_t)=U_{\log\beta_t}\,
        W(t\sqrt{\beta_t},1)\,\mathbb U_{\log\beta_t}^*,
     \qquad
 U_{\log\beta_t}^* R U_{\log\beta_t}=R/\sqrt{\beta_t}
$$
以及单轴有限端的强连续、上下夹逼，得到 (1) 的单轴式。

其次，对某一共同有限谱向量 $v$，记 $A,B$ 是 $2\sqrt{Q_n},2\sqrt{Q_{-n}}$ 在 $v$ 上的上端，$B$ 此处是数。若 $T>0,\ 0<\gamma<1$，则
$$
 \boxed{\quad
     \sup\operatorname{supp}_{B(T,\gamma)v} L
         \le T+A+\frac{B^2}{2T(1-\gamma^2)} .
      \quad}                                                         \tag{4}
$$
事实上 $B(T,\gamma)$ 为三动量整乘子，因两份余弦加和消掉质量的奇次幂。在相对 $n$ 转角 $\theta$ 的方向，令 $c=\cos(\theta/2),d=\sin(\theta/2)$。由 t16y 的负能光端公式及 12 两方向预算，该轴上端至多
$$
       A|c|+B|d|+T\sqrt{c^2+\gamma^2 d^2}
           \le T+A+B|d|-\tfrac12 T(1-\gamma^2)d^2 .
$$
取最大即得 (4)。要控制的是整乘子，单独一份半波不由此得到真支撑。

### 固定一段先行时间

只须证明对任一固定 $\epsilon>0$，若
$$
       \|\mathbf1_{R>\tau+\ell-3\epsilon}W(\tau,\beta)h\|
                                      \longrightarrow0
                                        \quad(\tau\to\infty),        \tag{5}
$$
则 $\|\mathbf1_{L>t+\ell_t} W(t,\beta_t)h\|\to0$。这显然涵盖 (2)。在 (A) 下对 $E^\beta_{\ell-3\epsilon}h$ 应用，再送 $\epsilon\downarrow0$；其余高侧直接由 $\mathbf1_{L\le t+\ell_t}\le\mathbf1_{R\le t+\ell_t}$ 控制，即成 (1)。

先固定大 $\tau$，令 $w_\tau=W(\tau,\beta)h$。取共同有限谱向量逼近其在 $R\le\tau+\ell-3\epsilon$ 的投影，仍保留 $R\le\tau+\ell-2\epsilon$ 的上盖。这是 12 锐带 (1)，另一根轴的代价可依 $\tau$ 及逼近精度而变。固定逼近向量后令 $t\to\infty$，在 (4) 取 $T=t-\tau,\gamma=\beta_t$。余项趋零，故所得向量最终在 $L\le t+\ell_t$ 内。撤去逼近，并用固定 $\tau$ 下 $W(\tau,\beta_t)h\to w_\tau$，得到
$$
  \limsup_{t\to\infty}
       \|\mathbf1_{L>t+\ell_t}B(t-\tau,\beta_t)W(\tau,\beta_t)h\|
          \le 4\,\|\mathbf1_{R>\tau+\ell-3\epsilon}w_\tau\| .        \tag{6}
$$

最后对 $\tau\in[N,2N]$ 作概率平均。左侧在取上极限**以前**先平均向量，用三角不等式和有界的反 Fatou 即由平均的右端控制，无须把共同有限谱逼近选成可测。乘积的四个对角项正是 $W(t,\beta_t)h$。异指标 $i\ne j$ 的项为
$$
      e^{it\phi_i(\beta_t)}
        \left(\frac1N\int_N^{2N}
        e^{i\tau(\phi_j(\beta_t)-\phi_i(\beta_t))}\,d\tau\right) h_j .
$$
先送 $t\to\infty$，范数可去掉最左酉，括号对固定 $N$ 强收敛。再送 $N\to\infty$，由正质量且 $F_\beta=0$ 仅在外变量零测集，括号强趋零。右端由 (5) 趋零。这就得到所需结论。此处先行时间的作用在于把单轴逸出转成一笔可固定的上端节省，随后才付另一根轴的有限代价。

## 完全并列的受调制版本

在 $\beta=1$ 时写 $r_j=\phi_j(1)$，$c_{n,j}=p_n/r_j$，$p_n=\mathbf p\cdot n$。记 $\mathbb T_k$ 在四份上分别乘 $e^{ik(c_{n,j}-r_j)/2}$。有
$$
 \boxed{\quad
   \lim_{k\to\infty}\limsup_{t\to\infty}
      \|\mathbf1_{L\le t+\ell} W(t,1)\mathbb T_k h
                               -W(t,1)\mathbb T_k E^\circ_\ell h\|=0 .
   \quad}                                                            \tag{7}
$$
确实固定 $k$ 时，
$t\phi_j(1-k/t)=tr_j+k(c_{n,j}-r_j)/2+o(1)$ 几乎处处，由
$\phi_j'(1)=(r_j^2-p_n)/(2r_j)$。对每个输入的普通范数误差趋零。若 (7) 失效，可取 $k_i\to\infty$ 后为每个 $k_i$ 取充分大 $t_i$，使两份替换误差小、$k_i/t_i\to0$ 而保留反例，与 (1) 矛盾。此处只得到 $k\to\infty$ 后的结论。特别在非标准输入上，(7) 允许完全并列时仍留有在每个方向调制后都向低侧逃逸的波。

[entire]: ../../20261211-scale-rigidity/sphere/velocity.md
[triangle]: ../../20261212-ising-12-scale-flow/cone/triangle.md
[sharp]: ../../20261212-ising-12-scale-flow/sharp.md
[cone]: ../../20261211-tangent-uniqueness/shell/arrival/cone.md
[axis]: ../../20261211-ising-c4-02-entropy/outgoing/axis.md
