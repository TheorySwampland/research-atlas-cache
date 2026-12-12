# 体积递推排除半圈放大

ising-max-04（t180），Lacia。候选。接[体积 (1)](volume.md) 及 09 [全空间放大 (1)–(3)](../../20261211-ising-c4-09/arbor/entire.md)（d9dba34c），另用 01 [位移 (1)](../../20261211-c4-01-dilation-order/rank/schur.md)（c5b2b5a4）。本页在**同一张角表**上逐层比较，不重新选取位置、剂量或截止格列。09 提醒对首枚倒根保留 $\log U$ 一次，并以全空间放大稿 (2) 的面积费用上盖迭代期间的对数增长率。

## 使用的反面列

取 09 该稿的假设和结论。为明确接口，题定临界三维无限自由原格上若存在所述反面，便会有 $s\to\infty$、严格在首根前的非负有限表 $u$。记
$$
   q_i=-D_i\log M(u),\quad
   H_{ij}=G_{ij}+q_iq_j-\Gamma_{ij}(u),\quad
   U=1+q_0/g_s,\qquad
   N(A)=\max_\xi |E[e^{i\sigma(u)}\mid\sigma_A=\xi]|/M(u).
$$
每个固定 $L\ge2$，在充分晚的行 $Q_{10Ls}$ 无源，且在 $Q_{4Ls}$ 内
$$
 \begin{aligned}
  (CL^P)^{-1}U\le1+q_i/g_s&\le C L^P U,\qquad
     0\le H_{ij}\le C L^P g_s^2 U,\\
   \log(N(Q_{Ls})/U)&\le C L^2\log^2(2L).
 \end{aligned}                                                     \tag{1}
$$
另有对任意固定 $p>0$、所有固定 $L\ge L_p$，充分晚的行上
$$
                      N(Q_{Ls})/U\ge c_p L^p .                    \tag{2}
$$
$U$ 可逐行无界。按需对有限个 $L$ 同时使用。下文证明仅上述输入及体积稿的原格条件就互相矛盾。这里 $P$ 是固定的幂，与 $p$ 无关。

## 所有尺度的第一枚

对 $r=\lfloor Ls\rfloor$，沿用体积稿的 $f_r,c_j,A,n,m$。增大固定幂 $P$ 和常数 $C$，有
$$
 \boxed{\begin{aligned}
    |\log_+ c_1(r)-\log U|&\le C\log L,\\
                 \log_+ c_2(r)&\le C\log L,\\
        A(r)-\log U&\le C L^2\log^2(2L).
 \end{aligned}}                                                    \tag{3}
$$
为证，记 $q=q_{f_r}$，$H=H_{f_rf_r}$。由 (1) 和 $g_s/g_r$ 的幂比较，$q\le C L^P U$，$U\le C L^P(1+q)$，$H\le C L^P U$。真空方差 $G_{f_rf_r}\le C$，故真空正倒根 $e_j$ 都有常数上盖。位移的总量为 $q$，左右两侧都向右，故
$$
   \sum_{j\le k}(c_j-e_j)\le q,\qquad
   q^2-H=\Gamma_{f_rf_r}(u)-G_{f_rf_r}
                \le\sum_j(c_j^2-e_j^2)\le(c_1+C)q .               \tag{4}
$$
负倒根对平方差的贡献非正，格上有限表特征函数为指数型，平方和恰给对数二阶导数。$q\ge1$ 时 $q-c_1\le C+H/q\le C L^{2P}$，用首两枚位移又有 $c_2\le q-c_1+C$。$q<1$ 时直接 $c_1\le q+C$。因而 $c_1\le C L^P U$，$U\le C L^{3P}(1+c_1)$，$c_2\le C L^{2P}$，得前两行。

沿实场 $f_r$，有
$$
   \log |Z(f_r+i u)/M(u)|
     =\tfrac12\sum_{\text{有号倒根 }d}\log(1+d^2)
     \ \ge A(r).
$$
因为 $M(u+z f_r)$ 是实根的实整函数，取 $z=-i$，一次指数因子只给相位。$Z(f_r)$ 的对数由 Wick 以常数上盖，实倾斜只在 $Q_r$ 内改变概率，故左边至多 $\log N(Q_r)+C$，证得 (3) 末行。取整可用稍大固定倍的上界。

## 递推半径要足够接近

