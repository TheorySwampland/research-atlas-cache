# 同时低质量和短长度的波可逐次缩短纵窗

固定题定实际切线的族，采用[带间交换率 (1)–(7)](window.md)、[两端 (1)–(4)](ends.md)、[真长度 (1)](true.md)及所引候选前提。用任意紧支平顶窗 $0\le h\le1$，$h$ 在 $[-1,1]$ 上恒一，支在 $[-2,2]$，$\gamma$ 取两端稿的非增截窗。沿用 $P_f,p,j,L,D,K_N(h)$。$D=1-L$ 为本页的缺额算子，不是物理时间能量。频率窗 $p$ 在一段正开区间取一，$f$ 是横动量上的固定紧支单位波。

## 必要条件

若某族切线内存在单位内部向量列 $c_i$，满足
$$
        \|\mathbf1_{M_i>\epsilon}c_i\|
             +\|\mathbf1_{\Lambda_i>\epsilon}c_i\|\longrightarrow0
                             \qquad(\epsilon>0),                    \tag{A}
$$
则有共同 $d,C>0$，对每个充分大的 $N$，在该族内某一切线上有单位向量 $\psi_N$ 满足
$$
 \boxed{\quad
    \mathbf1_{\{D\le C N^{-d}\}}\psi_N=\psi_N,\qquad
             \langle\psi_N,K_N(h)\psi_N\rangle\ge\tfrac12 .
          \quad}                                                    \tag{1}
$$
特别可取
$$
 \begin{aligned}
      &\psi_N=f(k)c_N(b),\qquad
           b\in[b_0,B],\quad M\le B,\\
      &\|M\psi_N\|^2+\|\min(\Lambda,1)\psi_N\|^2
                                      \le C' N^{-d}.               \tag{2}
 \end{aligned}
$$
所有端点及 $d$ 可固定，$b_0>0$。若 (A) 只在一条固定切线发生，(1) 也在该条上成立。这里没有保持 $c_N(b)$ 是无外变量的单个内部向量。窗 $K_N(h)$ 读的是 $T_{vv}$ 在 $|v|\le 2N$ 的零面慢纵窗，两槽除以 $\sqrt b$，另有横窗 $\gamma(y/N^\sigma)$。在这一结论中它可改为一枚固定足够宽的横窗。

(A) 只用谱概率，不用两边图范数。由[两种权 (6)](confined.md)，若能证明任意固定小 $d>0$、大 $C$ 下都不存在 (1)，就给出一次严格收缩和某个低质量短长度幂。因此只需排除一份**多项式**纵窗。以下证明不预设 $J/N$ 或其它自旋矩的上盖。

## 零长度部分的纵坐标是投影值的

沿任意 $N_i\to\infty$ 取能量紧超积，先在共同正紧 $b$ 带。考虑其中 $M$ 和 $\Lambda$ 两份谱均集中在零，且 $Y$ 谱尾紧的部分 $\mathcal A$。它可由相应零谱投影的值域之交定义。按两端稿 (1)，$\widetilde\rho(\chi(\xi))$ 与 $a,b,k$ 强对易，由真长度稿 (1) 还与 $\Lambda,G=bY$ 的相应连续窗对易。故 $\mathcal A$ 约化全部纵读数。此处 $M$ 的传递用 $M^2=2ab-k^2$，先在共同能带内以连续窗取值。

所有 $g\in C_0$ 上，
$$
                         H_g=b g(Y)\quad\text{在 }\mathcal A .
