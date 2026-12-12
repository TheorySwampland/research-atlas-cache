# 一根零旋转确定全方向余荷

Lacia。题定三维立方最近邻单位耦合、精确临界、零场、无限体积自由态，取实际切线列 $X_i\to X$。沿用 07 [局部正规表示 (1)–(2)][local]、t16w [局域纵荷 (1)–(5)][charge]、[慢窗 (1)][slow]、[二次谱紧部分][boost]、[张量和 (1)][sum]及相应候选前提。与 07 [窄角射线 (1)][stitch] 的差别在于不用角平均、局域零质量或第一轴的概率为单点。只用一根轴的二次荷谱紧及其局域纵荷已读出全部纵动量。

## 方向与结论

在能量紧超积 $\mathcal L$ 上，用 $\mathfrak B$ 表局域列生成的全局 von Neumann 代数，$P$ 表物理三动量。对每根未来零向量 $m$，取
$$
         b_m=P\cdot m,\qquad B_m=b^0_m,\qquad
         D_m=b_m-B_m .
$$
$B_m$ 是局域纵荷，纵窗与横窗都在取超积极限后才穷尽，先纵后横。$B_m,D_m$ 非负，分别从属 $\mathfrak B,\mathfrak B'$，与所有物理平移强对易。$D_m$ 包括未被局域读出的**全部**纵动量。它与 t16w 所记的二阶矩亏损是不同算子。

选标架 $n,d,e$，$n,d$ 未来零向，$n\cdot d=1$，$e$ 为正交于前两者的单位类空向量。写 $P=an+bd+ke$，$b=b_n,\ a=b_d$。在 $\mathcal L$ 中令 $\mathcal P_n$ 表原列真荷 $Q_i=b_i(Y_i^2+\Lambda_i^2)$ 谱上端紧的部分，$Y_i=i\partial_k$，$\Lambda_i$ 为内部长度。置
$$
               \mathcal H_n=\mathcal P_n\cap\ker D_n .
$$
则在 $\mathcal H_n$ 上对任意固定未来零向量 $m$，
$$
 \boxed{\begin{aligned}
         D_m&=(n\cdot m)D_d ,\\
         B_m&=(P-nD_d)\cdot m ,\\
         0&\le 2bD_d\le M^2,\qquad M^2=2ab-k^2 .
       \end{aligned}}                                                \tag{1}
$$
按联合谱支撑读，特别首行给所有有界 Borel 演算的向量等式。这里没有要求 $D_d$ 保持 $\mathcal P_n$。只取一份可数方向表即得到该表同时满足的闭谱空间，其上 $P-nD_d$ 有正能谱，且实现与 $P$ 相同的平移。方向表要包含 $n,d$ 及一份稠密零方向。

若 $x\in\mathcal H_n$，$x_+=\mathbf1_{D_d>0}x$，$U(\theta)$ 是逐项同一实验室空间旋转，则
$$
 \boxed{\qquad
     \langle x_+,U(\theta)x_+\rangle=0\quad(\theta\notin 2\pi\mathbb Z),
       \qquad
     [\,\mathbf1_{J_{{\rm lab},i}=l_i}\,]x_+=0
                          \quad(l_i\in\mathbb Z).
       \qquad}                                                       \tag{2}
$$
因此在 $\mathcal H_n$ 内若实验室角频谱上端紧，便有 $B_m=b_m$ 对全部固定方向成立。这里只要求**输入**角频紧。

## 可同时比较的局域纵荷

$B_m$ 按 $m$ 一次齐次，逐项固定的 Lorentz 变换 $U(L)$ 满足
$$
       U(L) B_m U(L)^*=B_{Lm},\qquad
       U(L) D_m U(L)^*=D_{Lm}.                                      \tag{3}
