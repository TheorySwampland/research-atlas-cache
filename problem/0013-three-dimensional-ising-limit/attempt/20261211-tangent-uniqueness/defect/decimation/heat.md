# 一次热浴把梯度熵换成读数方差

同[梯度熵稿](entropy.md)的模型及候选输入。给 $N=|S|$，单层 $H$ 为任意递增实读数，令
$$
    T=\sum_{i\in S} E\Delta_i H,\qquad V=\operatorname{Var}H .
$$
当 $T>0$ 时，
$$
 \boxed{\quad
       \ell(H)\ge
       \frac{c\,T}{
          1+B+\sqrt{B K\log(2+N V/T^2)}} .
 \quad}                                                            \tag{1}
$$
$B$ 是非对角二点的最大行和，$K$ 是包含对角线的二点算子范数。这里没有梯度的先验上盖。与直接把 $\Delta_iH$ 估成 $H$ 的二阶量再求和相比，根号内省去一个对数 $N$。后文的两层应用正用到这一处。

## 有限边际上的热浴

原格先对 $S$ 之外取边际。对 $i\in S$，记 $P_i H=E[H\mid\sigma_{S\setminus\{i\}}]$，取
$$
               \mathscr L=\sum_i(P_i-I),\qquad H_t=e^{t\mathscr L}H .
$$
每个 $P_i$ 保持递增，由条件 FKG 即得。这些算子都是原边际上的正交投影。以下两项单调性方向相反，
$$
 \boxed{\quad
     \ell(H_t)\le\ell(H),\qquad
          E\Delta_i H_t\ge e^{-t}E\Delta_i H .
 \quad}                                                            \tag{2}
$$
第一项用 $L(s)=\lim_{|y|\to\infty}E[\sigma_y\mid\sigma_S=s]/G(0,y)$，由 FKG 和[磁投影](../../higher/signed.md)它递增，$\ell(J)=E[LJ]$。故
$$
   \frac{d}{dt}\ell(H_t)
      =-\sum_i E\left[
               \operatorname{Var}(\sigma_i\mid\sigma_{S\setminus\{i\}})
                      (\Delta_i L)(\Delta_i H_t)\right]\le0 .
$$

为证第二项，$j\ne i$ 时有逐图样比较
$$
                 \Delta_i P_j J\ \ge\ P_j\Delta_i J
                         \qquad(J\ \text{递增}).
$$
确实，给其余站后，左侧用到 $i$ 取正、负时的两份 $j$ 条件律，前者支配后者。把两份共同改用其中任何一份，只会降低左侧，所以右侧用当前图样中 $i$ 所取符号也成立。$\Delta_iP_iJ=0$。逐项取稳态均值，即得
$$
       \frac d{dt}E\Delta_i H_t\ge- E\Delta_i H_t .
$$
这是在 $S$ 的边际上操作，允许未观察的格站在给出一个观察站后发生变化。

## 时间一的梯度平方和

令 $D_i'=E\Delta_i H_1$，$T'=\sum_iD_i'$。由有限能量和自伴谱演算，
$$
 \sum_i E(\Delta_iH_1)^2
 \le C\langle H_1,-\mathscr L H_1\rangle
 \le C\sup_{\lambda\ge0}(\lambda e^{-2\lambda}) V\le C' V .
$$
所以 $T'\ge e^{-1}T$ 且 $T'\le C\sqrt{N V}$。对 $D_i'>0$，将梯度归一作密度，其熵 $h_i'$ 满足
$$
           h_i'\le\log\frac{E(\Delta_i H_1)^2}{(D_i')^2}.
$$
这是在倾斜律下对 $\log$ 用 Jensen。令 $a_i=D_i'/T'$，则
$$
 \begin{aligned}
 \sum_i a_i h_i'
  &\le 2\sum_i a_i\log\frac{\sqrt{E(\Delta_i H_1)^2}}{D_i'}\\
  &\le 2\log\frac{\sum_i\sqrt{E(\Delta_i H_1)^2}}{T'}
      \le \log\frac{C N V}{T^2}.
 \end{aligned}
$$
用[梯度熵 (6)](entropy.md)下盖 $\ell(H_1)$，由 (2) 即得 (1)。

## 任意递增函数的两层比较

取两份独立原格，$Z_i=\sigma_i+\tau_{ki}$，$F$ 是 $Z_S$ 上任意递增读数。记
$$
 H_X=E[F\mid\sigma],\quad H_Y=E[F\mid\tau],\quad
 V_X=\operatorname{Var}H_X,\quad
 \alpha=\ell(H_X),\quad\beta=\ell(H_Y),\quad
 A_k=\frac{e^{C B_k}-1}{C B_k}.
$$
$B_k$ 是 $kS$ 的非对角二点最大行和，$A_k$ 仍按[前缀稿 (1)](prefix.md)选常数，零处取一。则
$$
 \boxed{\quad
   \alpha\ge
   \frac{c\,\beta}
    {A_k\left(1+B+\sqrt{B K\log(2+N V_X A_k^2/\beta^2)}\right)}
               \qquad(\beta>0).
 \quad}                                                            \tag{3}
$$
事实上两层的平均单站半差总和 $T_X,T_Y$ 由[前缀稿 (4)](prefix.md)中的局部振幅双侧比较，$T_X\ge c T_Y\ge c\beta/A_k$。代入 (1) 即可。热浴只在 $H_X$ 上做一次，不声称变换后的读数还是两层和的函数。分母中 $V_X$ 可换成更大的 $\operatorname{Var}F$。

若对固定 $M<\infty$ 有 $B\le M$，则 $B_k\le C M$ 对全部整数 $k\ge1$ 成立。特别地，对任意 $\delta>0$，
$$
 \|F\|_2\le1,\qquad \beta\ge\delta\sqrt N
       \quad\Longrightarrow\quad \alpha\ge c(M,\delta)\sqrt N .   \tag{4}
$$
交换两层亦然。取半径 $R$ 内有 $N$ 站的正规稀疏阵列，$N g_R^2$ 落在固定正紧区间，互距至少 $c R/N^{1/3}$，则满足这个行和假设。固定 $k$ 后，(4) 排除在这样的阵列上有同一列递增函数满足 $\|F\|_2\le1$、$g_R\alpha\to0$ 且 $\liminf g_{kR}\beta>0$。原格[单根稿 (3)](../root.md)考虑的是整个宏观盒，盒内稠密观测或精度无界的稀疏观测都没有上述行和上盖。这里也没有声称每个极小的 $\beta$ 都得到同一比例的下盖。
