# 交换两次差分后的原格同翻下盖

ising-06 内部 selection，Lacia，2026-12-12 UTC。原格条件证明，针对 t16v [微分同翻对偶 (1)][decision] 的全部互补单调读数。只用 01 [两源路径 (1)–(5)][path]、有限能量、无场四点 Wick 上盖、任意实场的二点比较与 t16v [远端磁荷][charge]。不需要[反向熵](entropy.md)的接线或任何固定次数假设。对任意匹配表有依赖**加权平均行和**的倒数下盖，并可选择依赖两步行和的立方根倒数下盖。另有保留两份有号测度差的恒等式。尚未控制历史很长时的测度差。

## 结论

每层在题定原格上任选非空有限表，层内站位互异，两层独立，按相同标号配对。可直接读真站，也可如[三值和表](ternary.md)在每层放强度 $\theta_a\in(0,1]$ 的独立二值叶，真站取一。用 $X,Y$ 指实际读出的符号，$\ell_X,\ell_Y$ 是原站远端磁荷，先对另一层及叶噪声取平均。对 $w_i>0,\ \sum_i w_i=1$，令 $l(z)=\sum_i w_i z_i$。取 $g,l-g$ 在全部三值向量上逐坐标非减，写

$$
         J_g=\theta_X^{-1}\ell_X(g(X+Y))
                  +\theta_Y^{-1}\ell_Y((l-g)(X+Y)).
$$

在每层分别定义下列非负数，暂省去层标。$G_{ij}$ 表原站间的无场二点。

$$
       R_j=\theta^2\sum_{i\ne j}G_{ji},\qquad
       K_j=\theta^4\sum_{i\ne j}G_{ji}\sum_{k\ne j}G_{ik}.
$$

第二式内含 $k=i$。令 $R=\sum_{a=X,Y}\sum_j w_j R_{a,j}$，$K$ 同理。则

$$
 \boxed{\begin{aligned}
   \tfrac12 &\le J_g+C\min\{ R^{1/2}J_g^{1/2},K^{1/4}J_g^{3/4}\},\\
   \inf_g J_g &\ge c\max\{(1+R)^{-1},(1+K)^{-1/3}\}.
 \end{aligned}}                                                     \tag{1}
$$

尤其两层的 $R_j\le M$ 时，有 $K\le2M(1+M)$，故第二项给 $c(1+M)^{-2/3}$。另有小量版本

$$
 \boxed{\quad
       \inf_g J_g\ge 1-C\sqrt R .
 \quad}                                                            \tag{2}
$$

这些是任意匹配上的原站微分估计。t16v [临界数字表 (1)][critical] 处理特定几何的体窗费用，那里能在增大的行和下保留正比例。这里几何限制较少，但下盖仍容许费用随行和增长趋零。没有加强该稿的数字表结论。

## 标记律的有号差

先在一层工作。符号函数的差分记为 $\partial_i f=(f^{i,+}-f^{i,-})/2$。在实立方上取逐坐标一次延拓。记 $\mu$ 为普通读数律，$\eta_j$ 为把远端 $o$ 和第 $j$ 站相连的 01 [路径稿 (1)][path]归一概率的局部极限。以下 $A,B$ 为其两张表，路径上的 $A_x=B_x=t_x$ 是共同区间值。实际读出的标记符号 $U$ 在给定 $A$ 后独立取条件均值 $\theta A_i$。写 $\mu^j$ 为 $U$ 的律，$E_j$ 记标记内全部期望。

有限宿主先自由耗尽再送远站。每次取有限多站所需的标记、积分和耦合一起抽子列。所有在给定完整路径下的条件计算在有限图上先做，再把最终上盖传到两个极限。固定 $i,j$ 时 $G_{\rm fin}(o,i)/G_{\rm fin}(o,j)$ 在两步极限中趋于一。于是

$$
 \begin{aligned}
    \theta^{-1}\ell(f)&=\sum_j E_j \partial_j f(U),\\
       E_\mu f-E_i f(U)&=\theta\sum_j E_j[B_i\partial_j f(U)] .
 \end{aligned}                                                      \tag{3}
$$

第一式用路径稿 (3) 对第二函数取一，第二式对第二函数取 $B_i$。第一函数均取 $f(\theta A)$，独立取整保持各多重一次式的值。磁荷按原站单位，故第一式左侧要除以 $\theta$。

第二式还说明 $\mu^i$ 在超模序下被 $\mu$ 上盖。若 $f$ 的各异位混合差都非负，则每一 $\partial_j f$ 对其余位递增。固定路径后，$A,B$ 联合为翻号对称的铁磁测度，路径位有对称单站先验，余位取普通二值。正关联可由有限网格近似及 FKG 得到。故每一 $E_j[B_i\partial_j f(U)]\ge0$。这项结论对所有超模函数成立，并不要求其幂系数非负。

## 换成同根的梯度

令 $f$ 为任一普通符号函数，$h_i=\partial_i f/w_i$。另层可独立给出后先固定。对 (3) 第二式逐个放入 $h_i$，乘 $w_i$ 相加。因为

