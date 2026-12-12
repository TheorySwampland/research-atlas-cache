# 自身采样点的伸展指数增长

本端 ising-03，Lacia。2026-12-12 UTC。采用[显式高矩 (1)、(4)–(16)](gevrey.md)、[两枚滤子 (3)–(8)](pulse.md)、[密度格的停止](density.md#同时控制全部更小半径)及全部候选上游。仍在满足有限窗混合式和双楔输入的扇区，包括相应的翻号偶部分。模型为三维临界最近邻 Ising 的实际磁切线。08 [纯奇异](../../20261211-ising-c4-08-even-spectrum/normal/singular.md)已排除位置概率的绝对连续部分；[任意对数幂](../seam/iterate.md)给出两种取样的逐点增长和衰减。本页用相同的旋转配对，但对高密度层按其密度求和，给出超出任意固定对数幂的自身采样结论。

## 结论

任取一枚指定的实际磁切线 $X$，$\nu$ 是内部位置概率的共同谱上的标量实现。共同谱几乎处处，对 $\nu$ 几乎每个 $y$，
$$
 \boxed{\qquad
     \frac{\nu([y-r,y+r])}
          {r\exp((\log(1/r))^\gamma)}
                  \longrightarrow+\infty
                    \qquad(0<\gamma<1/46).
       \qquad}                                                       \tag{1}
$$
逐点事件可取对所有这些 $\gamma$ 同时成立。结合[显式高矩稿 (3)](gevrey.md#结论)，对 $dy$ 几乎每个 $y$ 反而有
$$
   \frac{\nu([y-r,y+r])}{r}
          \exp\!\left(\frac{\log(1/r)}
                           {(\log\log(1/r))^\beta}\right)
            \longrightarrow0\qquad(\beta>49).
$$
这两句均不以 $\nu$ 无原子为前提。特别 $\nu$ 可由一份依赖该概率的 Borel 集承载，对任意固定 $0<\gamma<1/46$，该集合在小半径规范
$g_\gamma(r)=r\exp((\log(1/r))^\gamma)$ 下的 Hausdorff 测度为零。此处仍容许维数为一的承载集。

在指定切线的单位中心窗内，取原点推进 Gaussian 测试 $x$ 的同侧有限复张成，记 $\mathbb E_x$ 为谱积分，$\Lambda=b\rho$，$\rho$ 包含外部质心。取 $\omega(c)=(1+c^2)^{-m_0}$，$m_0$ 充分大。对任意 $p\ge e^4$、$N\ge0$ 和任意固定 $q_0>46$，
$$
 \boxed{\begin{split}
 &\sup_w\mathbb E_x\int\omega(c-w)
              \min\left(p\Lambda([c-p^{-1},c+p^{-1}]),e^N\right)dc\\
 &\hspace{20mm}\le C_{x,q_0}\left(
                \frac{(1+N+\log\log p)^{q_0}}{\log p}\right)^{1/4}.
 \end{split}}                                                       \tag{2}
$$
允许权中心 $w$ 依赖单位窗标签。等价的格界由下文 (10) 给出。以下始终与当前固定输入一起使用定量常数。

## 高密度的配对范围

设 $S=\log p_{\rm end}$ 充分大，取 $s\in[S/2,S]$、$p=e^s$。要证 (2) 在 $p_{\rm end}$ 成立，只须处理 $0\le N\le S/16$；其余由
$\int p\Lambda([c-p^{-1},c+p^{-1}])dc=2b$ 即得。以下令
$$
     T=1+N+\log S,\qquad J=\left\lceil(N+2\log S)/\log 2\right\rceil ,
            \quad D=2^J,\qquad d=2^\ell,\quad0\le\ell\le J .
$$
于是 $1\le d\le D\le p^{1/4}$。取[显式高矩稿](gevrey.md)中固定的
$$
 r>2,\qquad e>3,\qquad t_1>r-1,\qquad t_2>1+e,\qquad
               \theta=4r+2+(t_1+t_2)/4 .
$$
仍以 $K_*$ 表该稿的图上盖，$U,V$ 为两侧算子三个真空范数的上盖，$A=p^3/d,\ L=p/d$。本节的 $T$ 替换该稿配对时的 $\log s$。由该稿 (16)，现对前述全部密度档有
$$
    \frac{|\langle T_f z,v\rangle|}{p}
       \le C T^\theta
         (K_*+2e^{-6T})^{3/2}(V+e^{-6T})^{1/2}+C e^{-6T}.
                                                                    \tag{3}
$$
这里 $T_f$ 是反向旋转余项，$v,z$ 仍为同一对滤子作用于 $x$。逐项说明扩展。

* $p^{11/4}\le A\le p^3$，所以[滤子稿 (5)](pulse.md#分带的量)的粗图界继续成立。确实[单壳 (1)](turn.md)和高端的粗尾只要求 $p^2\le A\le p^4$ 即可按二幂求和。$T_f z$ 的链式中，$Z=m/d$ 仍满足 $\Gamma(Z,Z)\lesssim A Z$，不需要 $d$ 小于一。
* 正相位仍删去 $u\le T^{-t_1}$，纵向近窗和远窗改取
$L_1=c_*T^{-t_1}L,\ L_0=T^{-t_2} L_1$。由显式高矩稿 (6)–(7)，两处误差均可取 $O_j(e^{-jT})$，因 $t_1/(r-1)>1,\ t_2/(1+e)>1$。这里 $s\le S\le e^T$，所以原来的任意固定 $s$ 幂损失亦被吸收。变形楔处仍有 $L/A=p^{-2}$，近窗的几何条件不变。
* 取 $T\le n<T+2$ 的偶整数用于显式高矩稿 (13)，右谱截断常数取该稿 (14) 所用的 $e^6$。于是 (14)–(15) 的 $s^{-6}$ 换成 $e^{-6T}$。两壳上盖及其积分仅用 $L/L_0=c_*^{-1}T^{t_1+t_2}$，遂有 (3)。这里借用的是已给出所有矩阶共同常数的 (13)，并未在固定矩阶的定性估计中令阶数变化。

## 按密度作加权

沿用滤子稿的紧窗 $\psi=\phi'$、代数衰减正窗 $h(u)=(1+u^2)^{-n_0}$，$n_0\ge3$ 固定，与上节矩阶无关。以 $g_c(y)=g(p(y-c))$ 读任一横窗。写
$$
      m=pH_{h_c},\quad m_*=p\Lambda([c-1/p,c+1/p]),
          \quad q=p H_{\psi_c},\qquad
      w_0(t)=\min(t,t^{-1/4}) .
$$
用 $\mathbb E_*$ 表滤子稿的三份固定谱积分之和。该稿 (4) 仍允许取
$$
   U=C_x(\mathbb E_*w_0(m/d)^2)^{1/2},\quad
   V=C_x(\mathbb E_*w_0(m/d)^2 |q/m|^2)^{1/2},
                 \qquad K_*=C'_x(U+A^{-1/2}).
$$
在 $m=0$ 的商取零。**本页的求和权为 $d$**。有
$$
   \sum_{d=1,2,4,\ldots,D} d\,w_0(m/d)^2
                    \le C\frac{m^2}{1+m}\min(1,D/m).
                                                                    \tag{4}
$$
若 $m<1$，每项为 $m^2/d$。若 $1\le m\le D$，分别对 $d\le m$ 的 $d^{3/2}/\sqrt m$ 及 $d>m$ 的 $m^2/d$ 求和，各至多 $Cm$。若 $m>D$，总和至多 $C D^{3/2}/\sqrt m\le C D$。

记 $\mathcal I_+$ 为按 $d$ 加权的上述有限求和，再按
$\omega(c-w)dc\cdot 2\,ds/S$ 在 $\mathbb R\times[S/2,S]$ 积分。则
$$
      \mathcal I_+(1)\le C D,\qquad
      \mathcal I_+ K_*^2\le C_x .
                                                                    \tag{5}
$$
第一份直接，第二份用 (4) 及 $\int m\,dc=\|h\|_1 b$，图界的余量 $\sum d/A\lesssim D^2/p^3$ 也有统一上盖。由于 $D\le 2 e^N S^2$，给 $K_*$ 和 $V$ 加上 (3) 中的标量误差后，误差平方的加权积分至多 $C S^{-4}$。

## 热方程的高密度权

下面证明
$$
                \mathcal I_+ V^2\le C_x(1+\log D)/S .              \tag{6}
$$
定义
$$
 \begin{aligned}
   W_D(t)&=\frac1{1+t}-\frac1{2D+t}
           \asymp \frac1{1+t}\min(1,D/t),\\
   \Psi_D(0)&=\Psi_D'(0)=0,\qquad
                          \Psi_D''=W_D\quad(t\ge0).
 \end{aligned}
$$
则 $0\le\Psi_D(t)\le t\log(2D)$。取每份固定 $\Lambda$，令 $u=g_{e^{-s}}*\Lambda$ 为 Gaussian 平滑，$Q=e^{-s}\partial_c u$。同[平方根对数稿 (6)](dilution.md#热耗散只付一次对数)的分部给
$$
   \partial_s\int\omega\,\Psi_D(u)\,dc
         =\int\omega\,Q^2 W_D(u)\,dc
                  -e^{-2s}\int\omega''\Psi_D(u)\,dc .
$$
省略权中心。因 $\int u=b$，$|\omega''|\lesssim\omega$，积分整个 $s\ge0$ 后，耗散至多 $Cb\log(2D)$。

由 (4) 只需将此上盖用于 $|q|^2 W_D(m)$。按[紧窗热耗散 (7)](pulse.md#光滑紧窗的热耗散)的 Fourier 分解，$q$ 为
$\sum_{j\ge0}\int K_j(v) Q_j(c+v/p)\,dv$，其中 $Q_j$ 取热参数 $s+j\log 2$，相应光滑密度 $u_j$ 有
$$
             u_j(c+v/p)\le C 2^j(1+|v|)^{2n_0} m(c) .
$$
函数 $W_D$ 为两个一次逆因子的乘积再乘 $2D-1$。故
$$
       W_D(m(c))^{1/2}
           \le C 2^j(1+|v|)^{2n_0} W_D(u_j(c+v/p))^{1/2}.
$$
沿用该稿的 Minkowski 求和即可，因为 $K_j$ 的各固定阶半范数按 $2^j$ 任意幂下降。由各份固定向量都有有限的 $b$ 一阶矩，得到 (6)。这里选用凸原函数，代价是总质量乘一次对数，避免了对最高密度按 $D$ 收费。

## 最细网格

在滤子稿 (6) 的两边都乘 $d$ 再求和。每个 $1\le m\le D$ 都有一档 $d\le m\le2d$，故 $d\,m_*/m\ge m_*/2$。由 (3)、(5)、(6) 与 Hölder，
$$
 \begin{split}
    \frac2S\int_{S/2}^S\mathbb E_x\int\omega
                        \mathbf1_{\{1\le m\le D\}}m_*\,dc\,ds
    &\le C_x T^\theta
             \left(\frac{1+\log D}{S}\right)^{1/4}
            +C_x\left(\frac{1+\log D}{S}\right)^{1/2}
                         +C D e^{-6T} .
 \end{split}                                                       \tag{7}
$$
乘 $d$ 的读数误差 $UV$ 已由第二项控制。对 $m<1$，有 $m_*\lesssim m$，故这部分的 $m_*$ 至多 $C m_*/(1+m)$，其相同平均由[平方根对数稿 (7)](dilution.md#从中心球到平滑密度)取密度门槛一给出 $O_x((1+\log S)/\sqrt S)$。在 $m>D$ 处只取 $e^N$，上盖为
$$
             \mathbb E_x\int \omega\,e^N\mathbf1_{\{m>D\}}dc
                                  \le C_x e^N/D\le C_x S^{-2}.
                                                                    \tag{8}
$$
所以 (7) 给出
$$
     \frac2S\int_{S/2}^S\mathbb E_x\int\omega
                         \min(m_*,e^N)\,dc\,ds
                         \le C_x(T^{4\theta+1}/S)^{1/4} .
                                                                    \tag{9}
$$
按原稿常数，$4\theta+1=16r+9+t_1+t_2$ 可以取为任一大于 $46$ 的固定数。

对格长 $\ell=1/p$ 按平移固定的半开格 $I_i$，在格内选 $c_i$，有
$$
 \int\omega(c-w)\min(m_*,e^N)\,dc
         \asymp\sum_i\omega(c_i-w)
                              \min(\Lambda(I_i),e^N\ell).
                                                                    \tag{10}
$$
因为球包含本格、至多触及相邻有限格。细格与粗格的比较按[原稿 (9)](dilution.md#从中心球到平滑密度)，或直接把细格按粗格拆开，落在同一粗格的各片总和至多为其质量，也至多为 $3e^N$ 乘粗格长。于是 (9) 对 $p_{\rm end}=e^S$ 给出 (2)，常数与权中心无关。可测中心版本的每段估计均按原有单位窗读出，只需取有限中心分片后用平移权的一次范数连续性，见平方根对数稿末节。

## 内部位置和所有更小半径

对固定有界区间 $I$，在完整位置谱上 (2) 给
$$
 \boxed{\begin{split}
  &\mathbb E_x\int_I
    \mathbf1_{\{\exists\,0<r\le e^{-S}:
              \ \Lambda([y-r,y+r])\le e^N r\}}\,d\Lambda(y)\\
  &\hspace{20mm}\le C_{x,I,q_0}
                    \left(\frac{(1+N+\log S)^{q_0}}{S}\right)^{1/4}.
 \end{split}}                                                       \tag{11}
$$
确实取 $n=\lceil S/\log2\rceil$，在每个第 $n$ 代二进母格内，以第一次满足
$\Lambda(J)\le 2e^N |J|$ 的后代格停止，可从该母格本身开始。所有停止格不交，总质量至多母格质量，也至多 $2 e^N$ 乘母格长度。若左侧事件成立，取 $2^{-j}\le r<2^{1-j}$，必有 $j\ge n$，含 $y$ 的该代格满足停止条件。因此左端由 (10) 在第 $n$ 代及 $N+\log 2$ 处的格和控制，交于 $I$ 的母格权有统一正下界。也可用停止格对存在性事件直接取外测度上盖。

选 $\gamma<\gamma'<1/q_0<1/46$，$S=2^k$，$N=S^{\gamma'}$。上盖可和，故在 $\mathbb E_x$ 几乎处处及 $\Lambda$ 几乎处处，所有充分大的 $k$ 在半径 $0<r\le e^{-2^k}$ 上均有相反的严格密度下界。对相邻 $2^k$ 之间的 $\log(1/r)$ 作比较，先得 (1) 对 $\Lambda$ 的结论。$b>0$ 时去掉固定正因子 $b$，再去固定质心平移。由可数个区间和参数、共同谱零集传递及固定单位变换不影响结论，按[自身采样稿末节](density.md#同时控制全部更小半径)得每枚指定切线的 (1)。Hausdorff 零测集亦按该稿的五倍覆盖，$g_\gamma(10r)\lesssim_\gamma g_\gamma(r)$，对可数个趋近 $1/46$ 的指数取交即可。

**范围。** (1) 不排除存在奇异连续位置概率，也没有得到维数的固定间隙。(2) 中的常数依赖局域测试，(11) 的常数还允许依赖所取紧区间。未把这些定量常数传到整个 Hilbert 单位球。
