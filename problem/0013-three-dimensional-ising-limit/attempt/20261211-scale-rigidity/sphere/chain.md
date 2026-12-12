# 所有角行的推进与两条相反的单调量

Lacia，t16y。固定题定一枚实际磁切线，使用本端[零质量方向 (1)–(6)](../mirror/casimir.md)、[相邻行 (3)–(5)](../mirror/shift.md)、[固定段费用 (1)](../mirror/cost.md)及各自候选输入。真实推进速度 $D$ 的约定见 02 [五个读数 (1)–(2)][speed]。不加时间轴宽，不假定二点为幂。以下 $Z=\sqrt P$，$P$ 为全部方向的二次光荷共同上谱算子，$t=\log Z$。零质量方向射线取第一坐标正向。

## 矩阵的正差

固定总次数 $j\ge1$。以 $C_m$ 表[零质量方向](../mirror/casimir.md)的 $C_{j,m}$，$-j\le m\le j$。取 $C_m$ 的任何有界上谱截断时，以下谱读数只用该截断以下的部分。设
$$
 \begin{aligned}
      N_m(t)&=\|C_m(e^t)\|^2,\qquad
      B(t)=e^{-4jt}\operatorname{diag}_{m} N_m(t),\\
      (L u)_m&=(j-m)(u_{m+1}-u_m)+(j+m)(u_{m-1}-u_m),\\
      K_s&=\exp(s L),\qquad
      \pi_m=2^{-2j}\binom{2j}{j+m}.
 \end{aligned}
$$
越界项的系数取零。$K_s$ 在 $s\ge0$ 是转移矩阵，可用 $2j$ 枚独立正负号以速率一翻转、数正号再减 $j$ 实现。每行和为一，$\pi$ 为可逆平稳概率。这里的转移矩阵只计算有限维表示。

定义正矩阵值测度
$$
 d\mathcal L_{mn}(t)=e^{-4jt}\langle C_m,(1-D_1)\,dE_{\log Z}(t) C_n\rangle.
$$
则有
$$
 \boxed{\begin{aligned}
      d\mathcal L&=dB-(L^*B+B L)\,dt,\\
      B(t+s)-K_s^*B(t)K_s
          &=\int_{(t,t+s]}K_{t+s-v}^*\,d\mathcal L(v)\,K_{t+s-v}
                           \ \ge0\qquad(s>0).
 \end{aligned}}                                                     \tag{1}
$$
对角元只有 $dN_m$，因为 $D_1$ 改变一行角。相邻元用[相邻行 (5)](../mirror/shift.md#反厄米性给出的精确配对)的一半，得到
$$
 d\mathcal L_{m+1,m}=-e^{-4jt}
        ((j+m+1)N_{m+1}+(j-m)N_m)\,dt .
$$
其余元为零。这证明首式。对 $K_{t+s-v}^*B(v)K_{t+s-v}$ 作 Stieltjes 分部得次式，保留跳点。也可由推进先把小上谱带送入稍大上谱带，再取系数向量的压缩，直接得不等号。这里另保留正差的精确积分。

## 两端的量

令 $\Pi=\operatorname{diag}\pi$，$\widetilde B(t)=\Pi B(t)^{-1}\Pi$。各 $N_m$ 正且在每一紧段有下盖。由 (1)，$B(t)^{1/2}K_s B(t+s)^{-1/2}$ 收缩。取其伴随，再用 $K_s^*\Pi=\Pi K_s$，得
$$
       \boxed{\qquad \widetilde B(t)\ge
                           K_s^*\widetilde B(t+s)K_s .\qquad}        \tag{2}
$$
因此
$$
       A(t)=e^{-4jt}\sum_m N_m(t)\quad\text{非降},\qquad
       B_*(t)=e^{4jt}\sum_m\pi_m^2/N_m(t)\quad\text{非升}.
                                                                    \tag{3}
$$
第一份的 Stieltjes 增量精确为 $\mathbf1^*d\mathcal L\,\mathbf1$。第二份酌情用逆矩阵，在连续部分其负增量为
$\pi^*B^{-1}(d\mathcal L)_{\rm cont} B^{-1}\pi$，因 $\pi^*L=0$。跳点的负增量为 $\pi^* (B(t-)^{-1}-B(t)^{-1})\pi$。特别设 $p_m=N_m/\sum_l N_l$，就有
$$
            A B_* -1=\sum_m \frac{(p_m-\pi_m)^2}{p_m}.
$$
两种单调方向相反，不能单凭 (3) 判定右端趋零。比较模型的角行系数平方本身含两份二项系数。

令 $s>0$，在 (1) 下取一枚初始行 $m$，或对 (2) 作同一操作。得到任意两时刻间的必要条件
$$
   \boxed{\begin{aligned}
       B_m(t)\sum_l K_s(m,l)^2/B_l(t+s)&\le1,\\
       \widetilde B_m(t+s)\sum_l K_s(m,l)^2/\widetilde B_l(t)&\le1.
   \end{aligned}}                                                    \tag{4}
$$
这里 $B_m$ 是第 $m$ 个对角元。第一行是收缩矩阵的行范数，第二行也可从同一个矩阵的列读出。

## 一次复角的端点比较

取 $a>0$，设
$$
       F(t,a)=\frac{e^{-4jt}}{\cosh^{4j}(a/2)}
                              \sum_{m=-j}^j e^{2ma}N_m(t).
$$
实变量 $a$ 相当于在有限角多项式中取纯虚角。定义
$\tanh(a_s/2)=e^{-2s}\tanh(a/2)$。则
$$
       F(t,a_s)\le F(t+s,a).
$$
确实 $u_m(a)=e^{ma}/\cosh^{2j}(a/2)$，由独立正负号公式 $K_s u(a)=u(a_s)$，代入 (1)。令 $a$ 趋于无穷，
$$
  \boxed{\qquad
    \frac{e^{-4jt}}{\cosh^{4j}(a_s^\circ/2)}
                   \sum_m e^{2m a_s^\circ} N_m(t)
      \le 2^{4j} e^{-4j(t+s)} N_j(t+s),\qquad
          a_s^\circ=\log\coth s .
         \qquad}                                                    \tag{5}
$$
换行号可得负端。对 $\widetilde B$ 将两个时刻对调亦成立。换言之，压全部角行的实指数矩只需在较大半径压一个最高角，所需倍率为 $\exp(s)$。例如若 $N_{\pm j}(t+s)$ 仅比分母 $((2j+1)(2j)!^2)^{-1}$ 乘 $e^{4j(t+s)}$ 多次指数因子，且对任意固定 $s>0$ 同样成立，则在 $t$ 处 $p(|m|\ge\epsilon j)$ 有严格指数小量。分母用[费用 (1)](../mirror/cost.md)的第零行及固定换元，分子用 (5) 后取充分小的 $a_s^\circ>0$，因为 $4\log\cosh(a/2)=O(a^2)$。

同样结论可用于[真正质量窗](../mirror/window.md)的所有相邻行，只要这些范数在所用半径为正。后者对固定非负非零质量窗，在固定紧段及充分高阶已给出所需两端量级。没有把此结论直接换成零质量。零质量时 (5) 的最高角上盖还是缺口。

[speed]: ../../20261211-ising-c4-02-entropy/front/velocity.md
