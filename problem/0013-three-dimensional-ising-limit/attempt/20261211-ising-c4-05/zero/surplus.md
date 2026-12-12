# 一枚真实远标之后仍有异常正倒根

ising-05 · Lacia。候选条件推论。采用[分离列上的一窗检验 (1)–(5)](aperture.md)、01 的[外窗谱位移 (1)][schur]与[扣单标的算子式 (1)][subtract]。工作在题定三维临界原格上。01 还提出用总位移与交错去掉最大负谱，以下写一个二维压缩的证明。最后传至实际磁切线。这里比较的是在一份既定角表上增添外窗的正根，不预设两种角表的和在首根前。

## 单个方向

在当前角 $u\ge0$、$F(u)<1$、$t=J(u)>0$ 处取任一非负非零外窗 $f$。写
$$
   m=|f|,\qquad h=D_fJ,\qquad d_f=D_f^2J/2,\qquad
         k=\Gamma_{ff}-d_f^2/h^2 .
$$
令 $e_j,c_j,\lambda_j$ 分别为以下三份整函数的正实零点的倒数，按降序含重数，补零，
$$
       M(zf),\qquad M(u+zf),\qquad H(u+zf),\qquad
                   H(w)=\ell(\sin\sigma(w)).
$$
$H=MJ$ 取整函数延拓。则有绝对常数 $C$，
$$
          \boxed{\quad
            k\le C\left(\sum_j\lambda_j^2+G_{ff}+(m/t)^2\right).
          \quad}                                                      \tag{1}
$$

用 [01 扣单标 (1)][subtract]，取有号倒根对角算子 $C_0$ 和向量 $w$ 使 $\|w\|^2=h$，$C_0-ww^*/t$ 的正谱就是 $\lambda_j$。按 $w$ 和它的正交补分块，
$$
 C_0=\begin{pmatrix}a& z^*\\z&B\end{pmatrix},
      \qquad a=d_f/h\ge0,\qquad
                  a^2+k=\Gamma_{ff},\quad k=2\|z\|^2+\|B\|_{\rm HS}^2 .
$$
按[谱位移][schur]，$C_0$ 的负部平方和至多 $\sum e_j^2\le G_{ff}/2$。因此 $B$ 的负部也有此界。$B$ 同时是 $C_0-ww^*/t$ 的压缩，故正部平方和至多 $\sum\lambda_j^2$。在纯虚角，按 [09 半正定比较 (4)][tube]，$\Gamma-G\succeq0$。以一枚远站和 $f$ 作 Cauchy，远站 $y$ 处的对角差是 $q_y^2$。除以 $G(0,y)$ 后送远得
$$
               0\le h-m\le t\sqrt{\Gamma_{ff}-G_{ff}}.
$$
故扣后第一格 $a-h/t\ge-\sqrt{k}-m/t$。$z\ne0$ 时，在 $w/\|w\|$ 和 $z/\|z\|$ 张成的平面上，取坐标 $(1/4,1)$ 作 Rayleigh 商，得
$$
         \tfrac12\|z\| \le
          \tfrac{17}{16}\lambda_1+
          \tfrac1{16}(\sqrt k+m/t)+\sqrt{G_{ff}/2}.
$$
$z=0$ 时亦真。代入 $\sqrt k\le\sqrt2\|z\|+\|B\|_{\rm HS}$，吸收右侧的 $\sqrt k$，得到 (1)。这里没有用 $h/t\le c_1$，也未将使二次式达到极小的标记强度当作 $1/t$。

## 分离列迫使的排名

在[一窗检验 (1)](aperture.md)的假设下，取该稿 (5) 的 $u=\tau v$ 和 $f=\mu\mathbf1_E$。记 $m=|f|$，$n$ 是所选格盒数。存在固定 $\zeta>0$，$N$ 充分大时，存在一个正排名 $j$ 使
$$
  \boxed{\begin{aligned}
    &\lambda_j\ge N^\zeta \max\{e_j,\,1/g_l\},\qquad
                          1\le j\le C n N^{-\zeta},\\
    &\sum_{\{r:\lambda_r\ge N^\zeta\max(e_r,1/g_l)\}}\lambda_r^2
                                  \ge c N^\eta m .
   \end{aligned}}                                                     \tag{2}
$$
$\eta$ 如[一窗检验 (2)](aperture.md)，$\zeta$ 可取严格小于 $\eta/2$ 的固定正数。这里 $l$ 为放大后的格盒半宽。$e_j$ 为零时只保留绝对下盖。由秩一交错，$c_j\ge\lambda_j$，因此同一排名也给出 $M(u+zf)$ 的下盖，但不保证为其第二枚或更晚的根。