$$
说明取极限时的标架。局域纵荷先按 $u=0$ 上的 $T_{vv}$ 与 $\gamma(v/N)g(y)$ 配对，$N$ 固定，后取局域列极限，再送 $N\to\infty$，末了取 $g$ 的穷尽。固定 Lorentz 变换同时搬运整个标架，能量带仍有统一上盖。若保持 $n$ 更换 $e$，则 $e$ 变为 $\pm e+c n$，在 $u=0$ 上仅使横窗反射并使 $v$ 多一份 $cy$。固定横窗时这一差按慢窗 (1) 是 $O(1/N)$，因乘 $N$ 后在 $(v/N,y)$ 上有共同光滑紧支上盖。若 $n$ 乘 $\lambda>0$，两指标给 $\lambda^2$，纵积分给 $1/\lambda$，纵窗宽度改为固定倍率。固定倍率不改极限，可用二幂宽度从两侧夹，在窗差的非负性上使用慢窗 (1)。这给 (3)。物理平移按相同几何变换，即有余荷式。

任意有限多根轴的 $B_m,D_m$ 与 $P$ 两两强对易。事实上局域荷与余荷因从属而对易，$P$ 的各分量与两者对易，再由差式即得全部交换。于是
$$
       \sum_j c_jm_j=0\quad\Longrightarrow\quad
       \sum_j c_jD_{m_j}=-\sum_j c_jB_{m_j}
                   \quad\text{从属 } \mathfrak B\cap\mathfrak B' .
                                                                    \tag{4}
$$
所有实线性组合用联合谱演算。共同物理能带上均为有界算子。这里不曾预设各向局域纵荷是同一三动量的分量。

## 只在一轴上内实施

$\mathcal H_n$ 约化 $\mathfrak B$ 及三平移。对第一项用 t16w 二次谱紧部分对局域网的约化和 $D_n$ 的从属；第二项用同一稿及余荷与平移的对易。写
$$
          m(t)=d+t e+t^2n/2.
$$
令 $L_t$ 为保持 $n$ 且 $d\mapsto m(t),\ e\mapsto e+tn$ 的零旋转。它在原列的适配标架由 $G_i=b_iY_i$ 的酉群实现，允许把参数同时反号。它保持 $\mathcal H_n$，由与 $Q_i$ 的强对易及 (3) 得到。

在 $\mathcal H_n$ 上，该群逐个固定参数都可由 $\mathfrak B$ 中的酉强逼近。取 $\gamma_R(y)$ 是紧横窗，在 $|y|\le R$ 上为一。每个固定 $R$，$H_{y\gamma_R}=H^0_{y\gamma_R}$ 在 $\ker D_n$ 成立，由局域纵荷 (3)；后者从属于 $\mathfrak B$。又在原列
$$
                |G_i-H_{i,y\gamma_R}|\le Q_i/R
$$
按共同谱逐点成立。故相应酉先在 $Q_i$ 固定有界处一致逼近，再由谱尾撤窗。由 $H^0_{y\gamma_R}$ 的有界演算保持 $\mathcal H_n$，所需强逼近成立。特别地，对 $x\in\mathcal H_n$ 和 $C\in\mathfrak B'$，
$$
              \langle U(L_t)^*x,C U(L_t)^*x\rangle
                                  =\langle x,Cx\rangle .            \tag{5}
$$
不要求 $Cx$ 也在 $\mathcal H_n$。在 (5) 中用 $D_d$ 的有界截断，由 (3) 后撤截断，得对共同有界能带内的 $x\in\mathcal H_n$，
$$
              \langle x,D_{m(t)}x\rangle=\langle x,D_dx\rangle .
                                                                    \tag{6}
$$

## 压缩等式升至真实射线

取
$$
   C_t=D_{m(t)}-D_d-t(D_{m(1)}-D_d)-(t^2-t)D_n/2 .
$$
这是 (4) 的中心算子，故约化 $\mathcal H_n$。在任一共同物理能带，(6) 及 $D_n=0$ 给 $C_t$ 在该子空间的压缩为零。由约化即得 $C_t x=0$，每个固定 $t$ 可分别使用。取所有正负整数 $t$，则关于 $x$ 的联合谱测度有
$$
                0\le D_d+t(D_{m(1)}-D_d)
                         \qquad(t\in\mathbb Z)
$$
几乎处处同时成立，从而 $D_{m(1)}=D_d$。回代任一 $C_t$ 并用齐次性，得 (1) 首两行。再用 $B_{m(t)}\ge0$ 于全体有理 $t$，即有 $a-D_d-tk+t^2 b/2\ge0$，给出末行。此论证先在共同物理能带使用，穷尽即得所称谱支撑；所有等式的谱投影都与物理平移及 $\mathfrak B$ 对易。

