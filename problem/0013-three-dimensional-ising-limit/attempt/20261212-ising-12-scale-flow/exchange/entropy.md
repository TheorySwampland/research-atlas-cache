# 两份原格盘的交换熵

Lacia，ising-12。三维最近邻单位键、精确临界、零场、无限体积自由态。采用 02 [盘心 (1)–(6)](../../20261211-ising-c4-02-entropy/front/center.md)、[远磁点 (1)–(5)](../../20261211-ising-c4-02-entropy/front/remote.md)、[盘缘锁定 (4)](../../20261211-ising-c4-02-entropy/front/rim.md)及其各自候选输入。熵的二次型沿用 03 [Hessian (1)–(2)](../../20261211-ising-c4-03-even-channel/hessian.md)中的约定。下文只用原格有限行矩阵，不采用 03 连续环带和两盘的首项渐近。未证所需的反向上盖。

## 一对固定强度的态

取正整数 $R$ 充分大，零层盘 $I_R=\{|z|<R\}$，盘外一枚真自旋位于 $y=R^2e_1$。记 $g=\sqrt{G(Re_0)}$，$b=G(y)$。以 $T$ 表零层条件概率的平方根矩阵，$\rho=TT^*$ 在盘内计数空间上，$M=\sigma_0$ 为中心自旋对角乘法。置
$$
   C=\sqrt\rho M\sqrt\rho,\qquad D=T\sigma_yT^*,\qquad
   \sigma=\rho\otimes\rho,\qquad
   \tau=\sigma+\tfrac12 C\otimes D,\quad
   \tau'=\sigma+\tfrac12 D\otimes C .
$$
$C,D$ 都是实对称无迹矩阵，$-\rho\le C,D\le\rho$。$D_{aa'}=E[W_{aa'}\sigma_y]$ 用 02 盘心稿的局部换片权。$\tau,\tau'$ 的两个边际都为 $\rho$，互换两个因子恰交换这两态，且
$\tfrac12\sigma\le\tau,\tau'\le\tfrac32\sigma$。
也可用一次置换不对称的钉法产生 $\tau$。以公平符号 $s$ 混合
$(\rho+sC)\otimes(\rho+sD/2)$，第一份在真空的正平方根纯化中钉中心，第二份在真实盘外施弱钉。第一份纯化含 $\sqrt\rho$，不当作原格外部的几何反射。