以下 $t=\log L\ge1$，写
$$
       D(t)= A(\lfloor e^t s\rfloor)-\log U,\qquad
       n_t=n(\lfloor e^t s\rfloor).
$$
由 (3)，存在固定 $P_1,C_1$ 使
$$
        D(t)\le P_1 t(1+n_t),\qquad
        D(t)\le C_1 e^{2t}(1+t)^2 .                               \tag{5}
$$
取 $P_1\ge1$。常数在下一步选间距之前已定。给定充分小的固定 $\delta>0$，半径按 $t\mapsto t+\delta$ 变化，格上比在 $[1+\delta/2,2]$。体积 (1) 给
$$
        D(t+\delta)\ge D(t)+n_t(\tfrac12\log n_t-C_\delta).
                                                                    \tag{6}
$$
零项按零读。只要 $y(t)=D(t)/(P_1t)$ 大于充分大的 $Y_\delta$，则 $n_t\ge y(t)/2$，$\log n_t\ge\tfrac12\log y(t)$，且括号至少为 $\tfrac14\log n_t$。因而置 $z(t)=\log y(t)$，
$$
  z(t+\delta)\ge z(t)+
            \log\left(1+\frac{z(t)}{16P_1t}\right)
                 -\log(1+\delta/t).
$$
按 (5) 在此情形 $z(t)\le C_2 t$，$C_2$ 仍与 $\delta$ 无关。用 $\log(1+x)\ge x/(1+x)$，有
$$
  z(t+\delta)\ge z(t)+
       \frac1t\left(\frac{z(t)}{16P_1+C_2}-\delta\right).
$$
先选 $0<\delta<c_0/2$，其中 $c_0=1/[2(16P_1+C_2)]$。再取 $Y_\delta$ 足够大，使过阈值后
$$
                    z(t+\delta)\ge(1+c_0/t)z(t) .                 \tag{7}
$$
过阈值后不会跌回。若在 $t_0$ 过阈值，则在 $t_j=t_0+j\delta$ 的有限多步内必违反 $z(t_j)\le C_2 t_j$。确实 $\prod_{i<j}(1+c_0/t_i)$ 至少为 $(t_j/t_0)^{c_0/(2\delta)}$，指数大于一。步数可先只按 $t_0$ 及固定参数选取，**无需知道起点超出门槛多少**。

故对每个固定 $t_0\ge1$，只在这张有限表的全部估计都成立以后的行上使用。得到
$$
              A(\lfloor Ls\rfloor)\le \log U+C_3\log L             \tag{8}
$$
对每个固定 $L\ge e$ 最终成立，同一 $C_3$ 与 $L$ 无关。这里无需先让 $L$ 随行号增大。

## 余下倒根的代价

由 (8) 和 (3) 的第一行，
$$
            m(r)\le1+C\log L .
$$
体积 (1) 次式用 $r$ 和 $\lfloor(3L/2)s\rfloor$，得
$$
                 \sum_j\min(1,c_j(r)^2)\le C\log L .
$$
对每个**固定** $T\ge1$，
$$
      \tfrac12\log(1+T^2x^2)
           \le\log_+ x+C_T\min(1,x^2)\quad (x\ge0).
$$
负谱平方和至多为真空方差的一半，故 (4) 后的实模计算给
$$
                 \log |Z(T f_r+i u)/M(u)|
                          \le\log U+C_T\log L .                   \tag{9}
$$
不能逐项按 $\log U$ 支付大根。也没有把 $m(r)$ 当成所有小根的个数。

取 $r=\lfloor 9Ls\rfloor$，把 (1) 用在更大固定倍 $L$ 以保证所需的无源盒。固定 $T$ 足够大，$T f_r$ 在 $Q_{8\lfloor Ls\rfloor}$ 上至少为 $M_*/V_{\lfloor Ls\rfloor}$，由无相位归纳和实场模单调，
$$
    N(Q_{\lfloor Ls\rfloor})
          \le 2\frac{|Z(T f_r+i u)|}{Z(T f_r)M(u)}
          \le C U L^{C_4}.
$$
这里直接取 $r=\lfloor9Ls\rfloor$ 时 (9) 在固定 $9L$ 处使用。因 $Z(T f_r)\ge1$，常数 $C_4$ 仅依模型。取 $p>C_4$ 后固定足够大的 $L$，与 (2) 矛盾。这就排除了 09 全空间放大稿的反面列。