由 (1)，$x_+$ 在 $D_n=0$，但对每个不平行 $n$ 的未来零向量 $m$ 均在 $D_m>0$。按 (3) 即得 (2) 首式。对任意 $N$ 个互异角 $\theta_j$，在原列先对 $U_i(\theta_j)$ 乘 $e^{-il_i\theta_j}$ 后取算术平均，其在 $x_+$ 上的范数为 $1/\sqrt N$，因交叉项都为零。原列所取角频投影乘该平均仍为原投影，得投影范数至多 $1/\sqrt N$。最后若 $x$ 的角频谱紧，$x_+$ 和所有固定有限角频的部分正交，故 $\langle x_+,x\rangle=\|x_+\|^2=0$。

## 径向试腿

在无穷多个固定阶的磁首项恒一的假设下，取 t16w [全纵坐标 (1)–(3)][one] 的径向试腿 $x$，外波在 $b$ 正紧带内，长度窗连续紧支。可按[磁权的逐列选择 (4)][sum]逐条切线处理，保留 $\alpha<\alpha'<1/2$ 的增长上盖。其在全局真空奇异部分的投影必在 $\mathcal H_n$。

说明局域份额的读取。按局域纵荷 (5) 取共同趋无穷纵窗，中心窗用 $h(v/N)=\gamma(v/N)$，$\gamma$ 在 $[-1,1]$ 为一，支于 $[-2,2]$。把所有固定二幂倍率、所有整数横截断和下列普通向量读取同时列入对角表。对固定横窗 $g$，先将慢窗压在 $E$ 给定的共同有界物理能带。可取原列的能带上端不落在所测向量的能量原子处，且 $b$ 可在固定稍宽正紧带再截断。此时局域纵荷 (4) 所用的 $E A_{2^j}^\omega(\gamma,g)E$ 对 $g\ge0$ 强收敛。事实上相邻项的负差误差为 $O_E(2^{-2j/7})$，可用可和标量修正成有界递增列，弱极限就是 $E H_g^0 E$。因此在对角选择时可令每个固定 $E,g$ 上作用于 $E x$ 的向量误差趋零，测试中只要另放入该向量误差的范数即可，原列有界带压缩的像仍能量紧。若选择的锐上端在输出端有原子，用光滑能量窗同时夹两侧，保持上述单调性，再以可数光滑窗趋恒等。由此在选取的慢纵测度中，每个固定二幂倍率的中心读数在 $x$ 上等于相应局域读数。先对每个固定横窗撤带，因读数受 $\|g\|_\infty b$ 上盖；后穷尽横窗，得
$$
           b^{-1}\widetilde\rho(\gamma(2^{-j}\xi))x
                         = b^{-1}B_n x\qquad(j\in\mathbb Z).
$$
按 $j\to+\infty$ 与 $j\to-\infty$ 的极限，纵坐标在该波上只见零点与两无穷端。单站结论说明零点的份额只可能是零或一。故 $\|b^{-1}B_nx\|^2=\langle x,b^{-1}B_n x\rangle$，由 $0\le B_n\le b$，该波只在 $B_n=0$ 或 $B_n=b$。$B_n=0$ 的部分属于真空中心支撑，由 t16w 二次谱紧稿。真空中心支撑与 $\mathcal P_n$ 相容并约化 $B_n,b$，所以所余部分满足 (1)–(2)。

此处只读出其它方向的局域总量。没有从 (1) 推出 $D_d$ 与真 $Q$ 强对易，或推出全局真空奇异部分为零。

[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[stitch]: ../../20261211-ising-c4-07-radial-comparison/massless/stitch.md
[charge]: ../../20261211-conformal-locality/midpoint/local.md
[slow]: ../../20261211-conformal-locality/horizon/slow.md
[boost]: ../../20261211-conformal-locality/midpoint/boost.md
[sum]: ../../20261211-conformal-locality/disk/sum.md
[one]: ../../20261211-conformal-locality/disk/one.md
