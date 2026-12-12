# 一份无历史假设的壳平均

采用[正热窗 (1)–(4)](beta.md)、主端[变化起点与相对初值 (1)–(2)](../sphere/history.md)、10 [实磁源的壳下盖及固定点计算 (4)、(7)][green]与所列上游的候选输入。仍取题定精确临界原格的实际切线。以下的检测权与比较指数无关，比较端只使用磁质量谱 $\rho_X$ 的 Stieltjes 变换。这里证明的是下盖及取等后的刚性，所需上盖仍缺。

## 检测量

用 $K_X(1)=1$、$K_X(s)=(2\pi/s)\int e^{-s m}d\rho_X(m)$。记
$$
 \begin{aligned}
      n_X(t)&=\int\frac{t^2}{m^2+t^2}\,d\rho_X(m),&
      J_Y(R)&=K_Y(1/\sqrt R)/\sqrt R,\\
      w(x)&=\frac1{\mathrm B(1/4,1/2)\,x^{3/4}(1+x)^{3/4}},&
      S_Y(R)&=4 J_Y(R)\int_{3/R}^\infty m_Y(Rx)w(x)\,dx .
 \end{aligned}
$$
$m_Y$ 为 10 的**无穷远磁源**非增密度，使用 $W(p)=\sqrt{2/\pi}\,K_0(p)$ 作归一。$\mathrm B$ 是 Beta 函数。对 $0<\delta<1/4$，取相互独立的
$$
      Z\sim\operatorname{Gamma}(1/4,1),\qquad
      B\sim\operatorname{Beta}(1/2,1/2-\delta),\qquad
      U\sim\operatorname{Beta}(1/2-\delta,1/2-\delta).
$$
令 $\mathcal J=[\alpha-1/2,\beta-1/2]$，其中 $\alpha,\beta$ 是统一磁滑动幂。置
$$
        A_X(\delta)=\mathbb E\frac1{n_X(\sqrt{Z/(BU)})},\qquad
        A_X^*=\max_{\delta\in\mathcal J}A_X(\delta).
$$

对任意实际切线列 $Y_j$ 及 $R_j\to\infty$，若
$X_j=(Y_j)_{[1/\sqrt{R_j}]}\to X$，则
$$
           \boxed{\quad \liminf_j S_{Y_j}(R_j)\ge A_X^*. \quad}    \tag{1}
$$
取等则 $X$ 的整场尺度固定，且任一取到最大值的 $\delta$ 给出磁维数 $1/2+\delta$。若 $X$ 已固定，取 $Y_j=X$，则对任何 $R_j\to\infty$ 取等。因此在 07 [固定点选择][select]及原格上游输入下，
$$
 \boxed{\qquad
      \text{完整 C}\quad\Longleftrightarrow\quad
          \forall X\text{ 实际切线},\
             \liminf_{R\to\infty} S_{X_{[\sqrt R]}}(R)\le A_X^* .
       \qquad}                                                      \tag{2}
$$
若只要求出现一枚固定切线，取一列 $Y_j,R_j$ 使 $S_{Y_j}(R_j)-A_{X_j}^*$ 的下极限非正即可。$A_X^*$ 对切线连续，由下文的支配和质量谱模糊收敛。

## 有界性及历史