$$
       w_i\partial_j h_i=w_j\partial_i h_j,\qquad
       \partial_i h_i=0,
$$

立刻有

$$
       \boxed{\quad
       \sum_i w_i E_\mu h_i
            =\sum_j w_j\left(E_j h_j(U)
                    +\theta\sum_{i\ne j}E_j[B_i\partial_i h_j(U)]\right).
       \quad}                                                       \tag{4}
$$

关键是右端两个读数都在相同的 $j$ 标记下，且都是 $h_j$ 或其差分。若允许一组互不相容的局部决策代替真正的梯度，交换就没有根据。

对每个 $j$ 可构造一个与 $h_j$ 无关的中心化变量 $T_j$，使对任意只读 $U_{-j}$ 的实函数 $h$，

$$
 \boxed{\begin{aligned}
       E_j[T_jh]&=\theta\sum_{i\ne j} E_j[B_i\partial_i h(U)],\\
       E_j T_j^2&\le C R_j,\qquad E_j T_j^4\le C K_j.
 \end{aligned}}                                                     \tag{5}
$$

以下两节给出证明。可以将 $T_j$ 取为 $U_{-j}$ 的函数，作条件期望即可。

## 在路径内外分别作条件积分

仍在有限宿主上，以 $L$ 记路径及其访问数，写 $m_i=E[B_i\mid L,t]$。给定这些资料后，$A,B$ 在路径以外是两份独立同律的有号场 Ising。按路径内外和格点奇偶将 $i\ne j$ 分为四组。各组可以分别构造一枚 $T$，最后相加。

* 路径外的一种奇偶色。给定 $L,t$，再给出第一张表的另一色全部自旋及本组以外的读数。组内所读符号彼此独立，条件均值为 $b_i$，有 $|b_i|\le1-c_0$。第二张表不必给出，组内系数 $B_i$ 可先换为 $d_i=m_i$。这是因为两张表在路径外条件独立。
* 路径内的一种奇偶色。给定 $L$ 和两张表中本组路径位之外的全部原变量，以及本组以外的叶噪声。**不先固定本组的积分值**。本组每个 $t_i$ 的条件密度正比于 $(1-t_i^2)^{v_i-1}e^{a_i t_i}$，$v_i\ge1,\ |a_i|\le12\beta_c$。不同站独立。取 $d_i$ 为该条件下 $t_i$ 的均值，$b_i=\theta d_i$，仍有 $|b_i|\le1-c_0$，因为倾斜相对对称先验的密度有统一双边界。$\partial_i h$ 不用本站，故这一项的 $B_i=t_i$ 可先换成 $d_i$。

这里各次条件化只需处理给定根 $j$ 的几何，路径终点必为 $j$。若本色另有第 $j$ 站，可把其原变量一并给定，不会改变其它同色点的条件独立。有限能量常数可取模型统一值。

在每组上令

$$
        T=\theta\sum_{i\ {\rm 在组内}} d_i\,
                               \frac{U_i-b_i}{1-b_i^2}.
$$

二值分部积分给出 (5) 第一式的本组部分。条件于所给资料，求和项独立、中心化且绝对值至多 $C\theta |d_i|$。故二阶和四阶条件矩分别至多 $C\theta^2\sum d_i^2$ 与 $C\theta^4(\sum d_i^2)^2$，后者只需展开并利用单次出现的项为零。路径内 $d_i$ 是 $m_i=t_i$ 的条件均值，故用 Jensen 即可统一改成 $m_i$。四组不需独立。相加只需证

$$
       \theta^2 E_j\sum_{i\ne j}m_i^2\le C R_j,\qquad
       \theta^4 E_j\Big(\sum_{i\ne j}m_i^2\Big)^2\le C K_j.         \tag{6}
$$

## 两枚条件磁化平方的乘积

根仍是 $j$。以下直接写两个极限后的上盖。由[路径 (3)][path]或[反向熵 (6)](entropy.md)，$E_j m_i^2=E_j A_iB_i\le G_{ji}$。对不同的 $i,k$ 均异于 $j$，有

$$
            E_j m_i^2m_k^2\le C G_{ik}(G_{ji}+G_{jk}).             \tag{7}
$$

为证，令 $V=E[A_i A_k\mid L,t]$，$C_*=V-m_i m_k$。路径上坐标已固定。由实场二点上盖及删图，有 $0\le C_*\le G_{ik}$。路径稿 (5) 得

$$
      G_{ik}-E_j V=E_i[A_k B_j]+E_k[A_i B_j].
$$

三个标记给出的交叉量均非负，且

$$
  E_i[A_k B_j]+E_k[A_i B_j]+E_j[A_i B_k]
      =\frac12\lim_{o\to\infty}
                  \frac{-\kappa_4(\sigma_o,\sigma_i,\sigma_j,\sigma_k)}
                       {G(o,j)}.
$$