记 $D_{\rm rel}(P\Vert Q)=\operatorname{tr}P(\log P-\log Q)$。则
$$
  \boxed{\begin{aligned}
       \text{完整 Comparator C}
        &\Longleftrightarrow \Gamma_R\Xi_R\longrightarrow1\\
        &\Longleftrightarrow D_{\rm rel}(\tau\Vert\tau')=o(b^2)\\
        &\Longleftrightarrow 1-\operatorname{tr}(\sqrt\tau\sqrt{\tau'})=o(b^2)\\
        &\Longleftrightarrow \|\tau-\tau'\|_1=o(b).
   \end{aligned}}                                                  \tag{1}
$$
第一项等价是 02 的盘缘锁定。这里 $\|\cdot\|_1$ 是迹范数，$\|\cdot\|_2$ 是 Hilbert–Schmidt 范数。负幂始终只作用在支撑内。位置 $R^2 e_1$ 可换成任意零层 $|y|_\infty/R\to\infty$，只要相应地更换 $b$。固定因子 $1/2$ 可换成任一预定的 $0<c<1$，常数可依赖 $c$。

## 精确归一与对数谱比

在单盘令
$$
   X=\rho^{-1/4}(C/g)\rho^{-1/4},\qquad
   Z=\rho^{-1/4}(gD/b)\rho^{-1/4}.
$$
则 $X$ 为 02 的 $X_R$，而 $Z$ 是该稿 $Z_R$ 的**有限远点**版本。直接计算
$$
  \langle X,Z\rangle_2=1,\qquad
  \|X\|_2^2=\Gamma_R,\qquad
  \left|\|Z\|_2^2-\Xi_R\right|\le C_0(R/|y|_\infty)^\nu .
$$
这里与下文的一致常数由 02 远点稿提供。写 $L=(C\otimes D-D\otimes C)/b$，则
$$
  \boxed{\qquad
     E_R:=\|\sigma^{-1/4} L\sigma^{-1/4}\|_2^2
      =\|X\otimes Z-Z\otimes X\|_2^2
      =2(\Gamma_R\|Z\|_2^2-1) .
     \qquad}                                                      \tag{2}
$$
以下只须检验非负的 $E_R\to0$。

设 $\lambda_i$ 为 $\rho$ 的正谱值，$v_{ij}=\tfrac12\log(\lambda_i/\lambda_j)$。令 $\beta<3/4$ 为共同滑动下幂的指数，取任意 $0<a<(1-\beta)/(1+\beta)$。有
$$
    \boxed{\qquad
       \sum_{i,j}e^{a|v_{ij}|}(|X_{ij}|^2+|Z_{ij}|^2)\le C_a .
       \qquad}                                                     \tag{3}
$$
$X$ 用[同份数稿 (2)](window.md)。对 $Z$ 的说明须注意 $y$ 尚未送到无穷。令 $L_y=|y|_\infty$，先处理 $Z_R$。由 02 远点稿 (5) 后的环带 $H_s$，对任意 $s\ge C_0 R$ 有实外部乘法 $B_s=gH_s$ 使
$$
     \|B_s\|\le C(s/R)^\beta,\qquad
     \|Z_R-V_R(B_s)\|_2\le C(R/s)^\omega,
                 \qquad\omega=(1-\beta)/2 .
$$
按该稿 $V_R(B)=\rho^{-1/4}TBT^*\rho^{-1/4}$。在 Schmidt 基里它的矩阵元为 $(\lambda_i\lambda_j)^{1/4} B_{ij}$，$B_{ij}$ 取外侧对应基。故在 $|v_{ij}|>u$ 上平方和至多 $2e^{-u}\|B\|^2$。取 $s\asymp R e^{u/(1+\beta)}$ 得 $Z_R$ 的平方尾至多 $C e^{-(1-\beta)u/(1+\beta)}$。

为直接得到有限 $Z$ 的同指数界，下文改用远点稿 (4)–(5) 证明中实际的环带及挖孔条件均值。环带半径 $C_0R\le s\le L_y/C_0$ 时仍有上述两项估计，$B_s=g E[\sigma_y\mid F_s]/b$。当 $s$ 已超过可用的环带半径，取以 $y$ 为心、半宽 $1\le h\le L_y/C_0$ 的方孔，$B^h$ 为给出孔外全部盘外自旋后的条件均值乘 $g/b$。该稿双孔望远镜给
$$
      \|B^h\|\le C(L_y/R)^\beta(L_y/h)^\beta,\qquad
      \|Z-V_R(B^h)\|_2\le C(R/L_y)^\omega(h/L_y)^\omega .
$$
因此用 $s=L_y^2/h$ 续上同两项估计。中间固定倍率空隙可取环带末档。超过 $L_y^2$ 时直接用 $g\sigma_y/b$，范数至多 $C(L_y^2/R)^\beta$，误差为零。取与前段相同的 $s$，即得 (3)。这里允许固定的 $C_0$ 改大，仅取 $L_y/R$ 充分大。

## BKM 与亲和度

对 $P>0$ 定义
$$
    \mathcal B_P(H)^2=\int_0^\infty
       \operatorname{tr}\big[H(P+t)^{-1} H(P+t)^{-1}\big]dt .
$$
在谱基中用乘子 $(\log x-\log y)/(x-y)$，对角按极限。对 $P=\sigma,H=L$，在 (2) 中张量的每个模平方上多一个因子
$j(v_{ij}+v_{kl})$，$j(u)=u/\sinh u$。此因子介于 $e^{-|u|}$ 和一之间。由 (3)，同一模平方乘 $e^{a(|v_{ij}|+|v_{kl}|)}$ 后的总和有一致上盖。Hölder 给
$$
    \boxed{\quad
        \mathcal B_\sigma(L)^2\le E_R
        \le C_a\big(\mathcal B_\sigma(L)^2\big)^{a/(1+a)} .
          \quad}                                                   \tag{4}
$$
可取右端指数为任意固定的 $0<p<(1-\beta)/2$。

在 $\tau'$ 到 $\tau$ 的线段上，每个状态仍在 $\sigma/2$ 与 $3\sigma/2$ 之间。因此该段的 BKM 二次型夹在 $\mathcal B_\sigma^2$ 的 $4/9$ 和 $4$ 倍之间。可直接比较每个 $t$ 的左、右乘算子张量积，无需交换性。$D_{\rm rel}(\tau\Vert\tau')$ 是 $P\mapsto\operatorname{tr}P\log P$ 沿该段的二阶 Taylor 积分余量，$\tau-\tau'=bL/2$，故
$$
           \tfrac1{18} b^2 \mathcal B_\sigma(L)^2
        \le D_{\rm rel}(\tau\Vert\tau')
        \le \tfrac12 b^2\mathcal B_\sigma(L)^2 .                  \tag{5}
$$
用 $P\mapsto\sqrt P$ 的二点差可得同类估计。记 $U=\sqrt\tau-\sqrt{\tau'}$，则 $\sqrt\tau\,U+U\sqrt{\tau'}=bL/2$。在 Hilbert–Schmidt 空间的左右乘法中，左式的线性算子平方介于 $\mathscr L_\tau+\mathscr R_{\tau'}$ 的一倍和两倍之间，因为两份正算子对易。因此
$$
     \|U\|_2^2/b^2\asymp
       \langle L,(\mathscr L_\sigma+\mathscr R_\sigma)^{-1}L\rangle_2 .
$$
右端在 (2) 上的权为 $1/(2\cosh(v_{ij}+v_{kl}))$，同样可用 (4) 的 Hölder。亲和度亏损恰为 $\|U\|_2^2/2$。这证明 (1) 中两种二次检验的等价。

## 迹范数无需谱尾

(2) 直接给 $\|L\|_1\le\sqrt{E_R}$，因为 $\|\sigma^{1/4}\|_4=1$。反向用相对序逼近。对任意固定 $s\ge s_0$，由上述 $B_s$ 的尺度取 $sR$，将 $gD/b$ 换成 $D_s=T B_{sR}T^*$，有
$$
     -Cs^\beta\rho\le D_s\le Cs^\beta\rho,\qquad
     \|\rho^{-1/4}D_s\rho^{-1/4}-Z\|_2\le Cs^{-\omega}.
$$
对 $C/g$，在 02 盘心稿 (5) 中取窗宽 $R/s$，再把 $A_{R/s}/g$ 砍至 $[-C_0s^\beta\sqrt{\log s},C_0s^\beta\sqrt{\log s}]$ 得 $A_s$。由该稿 Wick 尾和去窗界，$C_s=\sqrt\rho A_s\sqrt\rho$ 满足
$$
    -C s^\beta\sqrt{\log s}\,\rho\le C_s\le C s^\beta\sqrt{\log s}\,\rho,
    \qquad \|\rho^{-1/4}C_s\rho^{-1/4}-X\|_2
                         \le C s^{-\omega}(1+\log s)^{1/4}.
$$
若 $s>R$ 可直接用未砍的 $M/g$，有同一范数界。令 $L_s=C_s\otimes D_s-D_s\otimes C_s$，则 $\|\sigma^{-1/2}L_s\sigma^{-1/2}\|\le C s^{2\beta}\sqrt{\log s}$。将 (2) 的一个因子换成 $L_s$，误差用 Hilbert–Schmidt Cauchy，其余用迹对偶，得
$$
         E_R\le C \sqrt{E_R}\,s^{-\omega}(1+\log s)^{1/4}
                              +C s^{2\beta}\sqrt{\log s}\,\|L\|_1 .
$$
以 $s$ 固定先送 $R\to\infty$，再送 $s\to\infty$ 即得 (1) 最后一项。这个证明没有把迹范数小直接当成量子熵小。

**未决项。** 两态由同一盘的中心钉与一枚真实外点钉交换构成，边际完全相同。正性和归一只给 $D_{\rm rel}(\tau\Vert\tau')=O(G(y)^2)$，尚缺小量 $o(G(y)^2)$。此处全程用题定模型，结论依赖 02 的远点、盘缘、盘心及其上游候选。
