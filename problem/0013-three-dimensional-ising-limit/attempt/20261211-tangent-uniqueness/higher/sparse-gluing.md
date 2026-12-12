# 两种格宽之间的稀疏黏合只保留一个磁系数

取两张独立原三维临界最近邻零场自由格，物理格宽分别为 $1/R_1,1/R_2$。本页对 $R_1/R_2$ 没有上下界要求。用 $q(s)=G(se_1)$，由[全尺度平方泡界](bootstrap.md)及二点比较，存在一个固定 $p<3/2$ 使
$$
       c(u/v)^p\le q(v)/q(u)\le C u/v\qquad(1\le u\le v).           \tag{1}
$$
用[任意图样奇投影](signed.md)和[任意图样偶融合](../fk/fusion.md)。以下 $E$ 指两张原格的独立期望。

## 结果及适用范围

在物理单位立方的 $n^3=N$ 枚规则网格中心 $x_i$，第 $\ell$ 层取格盒 $U_{i\ell}=Q_{r_\ell}(\lfloor R_\ell x_i\rfloor)$。允许 $r_\ell\ge1$ 仅为几个格点。置
$$
    b=\max_\ell\frac{n r_\ell}{R_\ell},\qquad
    K=N\max_\ell\frac{q(R_\ell)}{q(r_\ell)} .
$$
取 $b$ 足够小。对第 $i$ 个接点，在两局部盒的完整自旋报告上任选非负函数 $D_i$，满足 $E D_i=1$，并在**两层同时翻号**下不变。可以对各自图样作任意硬约束。记
$$
    L_{i\ell}=\lim_{|y-o_{i\ell}|_\infty\to\infty}
       \frac{E[\sigma_y^{(\ell)}\mid\sigma_{U_{i\ell}}^{(\ell)}]}
            {G(o_{i\ell},y)},\qquad o_{i\ell}=\lfloor R_\ell x_i\rfloor,
    \qquad
    \lambda_i=E[D_i L_{i1}L_{i2}].
$$
另取 $D'_i$ 满足同样条件，记
$$
         \omega=\max_i\sqrt{q(r_1)q(r_2)}\,|\lambda_i-\lambda'_i|.
$$

