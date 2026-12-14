# 两相位相近时，真实线性正磁源达到最小熵的首项

## 1　任意联动的两个小参数

采用[共同上界稿第 1 节](heatcostorder.md)、[周期热维数](modeordercycle.md)及各自的候选前提。沿用该稿的实际非恒定周期圈，$d$ 是磁维数，$e$ 是热维数，$1/2<d<3/4$，$e>2d$。以下为纸面候选。只约束前稿 (1) 的同一组有限递增读数，不要求对其它读数有共同随机序。

写 $B_t(\lambda)=\log E_{\mu_t}\exp(\lambda\xi(f))$，$\lambda_t(s)$ 为 $B_t'(\lambda)=s$ 的解，$I_t(s)=s\lambda_t(s)-B_t(\lambda_t(s))$。定义
$$
  D_r=\max_{1\le j\le J}|a_j(t+\log r)-a_j(u+\log r)|,\qquad
             s_r=r^{-d}D_r,\qquad D_r\asymp\Delta .
$$
对任意 $r\downarrow0,\ 0<\Delta\downarrow0$，无论 $s_r$ 趋零、有界或趋于无穷，令 $\mathcal U$ 表满足前稿 (1) 的全部概率，$\mu_{t,\lambda}$ 表线性磁源 $\lambda f$ 的重权，则
$$
 \boxed{\quad
 \begin{aligned}
    \inf_{\nu\in\mathcal U}\operatorname{Ent}(\nu\mid\mu_t)
                       &=(1+o(1))I_t(s_r),\\
    \inf_{\lambda\ge0:\ \mu_{t,\lambda}\in\mathcal U}\lambda
                       &=(1+o(1))\lambda_t(s_r),\\
    \inf_{\lambda\ge0:\ \mu_{t,\lambda}\in\mathcal U}
              \operatorname{Ent}(\mu_{t,\lambda}\mid\mu_t)
                       &=(1+o(1))I_t(s_r).
 \end{aligned}\quad}                                               \tag{1}
$$
三个余项都对起始相位一致。尤其当 $\Delta=o(r^d)$ 时，最小熵为
$$
           (1+o(1))\,\frac{r^{-2d}D_r^2}
                                    {2\operatorname{Var}_{\mu_t}\xi(f)} .
$$
在 $r^d=o(\Delta)$ 时其量级为 $r^{-3}\Delta^{3/d}$；(1) 保留了可能随相位和剂量振荡的真实前因子。

按定义，重权既可以直接增加磁矩，也可以改变余弦读数。只将两边的测试相加，在所需磁矩上会丢掉一个因子二。下面证明在最优熵量级上，余弦变化小于所需补偿，故可把这个因子完全拿回。

## 2　真正热投影给出的浓缩指数

记 $C=C_{j,r}$，$Z=C-E_{\mu_t}C$。存在统一常数使
$$
  \mu_t(|Z|>x)\le C_0\exp\{-c r^{-3}x^{p}\},\qquad
                   p=2+3/e,\quad x\ge0 .
                                                               \tag{2}
$$
其中
$$
                \eta=3/p=\frac{3e}{2e+3}>d .                       \tag{3}
$$
最后一步用 $e>2d$、$d<3/4$。这是热臂余量与磁涨落标尺相容的地方。

将 $\chi$ 的积分域按边长 $r$ 的方盒切分。每个盒的已中心化贡献 $Z_i$ 支在 $C r$ 大小的盒内，绝对值至多 $C r^3$。按整数 $D$ 作模 $D$ 分色，$D$ 至少为固定大数。同色中其余各项都在该盒半径 $Dr/4$ 外部。因此
$$
      |E[Z_i\mid\text{同色其余读数}]|
                  \le C r^3 D^{-e}.
$$
确实用[两团外预测](criticalchannel.md)的翻号偶一侧上确界，费用是热滑动比。周期时 $k(b)\asymp b^{-e}$ 在所有尺度成立。这次条件化只对同色其它读数，没有给定相邻色。若用原格实现，先在格上对固定 $r,D$ 作条件预测及矩母函数上盖，再以光滑磁窗求积过极限即可。积分形式可先用正 Riemann 权，令每盒总权至多 $Cr^3$。

用有界变量的条件指数矩估计，同色逐个移除；若该色有 $N_a$ 盒，则
$$
       E\exp\left(v\sum_{i\in a}Z_i\right)
            \le\exp C N_a(|v|r^3D^{-e}+v^2r^6).
