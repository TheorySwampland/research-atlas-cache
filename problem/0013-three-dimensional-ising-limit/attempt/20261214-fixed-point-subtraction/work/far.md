# 同一张真格壳上预测中心和远点的键差

## 1　只比较两个实变量

采用[反向预测第 2 节][one]、[原格非立方传递 (2)–(3)][spin]、[固定定标 (1)–(2)][unit]、[两轴 (3)–(4)、(7)][axis]、[曲面制备 (2)–(3)][patch]及[三壳稿](equality.md)所用的候选上游。本页不需原格三壳不等式。取
$$
 J(x)=\tfrac12 \sigma_x(\sigma_{x+e_1}+\sigma_{x-e_1}
                         -\sigma_{x+e_2}-\sigma_{x-e_2}).
$$
给定半径 $N$ 的同一张完整分隔格壳 $\mathcal F_N$。取任意整数 $M=M_N$ 使 $M/N\to\infty$，例如 $N^2$。只作两次条件期望
$$
 Y_N=E[J(0)\mid\mathcal F_N],\qquad
 H_{N,M}=E[(J(Me_3)+J(-Me_3))/2\mid\mathcal F_N].
$$
两者中心化。由分隔及反射
$$
      E[Y_N H_{N,M}]=C_3(M):=E[J(0)J(Me_3)]\asymp M^{-6}.
$$
记
$$
 \mathcal D_{N,M}=
       \frac{E[Y_N^2] E[H_{N,M}^2]}{C_3(M)^2}-1\ge0 .              \tag{1}
$$
**结论。** $\mathcal D_{N,M_N}$ 有界。沿每条原格实际收敛列 $X_N\to X$ 都有
$$
 \boxed{\qquad \mathcal D_{N,M_N}\longrightarrow\mathcal D(X),
    \qquad \mathcal D(X)=0\ \Longleftrightarrow\
                              X\text{ 伸缩固定} .\qquad}            \tag{2}
$$
$\mathcal D$ 在实际紧集上连续，且有某个统一的 $\gamma>0$ 使
$$
 b_X(1)+3\int_1^\infty s^2 b_X(s)\,ds
                      \ \le\ C\,\mathcal D(X)^\gamma,\qquad
          b_X(s)=\langle\Theta(0)\Theta(se_3)\rangle_X .             \tag{3}
$$
特别地，只要原格 (1) 的下极限为零，就有一枚实际固定场。沿全整数 $N$ 趋零则等价于 C。给定的远点可以任意快地远去，不需已知其所在格列的磁极限。并未取得 (1) 趋零的原格上盖。

[一个倍率的一行预测][one]在固定倍率上直接检验反向误差，其严格性以一整条轨道陈述。这里的远点版本检验**单枚切线**。第 4 节也会给固定倍率的一份较短回接。

## 2　为何任意远端能统一换掉

在 $N$ 壳只留翻号偶、三个坐标反射偶、交换一二轴为奇的子空间。取其中任一 $V$。由[原格非立方传递 (3)][spin]，在足够大的半径 $R\ge C N$ 的立方外有
$$
   \|E[V-\alpha(V) J(0)\mid\text{立方外}]\|_2
                 \le C(N/R)^{3+\delta}\|V\|_2,\qquad
           |\alpha(V)|\le C N^3\|V\|_2 .                        \tag{4}
$$
该字符只准对角无迹模板的 $11-22$ 方向，故系数是一维的，且与 $R$ 无关。令 $A_N$ 为 $\alpha$ 在此壳子空间的 Riesz 代表。以 $V=Y_N$ 代入，因它向更远处的预测恰与 $J(0)$ 相同，$J(0)$ 的预测下盖给 $\langle A_N,Y_N\rangle=1$。

以 $R=\lfloor M/5\rfloor$ 作 (4) 的外半径，在远点同时用同样大小的互离盒预测 $J$，第二端再得 $C M^{-3}$。这一步先在一端分隔，再在另一端分隔，保留第一端的壳函数。由 $C_3(M)$ 下盖并对 $V$ 取上确界，
$$
   \| H_{N,M}/C_3(M)-A_N\|_2
                          \le C N^3 (N/M)^\delta .                 \tag{5}
$$
这里两个远点的平均保证 $H_{N,M}$ 在所取子空间中。远端也可换成半径 $M$ 的球壳，令 $u_N=\|Y_N\|_2\asymp N^{-3}$。用 (4) 的余项与 $Y_M$ 配对，除以 $u_M^2$ 得到
$$
 \left\|E[Y_M\mid\mathcal F_N]/u_M^2-A_N\right\|_2
                         \le C N^3 (N/M)^\delta .                  \tag{6}
$$
没有把球内读数与远端真键的配对直接等同于它与远端预测的配对。两份各自用 (4)，主项分别是 $C_3(M)$ 和 $u_M^2$。

现在 (1) 的平方根精确等于 $u_N\|H_{N,M}/C_3(M)-Y_N/u_N^2\|_2$。先在 (6) 用 $M=\lfloor LN\rfloor$ 固定大倍率，(5) 则仍用给定的 $M_N$。由[预测强收敛][pred]及[球面强核][kernel]，所得固定倍率的误差收敛到[反向预测 (4)][one]的 $b_L(1)$。两次换远端的误差至多 $C(L^{-\delta}+(N/M_N)^\delta)$。令 $L\to\infty$ 即得极限存在，平方根恰为该稿的 $D_1$，后者由固定倍率逼近一致，因而连续。