由 (1) 和[一窗检验 (5)](aperture.md)，$\sum\lambda_j^2\gtrsim N^\eta m$。逐排名 $c_j\ge e_j$，且
$$
                  \sum_j(c_j-e_j)\le q_f\le C g_l m
$$
由[位移测度 (1)][schur]在正半轴的质量给出。因而记 $A=N^\zeta/g_l$，
$$
 \begin{aligned}
   \sum_{\lambda_j\le A}\lambda_j^2
       &\le\sum_j \min(c_j,A)^2
         \le\sum_j e_j^2+2 A q_f\lesssim (1+N^\zeta)m,\\
   \sum_{\lambda_j< N^\zeta e_j}\lambda_j^2
       &\le N^{2\zeta}\sum e_j^2\lesssim N^{2\zeta}m .
 \end{aligned}
$$
两份都可扣。其余排名总数至多
$$
         \#\{e_j\ge A/2\}+2q_f/A
                     \lesssim m g_l^2 N^{-\zeta}\le n N^{-\zeta}.
$$
大于 $A$ 的排名是前缀，故亦给所需排名上盖。取足够大 $N$，得 (2)。

## 实际切线上的量词

固定每个 $N$ 和一份实际磁切线 $X$，取 $R>0$，$s=R/(20N)$，$v$ 为非负有界体窗，$F_X(v)<1$，$T=J_X(v)>0$。若[分离列 (1)](aperture.md)在该切线上成立，允许把 $Tg_X(R)$ 的幂上限预取为 $N^{\epsilon_0/2}$，支撑与分离的几何不等式留固定小余量，则上述 (2) 仍成立，常数可改，$g_l$ 换成 $g_X(l)$，读数按真实场取。可选 $s/2\le l\le C R$，当 $N\to\infty$ 时 $l/R\to0$。$f$ 为这些放大盒中每盒总权 $1/g_X(l)^2$ 的体均匀密度乘一个取值于 $[0,1]$ 的可测函数。不会要求极限仍是指标。$H(w)=\mathcal L_X(\sin X(w))$，$u=\tau v$，$0<\tau\le1$。

证明只用固定试验的实现列。格距 $1/L$，磁乘子 $U_L$，$g_X(l)=\lim U_L g_{\lfloor Ll\rfloor}$。按 [01 点读数][slice]，格上的 $U_L q_i$ 一致传递到分离位置的连续密度，$J_{\rm lat}/U_L\to T$。因此用稍小的 $d$ 在原格取 (5)。以下只需传那一式中同窗的 $k$ 和后续量。把 $l_{\rm lat}$ 除以 $L$，将活动探针 $f_{\rm lat}$ 在每个格胞上摊成总量 $f_{\rm lat}(i)/U_L^2$。以这个探针施于磁场时，实际格角是 $f_{\rm lat}/U_L$。于是 $m,k,G_{ff}$ 都按 $U_L^2$ 除，$q_f,t$ 按 $U_L$ 除，$h$ 按 $U_L^2$ 除，$d_f$ 按 $U_L^3$ 除。归一后的 (5) 不改尺度。因 $m g_l^2\gtrsim N^\eta$，固定 $N$ 后的极限探针质量非零。

固定 $N$，子列上所有放大盒和剂量参数可取极限，密度有共同上盖并可取弱星极限 $f$。与 $f$ 的格胞积分之差所给测试在原格场上的二次均值趋零。确实近对角用二点可积上盖和共同有界密度，余下用[分离二点收敛][plane]及连续核按有限个张量积一致逼近。这些探针的固定复紧集指数矩、磁矩及乘上 $X(v)$ 的固定次数均可按 Wick 与 Hölder 传递。用[远标传递 (2)–(3)][charge]与[格胞传递](limit.md)可对相同探针取 $J$ 的两阶导数，分母在固定试验上有共同正下盖。故 (5) 的参数界成立，且 $t g_X(R)\gtrsim1$。对极限探针使用 [01 扣项][subtract]中无二次指数因子的延伸和同样的 (1)–(2) 即得。此处只先固定 $N$ 作上述操作，并未要求弱星逼近速率随 $N$ 一致。

因此要排除 (1) 所指的无源环异常，证明这些外探针上 $H(u+zf)$ 的正倒根平方和至多为 $mN^{o(1)}$ 已足够。亦可只在 (2) 的排名和绝对尺度范围内证明不存在上述异常放大。这仍是必要条件。目前没有证明这两种谱上盖中的任何一种，不能据此删去[外壁估计 (3)](drop.md)的初始项。

[schur]: ../../20261211-c4-01-dilation-order/rank/schur.md
[subtract]: ../../20261211-c4-01-dilation-order/rank/subtract.md
[tube]: ../../20261211-ising-c4-09/tube.md
[slice]: ../../20261211-c4-01-dilation-order/covariance/slice.md
[plane]: ../../20261211-tangent-uniqueness/scale/plane.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