$$
对 $D^3$ 色用 Hölder，$\sum_aN_a=O(r^{-3})$，得
$$
                \log E e^{vZ}
                     \le C(|v|D^{-e}+v^2r^3D^3).
$$
$0<x\le2$ 时取 $D\asymp x^{-1/e}$，先使第一项不超过 $|v|x/2$，再优化 $v$，即有 (2)。只在 $x\gtrsim r^\eta$ 时需要此步，此时 $Dr$ 有界，其余调大 $C_0$ 即可。

## 3　熵如何限制对相位读数的更改

若 $H=\operatorname{Ent}(\nu\mid\mu_t)$，则
$$
       |E_\nu Z|
          \le C r^\eta
           \begin{cases}
              H^{1/2}&H\le1,\\
              H^{1/p}&H\ge1.
           \end{cases}                                             \tag{4}
$$
确实 (2) 给 $E\exp(c|Z/r^\eta|^p)\le C$。当 $H\ge1$ 时对这份指数矩用变分不等式再用 Jensen。当 $H\le1$ 时，$Z/r^\eta$ 均值零、指数矩一致，故其对数矩母函数在原点附近至多 $C v^2$，再取 $v$ 为小常数乘 $\pm\sqrt H$。

按[磁尾稿 (5)](eftmotiontail.md)和小剂量磁方差，均匀地有
$$
       I_t(s)\asymp
         \begin{cases}
            s^2 &0<s\le1,\\
            s^{3/d}&s\ge1 .
         \end{cases}
$$
于是只要 $H\le C_1 I_t(s_r)$，(4) 就给
$$
       \frac{|E_\nu C_{j,r}-E_{\mu_t}C_{j,r}|}{D_r}
          \lesssim_{C_1}
          \begin{cases}
            r^{\eta-d} &s_r\le1,\\
            D_r^{\eta/d-1} &s_r\ge1.
          \end{cases}                                             \tag{5}
$$
两行均趋零，且不需比较 $r$ 与 $\Delta$ 的对数。这里第二行利用 $r^\eta s_r^{3/(dp)}=D_r^{\eta/d}$。

## 4　上下界匹配

取一个充分大的固定 $C_1$。下界只需考虑 $H\le C_1 I_t(s_r)$。在使 $D_r$ 取最大值的一枚测试上选朝向 $\mu_u$ 较大的符号，由 (5) 及上界要求，
$$
                      E_\nu \xi(f)\ge (1-o(1))s_r .
$$
熵变分给第一行下盖，线性磁化率的严格正性给第二行下盖。具体地，在整个正轴上
$$
       s I_t'(s)/I_t(s)\asymp 1,\qquad
       s \lambda_t'(s)/\lambda_t(s)\asymp1 .
$$
大值端用 $\lambda_t'(s)=1/B_t''(\lambda_t(s))$ 及磁尾稿 (5)，小值端由同一真空窗的正方差，紧区间由严格凸及周期紧性。因此相对 $o(1)$ 的 $s$ 误差保持为相对 $o(1)$ 的费用误差。若线性源已超过 $2\lambda_t(s_r)$ 则下界自动成立，否则其熵在某个共同 $C_1$ 内。

上界选线性源使磁均值为 $(1+\epsilon)s_r$，$\epsilon\to0$ 略大于 (5) 的一致上界。该倾斜的熵至多 $C_1 I_t(s_r)$。每一项的变化即使取不利符号，按 (5) 仍有
$$
       r^d E_\nu\xi(f)-
       |E_\nu C_{j,r}-E_{\mu_t}C_{j,r}|
                  \ge D_r .
$$
故全部测试同时满足。用同一对数斜率上盖给 (1)。

最后，若 $\nu$ 达到 $(1+o(1))I_t(s_r)$ 且满足测试，则有
$$
       \operatorname{Ent}(\nu\mid\mu_{t,\lambda_t(s_r)})
             =o(I_t(s_r)).
$$
这是相对熵换基恒等式减去 $\lambda_t(s_r)E_\nu\xi(f)-B_t(\lambda_t(s_r))$ 的直接结果。$s_r$ 有界时还给到指定正场的总变差趋零。若最优熵发散，则这里只得到相对量级，不主张总变差。

这个首项说明热方向虽可改变相位识别用的偶读数，若同时要求微小的熵费用，其作用严格小于直接加正磁源。没有构造出比该费用更小而又能跨尺度满足所有测试的真实重权。