## 3　在一枚切线上检出迹

用 $B=\operatorname{diag}(1,-1,0)/\sqrt2$，$S$ 为无迹应力，$Z_s=P_s(S:B)(0)$ 表半径 $s$ 球面的预测。令 $U_s=\|Z_s\|_2^2\asymp s^{-6}$，$a_s=Z_s/U_s$，$T_{s,t}$ 为由内向外的条件期望。按上一节及[反向预测 (3)–(4)][one]，
$$
         \mathcal D(X)^{1/2}=\sqrt{U_1}\,\|a_1-a_1^*\|_2,
       \qquad a_1^*=\lim_{R\to\infty}T_{1,R}^*a_R .                \tag{7}
$$
在固定的 $X$ 上，由[径向表示][rad]的自伴性和[应力第三级][der]，$T_{1,R}^*a_R=a_1$。这只在已经固定时使用。

在一般 $X$ 上，取 $e=e_1$，使 $B:(ee^\top-I/3)\ne0$。在单位球面 $e$ 附近的小帽用[曲面制备 (3)][patch]逼近 $\Theta(e)$。具体地，取以 $e$ 为心的固定小外球，半径例如 $1/8$。有帽读数 $V_\eta$，全二次范数至多 $C\eta^{-3/\delta_0}$，在小球外预测二次误差至多 $C\eta$，$0<\eta<1$，$\delta_0>0$ 为该稿余量。由小球分隔，
$$
 \begin{aligned}
 U_1\langle a_1,V_\eta\rangle
                   &=\langle (S:B)(0)\Theta(e)\rangle+O(\eta),\\
 \langle a_1^*,V_\eta\rangle
                   &=\lim_{R\to\infty}
                            \langle a_R,P_R\Theta(e)\rangle+O(\eta)
                     = O(\eta).
 \end{aligned}                                                     \tag{8}
$$
第二行的误差需要说明。不能直接用 $\|a_R\|_2=O(R^3)$ 乘小球误差。先把误差由小球外代表传到半径二的同心大球，二次模仍为 $O(\eta)$。再用 $T_{2,R}^*a_R$ 与它配对，[反向预测 (3)][one]给这一向量的一致有界性。最后将真正的点态项换到 $R$ 单位，如[三壳稿 (7)](equality.md)的末端证明，两个球心重合后的旋转配对为零。对预测误差不要求属于指定字符，在与 $T_{2,R}^*a_R$ 配对时其余字符自动消失。

按[两轴守恒 (3)–(4)][axis]，(8) 首行的主项为
$$
 -\frac{1}{2\sqrt2}
       \left[b_X(1)+3\int_1^\infty s^2 b_X(s)\,ds\right].
$$
故方括号至多 $C(\eta+\mathcal D(X)^{1/2}\eta^{-3/\delta_0})$。优化即得 (3)，可用 $\gamma=\delta_0/(2\delta_0+6)$。这完成 (2)。原格两条断言由实际紧性、整数半径取列和[固定后选择][select]得到。

## 4　对固定倍率的影响

即使不调用正向严格余幂，也能用 (8) 缩短[单倍率判据][one]的回接。假设对每个实际 $X$ 和每个半径 $s$ 都有一档 $L\in[1+\rho,L_0]$ 使 $a_s=T_{s,Ls}^*a_{Ls}$。从 $s=1$ 起逐档选择，得到 $R_j\to\infty$ 及 $a_1=T_{1,R_j}^*a_{R_j}$。对固定 $j$，把两端与同一个 $V_\eta$ 配对，令 $\eta\downarrow0$。这次允许误差常数依赖 $R_j$。由 (8) 的点态配对再令 $j\to\infty$，同样得到 $b_X(1)=0$。这里无需先排除回归、再对稀疏运动另作谱论证。

结合 (5)–(7)，原格的反向预测还可以逐 $N$ 在**无上界**的倍率中选择。只需选择 $M_N\ge(1+\rho)N$ 使
$$
   u_N\,\big\|Y_N/u_N^2-E[Y_{M_N}\mid\mathcal F_N]/u_{M_N}^2\big\|_2
                           \longrightarrow0 .
$$
沿每条实际列再取倍率极限。若为无穷，这枚场已由 (2)、(6) 固定。若有限，则在该场单位半径上取得一次反向等号。故对任一非固定场，在其轨道上逐档总能取到一次倍率至少 $1+\rho$ 的反向等号，反复即与上一段矛盾。没有使用同一个固定的倍率上限。

[one]: ../../20261213-bridge-entropy/work/oneshell.md
[spin]: ../../20261213-single-source-dynamics/work/shear.md
[unit]: ../../20261212-ising-trace-ward/unit.md
[axis]: ../../20261212-ising-trace-ward/axis.md
[patch]: ../../20261213-bridge-entropy/work/bentpatch.md
[pred]: ../../20261213-bridge-entropy/work/triangle.md
[kernel]: ../../20261211-ising-c4-05/globe/kernel.md
[rad]: ../../20261211-conformal-locality/radial/space.md
[der]: ../../20261213-bridge-entropy/work/radialnull.md
[select]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