$$
确实对于有界 Lipschitz 窗，原列的剖面平均与 $g(Y)$ 相差至多 $\min(2\|g\|_\infty,\|g'\|_\infty\Lambda)$。又 $g(Y)$ 保持 $M,\Lambda$ 集中和 $Y$ 谱紧性，先取 Schwartz 窗，外部平移给能量紧性。故 $Q=b$。由正测度和这一投影值横边际，在该部分有
$$
        \widetilde\rho(\chi(\xi)g(y))
                  =b\,T_\chi g(Y),\qquad
        T_\chi=\widetilde\rho(\chi(\xi))/b .                        \tag{3}
$$
说明约化性。横读数与 $M$ 未要求对易，先只需在 $\mathcal A$ 上验证 (3)。在全空间的共同正紧 $b$ 带，$H$ 的横边际约化 $\mathcal A$，而每份矩形读数与该边际以及纵边际对易。对 $\mathcal A$ 中 $Y$ 落在某一横 Borel 集中的向量，补集矩形读数因正性消去它，所以该集的矩形读数与全横轴的同一纵读数作用相同。另半向量上原矩形读数为零。故 (3) 及约化性成立，任意有界 Borel 窗由单调类给出。

$\mathcal A$ 还约化横动量的平移及共轭横动量的平移。在此 $2ba=k^2$。令 $P=T_{\mathbf1_{I_-}}$ 为任意初段。它与 $Y,k,b$ 强对易，另一端为 $1-P$。将 (3) 代入[有侧交换 (2)](ends.md)，取横指数 $e^{iry},e^{ity}$，得
$$
       P(1-P)\,[e^{irY},e^{it(Y+sk/b)}]=0
                                      \qquad(s<0).
$$
外部 Weyl 关系由原列传递，因 $Y$ 和 $k$ 谱尾紧；也可在 $k$ 表示直接读取 $e^{irY}$ 的平移。取 $r,t,s$ 使 $0<|rts|<2\pi b_0$，交换子为酉乘一个在该带模有正下界的标量函数。因此 $P(1-P)=0$，所有初段给投影，故 $T$ 为投影值测度。此步不需完整 $b$ 外波的纵推进谱紧性。

## 宽横窗的作用

任取单位向量列 $\psi_i$，
$$
            \psi_i=\mathbf1_{D_i\le\epsilon_i}\psi_i,
                   \qquad\epsilon_i\to0 .
$$
由检验的两端支撑，$E\psi_i=\psi_i$，且有 (2) 首行。又
$$
 \begin{aligned}
     \langle 1-j(M^2)^2\rangle_{\psi_i}&\le\epsilon_i,\\
  \big\|\sqrt{1-e^{-b\kappa}}\,j(M^2)\psi_i\big\|^2&\le\epsilon_i .
 \end{aligned}
$$
这直接由 $0\le p\le1$ 和 $L$ 的第一种表示给出。用 $b$ 的正下界及紧质量支撑，$\|(1-j(M^2))\psi_i\|^2\le\epsilon_i$，故 (2) 后式成立，右侧换成 $C\epsilon_i$。特别 $[\psi_i]\in\mathcal A$，因 $P_f$ 使 $Y$ 谱尾紧。

对固定非负紧支光滑 $h_*$，以及任一固定 $c>0$，有
$$
              [K_{cN_i}(h_*)\psi_i]
                       = T_{h_*(\xi/c)}[\psi_i].                    \tag{4}
$$
同样允许 $h_*$ 作固定量平移。先固定横窗 $\gamma(y/R_0)$。按慢纵窗的定义取两端 $E$ 的夹取，其作用于 $\psi_i$ 的超积像由共同能量带的矩阵元确定，等于
$E T_{h_*(\xi/c)}\gamma(Y/R_0)[\psi_i]$。这里 $T$ 与 $E$ 对易，且 $E[\psi_i]=[\psi_i]$。

改成实际的 $\gamma(y/(cN_i)^\sigma)$ 时，横窗差为非负。以 $\eta$ 表此差。由[带间估计 (3)](window.md#缓变横窗)的正型逼近及[两端 (3)](ends.md#先在原网取半线)的二幂求和，得在固定两端带上
$$
  -o_i(1)\le R_{cN_i}(h_*\eta)
        \le\|h_*\|_\infty H_\eta+o_i(1)
        \le\|h_*\|_\infty(b-H_{\gamma(\cdot/R_0)})+o_i(1).
$$
确实每个 $i$ 先固定 $\eta$，从 $cN_i$ 向上按二幂求和到无穷，首项成本为 $C_{R_0}N_i^{-2/7}(1+N_i^{m\sigma})$，与带间稿相同的 $\sigma$ 可再缩小。正型上盖和一致普通上界把该差作用于 $\psi_i$ 的范数平方控制在上述期望的常数倍内，误差趋零。先取超积后送 $R_0\to\infty$ 即证 (4)。这也说明最终 (1) 中可改固定充分宽横窗，若不另留阈值余量则先把下盖减到 $1/3$。

## 一次缩短

存在共同 $N_0<\infty,\epsilon_0>0$，使每个 $N\ge N_0$ 和 $0\le\epsilon\le\epsilon_0$ 下，满足
$$
          \psi=\mathbf1_{D\le\epsilon}\psi,\qquad
          \|\psi\|=1,\qquad
          \langle\psi,K_N(h)\psi\rangle\ge\tfrac12
$$
时，都能在同一条切线找到
$$
   \psi'=\mathbf1_{D\le\epsilon+N^{-\delta/2}}\psi',
    \qquad \|\psi'\|=1,\qquad
        \langle\psi',K_{N/2}(h)\psi'\rangle\ge\tfrac34 ,             \tag{5}
$$
$\delta$ 如带间稿 (2)。

先在 $\xi$ 坐标取固定有限个 $s_j$，使 $[-2,2]$ 被 $s_j+[-1/4,1/4]$ 覆盖。令 $B_j$ 是 $K_{N/4}(h)$ 平移纵中心 $Ns_j$ 所得算子，$C_j$ 是相同中心的 $K_{N/2}(h)$。若有 $N_i\to\infty,\epsilon_i\to0$ 的反例，按 (4)，原列上存在某个 $j$ 使 $\|B_j\psi_i\|$ 沿超滤有共同正下盖。因为 $T$ 是投影值测度，$\sum_j h(4(\xi-s_j))^2\ge h(\xi)$。同样
$$
                   \|(C_j-1)B_j\psi_i\|\longrightarrow0
                                                           \quad(\omega).
$$
对此式可先用 (4) 所证明的带夹取在 $\mathcal A$ 上的作用，$B_j\psi_i$ 在极限上仍属于 $\mathcal A$、被 $E$ 固定。两横窗均以相同尾上盖撤去。纵窗乘积中第二枚在第一枚的支撑上等于一。

由 (2) 的带间交换率，
$$
   \left\|\mathbf1_{D>\epsilon_i+N_i^{-\delta/2}}
                   B_j\mathbf1_{D\le\epsilon_i}\right\|
      \le N_i^{\delta/2}\|[D,B_j]\|
      \le C N_i^{-\delta/2}.
$$
首式由两个谱段间的逆交换子积分，见[分离纵段稿 (3) 之前](split.md#有侧对易)。因此先把 $B_j\psi_i$ 投到加宽后的谱段，再归一，最后以纵平移移回原中心。$D$ 与纵平移对易。得到的 (5) 末式左侧沿超滤趋于一，矛盾。这里的紧性用于证明存在一对**固定**阈值 $N_0,\epsilon_0$，不要求每步均给出从假设到投影值测度的显式速率。

## 迭代

(A) 给 $\sup\|L\|=1$，因为在 $p=1$ 内取任一光滑单位 $b$ 窗，乘 $f(k)c_i$ 即可。故对任意小 $\epsilon>0$ 都有切线及其单位向量 $\psi=\mathbf1_{D\le\epsilon}\psi$。固定这枚向量，$T\to\infty$ 时
$$
                     \langle\psi,K_T(h)\psi\rangle\longrightarrow1 .
$$
在固定横窗上用 05 [长窗 (2)][null]，再按 (4) 的横窗夹逼。固定向量在原网有 $b$ 紧带和有限横坐标总量 $b$，故余项趋零。

给定充分大的 $N$，令 $d=\delta/2$，取 $\epsilon=N^{-d}$ 和上述切线、向量，再取 $T=2^m N$ 充分大。用 (5) 逐次减半，所有门槛之和至多
$$
                   N^{-d}\left(1+\sum_{l\ge1}2^{-ld}\right).
$$
取 $N$ 使之低于 $\epsilon_0$。每一步只增加门槛，**没有**因归一化反复乘上分支范数倒数。故得到 (1)，甚至可将下盖换成 $3/4$。再按 (4) 的同一宽横窗比较，可取固定充分大的 $R_0$ 保留 $1/2$。若不存在共同 $R_0$，取 $N_i\to\infty$ 和逐渐增大的固定宽度门槛作反证，先用任一固定 $R_0$ 即可。最后由固定 $P_f$ 下 $Y$ 的紧尾，横窗的选择与切线无关。

**边界。** 未证 (1) 不可实现。所取纵长度在 $N^{-d}$ 精度下仍可很大，不能直接用只对固定纵窗成立的真空结论。此论证只处理 (A) 的同时趋零假设，未把[径向试腿](../midpoint/radial.md)的增长指数 $\alpha>0$ 当成零质量特征向量。

[null]: ../../20261211-ising-c4-05/action/null.md