由磁谱累计量与二点比较，
$n_X(t)\asymp\rho_X([0,t])\asymp K_X(1/t)/t$。第一步的上盖把 $m>t$ 的各档按 $(t/m)^2$ 计，再用滑动上幂求和；第二步见主端[单距离稿](../sphere/angle.md#比较指数与首谱分开)。故对 $0<t\le1$ 有 $1/n_X(t)\le C t^{1-2\beta}$，对 $t\ge1$ 有共同上盖。因 $B,U\le1$ 且 $\beta-1/2<1/4$，可按 $C(1+Z^{1/2-\beta})$ 支配期望。Beta 参数均在正紧段上，密度也有共同可积上盖。$n_X$ 在正紧段对 $X,t$ 连续，由质量谱模糊收敛及上述尾控制即得。于是 $A_X(\delta)$ 联合连续，$A_X^*$ 有共同的正上下界。

只须考虑 $S_Y(R)$ 有共同上盖的列。$6/R\le x\le1$ 时，在 $[x/2,x]$ 上由单调性得
$$
      J_Y(R)m_Y(Rx)\le C x^{-1/4},\qquad
      J_Y(Rx)m_Y(Rx)\le C x^{-(3/4-\alpha)} .
$$
第二式用滑动下幂。$3/R\le x<6/R$ 的第二式由共同低段界。于是主端[相对初值 (1)](../sphere/history.md)可取 $N_j=1$、$\kappa_{\rm hist}=3/4-\alpha<1/4$。此处无需预设历史成立。

## 正平均与取等

对实现 (1) 左边的列抽取主端弱极限和初值 $C$。按相对初值稿，$\kappa=1/(2\sqrt{2\pi})$ 为它的磁配对系数。10 [源壳 (4)][green]给
$$
          H_C(x)=\|e^{-x\Lambda^2/2}C\|^2
                   \le\liminf_j\frac{J_{Y_j}(R_j)}{2\pi}
                                           m_{Y_j}(R_jx)
                        \qquad(x>0).                               \tag{3}
$$
这里沿该子列取下极限。固定任意 $\delta\in\mathcal J$，另取独立的 $V\sim\operatorname{Gamma}(1-\delta,1)$。则 $BV$ 为单位速率、形状 $1/2$ 的 Gamma 变量，故 $Z/(BV)$ 恰有密度 $w$。以 $t^2=Z/B$ 平均[正热窗 (1)](beta.md)得
$$
      \liminf_j S_{Y_j}(R_j)
           \ \ge\ 8\pi\int H_C(x) w(x)\,dx
           \ \ge\ A_X(\delta).                                    \tag{4}
$$
第一步是 (3) 和 Fatou。第二步取等迫使几乎每枚 $t$ 在正热窗取等，任一枚便由[单半径判据](bessel.md)得到整场尺度律。选最大化参数即得 (1) 及其取等结论。

固定点反向令 $d=1+2\delta$ 为实际磁指数，$K_X(s)=s^{-d}$。由 10 [固定点计算 (7)][green]，
$m_X(p)\sim\sqrt\pi\,\Gamma(1/2+\delta)p^{-\delta}/2$。在 $p\ge3$ 使用同阶上盖，因 $\delta<1/4$ 可作支配积分。于是
$$
   \lim_{R\to\infty}S_X(R)
       =2\Gamma(1/2+\delta)^2\,\frac{\Gamma(1/4-\delta)}{\Gamma(1/4)}
       = A_X(\delta).
$$
最后一步用
$n_X(t)=\Gamma(\delta)\Gamma(1-\delta)t^{2\delta}/(4\pi\Gamma(2\delta))$，
$\mathbb E U^\delta=2^{-2\delta}$，
$\mathbb E B^\delta=\Gamma(1/2+\delta)\Gamma(1-\delta)/\sqrt\pi$。
再用 (1)，故等于 $A_X^*$。

## 与一次位移差的权

权的比值可显式读取。若 $L$ 以概率 $a_n=(-1)^{n+1}\binom{3/4}n$ 先选整数 $n\ge1$ 再取 $\operatorname{Gamma}(n,1)$，则
$$
      \mathrm B(1/4,1/2)\,w(x)
             =x^{-3/2}\,\mathbb E(1-e^{-Lx}) .
$$
确实 $a_n>0$，由二项式级数和单调极限总和为一，代入 $(1+x)^{-n}$ 即得。这说明检测权是 10 [一次位移差 (4)][increment]径向权的正混合；此处没有对无界混合变量直接使用其逐参数的 $o(1)$ 误差。

[green]: ../../20261211-ising-c4-10-replica-coupling/orbit/green.md
[increment]: ../../20261211-ising-c4-10-replica-coupling/orbit/increment.md
[select]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