确实，将上式前的三种缺口相加，每枚交叉项恰出现两次，另用路径稿 (5) 第一式处理普通四点。用 GKS 将四点函数从下界为 $G(o,j)G_{ik}$，右端至多 $(G_{ij}+G_{jk})/2$。因而

$$
      0\le G_{ik}-E_j V\le G_{ij}+G_{jk},\qquad
      0\le G_{ik}-E_j C_*\le G_{ij}+G_{jk}.
$$

最后对路径稿 (3) 取 $F=A_i A_k,\ H=B_i B_k B_j$。左端只有普通二点乘普通四点，右端包含 $W_{oj}[A_i A_k B_i B_k]$，其它项均非负。由条件独立及普通四点的 Wick 上盖，

$$
             E_j V^2\le G_{ik}(G_{ik}+G_{ij}+G_{jk}).
$$

所以 $E_j(V-G_{ik})^2\le C G_{ik}(G_{ij}+G_{jk})$。又因 $0\le C_*\le G_{ik}$，$E_j(C_*-G_{ik})^2$ 也有相同上盖。两者相减得 (7)。若 $i=k$，用 $m_i^4\le m_i^2$。求和即得 (6)。有限表上先将每组 $T$ 对可见符号作条件平均，凭二矩上盖和有限表各图样的正概率抽取极限，得到 (5)。

## 对互补单调读数求和

第一层令 $f=g(X+Y)$，第二层用 $f=(l-g)(X+Y)$，分别固定另一层。两层所得 $h_{a,j}$ 都在 $[0,1]$。在两层都普通的记录上，若 $X_j=Y_j$，则两份差分之和恰为一。因此普通期望之和至少为 $1/2$，因为两层独立且单站公平。另一方面按 (3) 第一式，标记侧相加恰为 $J_g$。对 (4) 之差用 (5)，在全部根和两层一起以 $w_j$ 积分。Cauchy 及四阶 Hölder 分别给

$$
   \left|\sum_{a,j}w_j E_{\rm ordinary} h_{a,j}-J_g\right|
        \le C\min\{R^{1/2}J_g^{1/2},K^{1/4}J_g^{3/4}\}.
$$

这里用 $h^p\le h$ 对 $p\ge1$ 成立。即得 (1)。

为证 (2)，在普通层给定第 $j$ 站以外的记录，令 $b_j$ 为该站的条件均值。逐个揭出其它所读符号，条件均值成鞅。第 $i$ 次揭示造成的增量绝对值至多 $C\theta^2 G_{ji}$，由有限能量、二值条件回归及任意实场下的协方差上盖。因此 $E b_j^2\le C\theta^4\sum_{i\ne j}G_{ji}^2\le C R_j$。把两种差分中所用另一层的第 $j$ 位各换成公平符号，期望之和就等于一，代价至多两枚 $E|b_j|$ 之和。相加并用上式。求下确界时只需考虑 $J_g\le1$，因为端点读数达到一，得到 (2)。

## 成对的有号余项

精确保留两层差时，对每个 $j$ 只读其余位置的三值和 $z$，另读一枚符号 $s$。令

$$
      D_j(z,s)=\frac{g(z,s+1)-g(z,s-1)}{2w_j}
$$

其中末位表示插入第 $j$ 站。用 $\Gamma_{X,j}$ 记下列推前的**有号测度**。在第一层用带 $T_j$ 权的标记表，第二层用普通表，取 $z=X_{-j}+Y_{-j},\ s=Y_j$。交换两层定义 $\Gamma_{Y,j}$。两者总质量都是零。则

$$
       \sum_{a,j} w_j E_{\rm ordinary} h_{a,j}-J_g
          =\sum_j w_j\int D_j\,d(\Gamma_{X,j}-\Gamma_{Y,j}).        \tag{8}
$$

由 (4) 直接得到，第二层用 $1-D_j$。若两张表连同叶强度完全相同，可在共同几何上选取相同标记与构造，故 (8) 右端逐项消失。此时两普通差分的期望之和也由互换对称性恰为一。一般情形下 (1) 用两层各自的大小控制 (8)，尚未在增大行和下控制真正的差。不同几何也能使用 (1)，故尚未排除 t16v [可达主值 (1)][attain]的现象，未证明 Comparator C。

## 版本

所用 01 路径、t16v 磁荷、一次复制、临界表与可达主值、[反向熵稿](entropy.md)的 Git blob 前缀依次为 `334e3c6b6a4d`、`7a1b44d2d6f3`、`2afdcc6efd80`、`cf1b3b1d9fc7`、`eb56a7124eff`、`5bb0fec0d750`。写作时 atlas 缓存 HEAD 为 `9174a139395030f2db9d730c1cf6a7f0ec73ac94`。

[path]: ../../20261211-c4-01-dilation-order/phase/path.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[decision]: ../../20261211-tangent-uniqueness/transport/skeleton/decision.md
[critical]: ../../20261211-tangent-uniqueness/transport/bridge/critical.md
[attain]: ../../20261211-tangent-uniqueness/transport/skeleton/attain.md
