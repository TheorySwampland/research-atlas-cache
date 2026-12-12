# 一枚纵坐标和反向零旋转的一次相等

ising-max-10，Lacia。接[有限相位 (1)](compress.md)及其全部候选输入，另用 02 [反向零旋转 (1)–(4)](../../20261211-ising-c4-02-entropy/vertex/tilt.md)、[固定频带的尾部延拓](../../20261211-ising-c4-02-entropy/vertex/shell.md#无开隙)和 03 [单次正热位移 (1)](../../20261211-ising-c4-03-even-channel/cone/opposite.md)，Git blob 为 9b308277、3ff18ddb、db4dc11e。固定单条实际磁切线，仍用同一增广网。03 作用一次正时间后用完整反向荷，02 在零时间的一阶系数上用单磁投影。下面用一次非零有限时间，只读单磁压缩。

## 读数的定义

用 $2ab=k^2+m^2$，$A=b(Y_+^2+Q)$，$Y_+=i\partial_k|_b$，$Q$ 为本端内部长度平方。$c\ne0,\ \Re c\ge0,\ \theta=(1+c)^{-1}$。取物理单磁压缩
$$
              G=\Pi_{\rm phys} e^{-c A/2}e^{-a}\Phi .
$$
在有界 $b$ 带上先读普通范数。用 $y=k/a$ 和反向标架 $da\,dy\,d\rho_X(m)$，
$$
 \begin{aligned}
    h_t&=J^*e^{-c Q/(4t)}U_t,\qquad t=\frac1{2b}=\frac a{a^2y^2+m^2},\\
    G(a,y,m)&=\sqrt\theta\,e^{-\theta a}\,e^{\theta t m^2}h_t(m).
 \end{aligned}                                                       \tag{1}
$$
先在固定 $b$ 作一维 Gaussian 积分，纯虚时取连续边值。在两个标架之间单磁波不带静止旋转相位。第二式给固定 $a>0$ 的代表，以下的等式按这份代表读。

## 命题

任取 $a_0>0,\ v\ne0$，则
$$
  \boxed{\qquad
       G(a_0,y+v,m)=G(a_0,y,m)
                    \quad\Longleftrightarrow\quad
          X\text{ 整场律伸缩固定}.
     \qquad}                                                        \tag{2}
$$
左边只需对 $\rho_X$ 几乎每个 $m$ 在正 Lebesgue 测度的 $y$ 集合成立，集合可以随 $m$ 变化。固定 $a_0$ 时也可读成 $G(a_0,\cdot,\cdot)$ 在一份非空正开频带上没有 $y$ 的 Fourier 分量，取全部磁质量。两种条件均未由实际模型证明。

## 固定切片的正则性

$h_t$ 在正轴邻域有 $L^2(d\rho_X)$ 值全纯延拓，见有限相位稿。在固定的窄扇区有
$$
               \|h_t\|\le C_c h_X(|t|^{-1/2}),
        \qquad h_X(l)=\sqrt{K_X(1/l)/l}.
$$
确实将 $m$ 按 $|t|^{-1/2}$ 换单位，在单位时间的小复邻域作有限相位稿的 Gaussian 分片，缩小扇区保证 $\Re((1+c)/t)\ge c_0/|t|$。由局部 Taylor 展开和可数小盘覆盖，可取 $\rho_X$ 几乎每点皆解析的代表。具体在半小盘上，Taylor 系数的绝对值上盖的和属于 $L^2(d\rho_X)$，可先取绝对收敛代表再在交叠处用稠密参数表拼合。因而 (1) 对每个正紧质量段有 $L^2$ 值的 $a,y$ 局部实解析代表。

固定 $a_0$，限在 $m\in[d,D]\Subset(0,\infty)$。当 $|y|$ 很大时，$t_0=1/(a_0y^2)$，$t/t_0=1+O_{D,a_0}(|y|^{-2})$。在两条实尾各自的小复扇区，用上段 Taylor 估计在 $t_0$ 展开，得到
$$
        \|G(a_0,y,\cdot)\|_{[d,D]}
                 \le C(1+|y|)^{\delta_+},\qquad
        \|\partial_y G(a_0,y,\cdot)\|_{[d,D]}
                 \le C(1+|y|)^{\delta_+-1} .                        \tag{3}
$$
后式用稍小扇区上的 Cauchy 上盖。固定紧 $y$ 上先有限覆盖 $t$ 的正紧范围再展开。这里不以磁谱的任何密度作除数。

## 从一条横轴到全部时间

(2) 左边由逐点实解析延拓为全部 $y$ 的等式。在每个正紧质量段求导，导数周期且在无穷端趋零，由 (3) 故为零。若用开频带条件，按 02 的尾部延拓，把 Fourier 积分的两实尾分别转到下半面的近实射线得正频处解析性。可先加 $e^{-\epsilon|y|}$ 再去极限，(3) 使两射线上在各正频内紧片有指数支配。负频由偶性。于是 Fourier 支在零点，(3) 只许常数。两种情形均得
$$
             e^{\theta t m^2}h_t(m)=g(m)
                     \quad\text{几乎每个 }m,\quad t>0 .
$$
确实固定 $a_0,m$ 已扫过 $0<t<a_0/m^2$，解析延拓即够。

末步把质量函数变成常数。对固定 $D>0$，在 $t\downarrow0$ 有
$$
   \|\mathbf1_{m\le D}(h_t-\alpha_t)\|_{L^2(d\rho_X)}
                      \le C_D t^{\eta/2},\qquad
       \alpha_t=\langle Z,e^{-cQ/(4t)}U_t\rangle,\quad
                   |\alpha_t|\le C .
$$
按 02 [两端 (1)](../../20261211-ising-c4-02-entropy/glancing/liouville.md)（c69ca9ba），将输入按照 $\Lambda$ 在 $j\sqrt t$ 至 $(j+1)\sqrt t$ 上分段，范数至多
$C h_X(1/\sqrt t)(1+j)^N e^{-c_1 j^2}$，来自余弦支撑及实热分片。乘子为收缩。各段按两端稿 (1) 和 $\|L_{(j+1)\sqrt t} Z\|\lesssim 1/h_X(1/((j+1)\sqrt t))$ 配对，滑动幂只再花 $j+1$ 的固定幂。取一列 $\alpha_t\to\gamma$，对所有 $D$ 得 $g(m)=\gamma$。调用有限相位 (1) 即证固定。反向该稿最后一式直接使 (1) 与 $y$ 无关。