读两层的任意非负外部报告 $F$，只要求其支撑与全部接点的物理距离至少固定 $a>0$，允许 $F=1$。存在只依赖 $a$ 和原格常数的 $\gamma,C>0$ 使
$$
 \boxed{\quad
  \left|E\left[F\prod_i D_i\right]-E\left[F\prod_i D'_i\right]\right|
       \le E F\,(\omega+b^\gamma)
           \sum_{k\ge1}\frac{k(C K)^k}{(k!)^{1-p/3}} .
 \quad}                                                            \tag{2}
$$
同一估计对实 $F$ 使用 $E|F|$。当所有 $\lambda_i\ge0$ 且 $K$ 有界时，受黏合概率律的配分分母下盖为 $1-o(1)$，见下文。若 $b,\omega\to0$，这些概率律的外部边际全变差也趋零。对于 $K$ 有界、$N\to\infty$，由 (1) 自动有 $b\lesssim_K n^{1-3/p}\to0$。

取 $D_i'\equiv1$ 时直接得到一个**热改动消失**结论。每个接点只要对任一层单独翻号也不变，或更一般地 $\lambda_i=0$，即使把整盒强制成某种模翻号图样，远处所有报告的相对概率仍为 $1+O_K(b^\gamma)$。在非负磁黏合上另加任意局部热改动，只要恢复相同的 $\lambda_i$ 和各自单接点配分，也有同样精度的比较。该结果控制以磁作用标定的稀疏改动，未比较任意密度的升降温。

## 单接点在给定外部两张报告后的误差

在每层以 $o_{i\ell}$ 为心取半径 $s_\ell\gg r_\ell$，条件于两盒外全部自旋。给定这一报告，两层局部自旋独立。各层的条件密度比由最近邻 Markov 性只需读取完整外壳。设
$$
      h_\ell=E[\sigma_{o_{i\ell}}^{(\ell)}\mid\text{该层外壳}],
      \qquad d_\ell=\sqrt{q(s_\ell)/q(r_\ell)},\qquad
      \tau=\max_\ell r_\ell/s_\ell.
$$
将每个内图样的条件密度比分成关于该内图样翻号的奇部和偶部。[奇投影 (1)](signed.md)给奇部为 $L_{i\ell}h_\ell+O(d_\ell\tau^\gamma)$，主项绝对值至多 $C d_\ell$。[偶融合 (1)](../fk/fusion.md)给偶部为 $1+O(d_\ell^2\tau^\gamma)$。$\gamma>0$ 取两页允许值的较小者。独立相乘并以 $D_i$ 积分，恰含一个奇部的交叉项全消失。由于密度误差是逐图样的，$D_i$ 的任意大峰值只花 $E D_i=1$。于是
$$
 \begin{aligned}
 E[D_i-1\mid\text{外部}]&=\lambda_i h_1 h_2
                         +O(\tau^\gamma(d_1^2+d_2^2)),\\
 |E[D_i-D'_i\mid\text{外部}]|
                        &\le C(\omega+\tau^\gamma)(d_1^2+d_2^2).
                                                                    \tag{3}
 \end{aligned}
$$
第一行主项至多 $C d_1 d_2$。这里热方向的消失使用了比 $d_\ell^2$ **多一个幂**的偶混合。

## 只按展开中出现的接点取缓冲

展开 $\prod_i[1+(D_i-1)]$。固定非空子集 $I$，$k=|I|$。对 $i\in I$ 定义
$$
    \rho_i=\min\big(\{1\}\cup
            \{|x_i-x_j|_\infty:j\in I,\ j\ne i\}\big),\qquad
    s_{i\ell}=\lfloor c_a R_\ell \rho_i\rfloor ,
$$
取 $c_a=\min(1,a)/16$。$\rho_i\ge 1/n$，故所有 $r_\ell/s_{i\ell}\le C_a b$。在每层这些缓冲盒两两不邻接，且与 $F$ 分离。条件于两层全部缓冲外的自旋，各接点独立，(3) 对每个接点仍成立。由 (1)
$$
                  d_{i\ell}^2\le C_a(K/N)\rho_i^{-p}.
$$
所以
$$
  \left| E F\left[\prod_{i\in I}(D_i-1)-\prod_{i\in I}(D'_i-1)\right]\right|
   \le E F\, k (\omega+b^\gamma)(C_aK/N)^k
                            \prod_{i\in I}\rho_i^{-p}.               \tag{4}
$$
左边的 $E$ 作用于 $F$ 和方括号的乘积。单独任一项也有去掉 $k(\omega+b^\gamma)$ 的上界。若不随 $I$ 重选缓冲，仅保留整个网格的最小间距，会在此处多付 $n^{kp}$。

## 最近邻距离乘积的求和

对 $1\le k\le N$，
$$
       \sum_{|I|=k}\prod_{i\in I}\rho_i^{-p}
                  \le \frac{(C N)^k}{(k!)^{1-p/3}} .                 \tag{5}
$$
下面给出离散证明。取 $k$ 个带标号的独立均匀网格点 $X_i$，先只计互异选取。令 $l=k^{-1/3}$，
$$
           K_l(x,y)=\mathbf1_{\{0<|x-y|_\infty<l\}}
                                     (l/|x-y|_\infty)^p .
$$
在互异选取上，$\rho_i^{-p}\le l^{-p}(1+\sum_{j\ne i}K_l(X_i,X_j))$。对右侧展开后可丢掉互异要求。均匀点 $Y$ 对每个 $x$ 有
$$
             E[K_l(x,Y)+K_l(x,Y)^2]\le C l^3=C/k,
$$
因为 $l\ge1/n$，逐二幂距离求和时 $2p<3$。

展开图每个标号有零或一枚出边，不含自环。每个弱连通分量为指向根的树，或指向唯一有向圈的若干棵树。设其标号数为 $m$。每去掉一个叶标号，条件期望至多 $C/k$。若剩一个圈，将其中一点用 Cauchy 和二阶行和积分掉，也至多 $C/k$，包括二元圈的重边。剩下是一条路径。因此每个给定分量费用至多 $(C/k)^{m-1}$。固定标号集上的出边选择至多 $m^m$，包括无出边。按标号集合分拆求和，$k$ 个因子括号乘积的期望至多
$$
         k!\,[z^k]\exp\!\left(\sum_{m\ge1}
                    \frac{m^m(C/k)^{m-1} z^m}{m!}\right).
$$
令 $z=c k$，$c>0$ 足够小，指数至多 $C' k$。由系数非负及 $k!\le k^k$，整个上界至多 $C''^k$。乘回 $l^{-pk}N^k/k!$，用 $k^k\le e^k k!$ 即得 (5)。将 (5) 代入 (4) 并求和，证明 (2)。

## 接线代表与配分下界

给定一层局部报告，$L_{i\ell}$ 的绝对值至多它在全正报告上的值 $M_\ell$，由自旋单调性。事实上
$$
                    c/\sqrt{q(r_\ell)}\le M_\ell\le C/\sqrt{q(r_\ell)} .
$$
上界见[奇投影](signed.md)。对盒中每个站 $z$，$E[L_{i\ell}\sigma_z]=1$，因为固定 $z$ 后 $G(z,y)/G(o_{i\ell},y)\to1$。把 $\sigma_z$ 换成全盒站均自旋，其二阶矩至多 $C q(r_\ell)$，由 Cauchy 得下界。

于是 $|\lambda_i|\le M_1M_2$。对非负 $\lambda_i$ 取 $t_i=\lambda_i/(M_1M_2)$，以概率 $t_i$ 令两层两盒全部站同号，另一种选择不加任何约束。准确地写
$$
                D'_i=1-t_i+t_i \mathbf1_{A_i}/\Pr(A_i)
$$
其中 $A_i$ 是上述跨层全同号事件。该权匹配 $\lambda_i$，且关于所有自旋的多项式展开具有非负系数，因为可固定一枚站点，逐个要求其它站与之同号。GKS 逐次给出 $E\prod_i D_i'\ge1$。由 (2)，$E\prod_i D_i\ge1-o(1)$ 于 $b\to0$ 且 $K$ 有界。任意固定符号的负 $\lambda_i$ 也可用两盒各自同号而跨层异号的代表来匹配，(2) 仍适用，此处的配分下界只对非负一侧使用。

若 $K$ 随网格变化，(2) 右侧的级数至多为 $\exp(C'(1+K)^{1/(1-p/3)})$。这由相邻项之比在 $k\ge C''(1+K)^{1/(1-p/3)}$ 时至多为 $1/2$、前段由 Stirling 估计得到。因此即使 $K\to\infty$，只要
$$
               (1+K)^{1/(1-p/3)}=o(\log[1/(\omega+b^\gamma)]),
$$
同一比较和配分下界仍然成立。该缓慢增长条件只描述本证明给出的误差范围。

## 可以对齐的两张格

令给定的 $R_1,R_2\to\infty$，取 $N=n^3\to\infty$ 充分慢，使 $N\max_\ell q(R_\ell)\to0$。对任一固定 $K_0>0$，在每张格上独立选取二幂 $r_\ell$ 使
$$
             q(R_\ell)/q(r_\ell)\asymp K_0/N .
$$
由固定倍径比较及 (1) 这总能做到，且 $b\to0$。由接线代表的系数下界，可以同时实现 $0\le\lambda_i\sqrt{q(R_1)q(R_2)}\le c K_0/N$ 的任意目标，常数 $c>0$ 一致。于是比较不同格宽所用的一次黏合无需求出磁振幅极限。$K_0$ 可先固定再送大，或按上节的速度慢慢增长。

这一步消去每个小接点内部的热扰动。多个接点之间的相互作用仍由两张原格共同决定，整层达到强黏合时的长程状态尚须控制。
