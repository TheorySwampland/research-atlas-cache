# 固定噪声强度下的两网格相对熵率

记 $G(x)$ 为原格二点，$q(r)=G(\lfloor r\rfloor e_1)$，$u_R=\sum_{|x|_\infty\le R}G(x)$，$v_R=u_R/R^3$，$B_R=\sum_{|x|_\infty\le R}G(x)^2$。本页采用全宽结论
$$
                         B_R\le C u_R^2/R^3.                        \tag{1}
$$
实际需要[全宽比较][scale]、(1) 和[接线单臂上盖](../core/wired.md)、[双层压力上盖](../core/bilayer.md)、[正场上盖](../field/positive-field.md)三个推论。这里按题面参考窗 $\psi$ 方差一取 $b_R\asymp(R^3u_R)^{-1/2}$，与正场稿的规范可相差一个有界正因子。所有比较适用实数 $R\ge1$。令
$$
 S_R(x)=R^3 b_R\sigma_{\lfloor Rx\rfloor},\qquad
 P_R^{D,t}=\mathcal L((W+\sqrt t S_R)|_D)
$$
其中 $W$ 是独立单位白噪声。可将 $R$ 替换成任意实际切线 $X$，此时以 $X$ 代替 $S_R$。用 $\mathsf D$ 表相对熵，$Q_L=[0,L)^3$，固定**任意一个** $t>0$。定义
$$
 d_{R,S}(L)=L^{-3}\mathsf D(P_R^{Q_L,t}\Vert P_S^{Q_L,t}).
$$

**结论。** 对每对半径存在 $d_{R,S}=\lim_{L\to\infty}d_{R,S}(L)<\infty$。若两条原场子列各自收敛到 $X,Y$，则
$$
 \lim_{R,S\to\infty}d_{R,S}
   =\lim_{R,S,L\to\infty}d_{R,S}(L)
   =d_{X,Y}:=\lim_{L\to\infty} d_{X,Y}(L).
                                                                    \tag{2}
$$
这里各极限沿指定的两条子列，它们的相对速度与盒长增长速度任意。$d_{X,Y}=0$ 当且仅当 $X=Y$ 依律相等。因此全网格方差归一极限唯一等价于
$$
                          \lim_{R,S\to\infty} d_{R,S}=0.             \tag{3}
$$
(3) 中也可以取任意给定的 $L=L(R,S)\to\infty$ 并用 $d_{R,S}(L)$。这只用全空间均匀观测，不必扫描不同强度或窗形。对时空位置不对齐的两张网格，不必先令一张网格为另一张的细分。

## 固定盒上的同一白噪声参照

先允许将任一网格额外平移小于一个胞的任意向量。固定有界盒 $D$，记 $p_R=dP_R^{D,t}/d\gamma$，$\gamma$ 为白噪声律。有限维高斯配方给
$$
              E_\gamma p_R^2=E\exp(t\langle S_R,S'_R\rangle_D),
$$
$S'_R$ 是独立拷贝。每个格胞对右边指数的贡献为一条强度不超过 $t R^3 b_R^2\lesssim_t 1/u_R$ 的层间键。扩大到覆盖 $D$ 的整胞立方，补全耦合，GKS 使期望只增。用[真实双层压力 (1)](../core/bilayer.md)和该稿的平铺比较，每站对数期望至多 $C_t B_R/u_R^2$，故
$$
                   \sup_R E_\gamma p_R^2\le C_{D,t}.                \tag{4}
$$

沿任何原场收敛列有 $p_R\to p_X$ 于 $L^2(\gamma)$。确实，第 $n$ 阶混沌核是 $t^{n/2}E S_R^{\otimes n}/n!$。二点核在 $L^2(D^2)$ 强收敛，因为 (1) 依[单层响应](../core/response.md)使 $u_s/u_R\lesssim(s/R)^{3/2+\epsilon}$ 于 $1\le s\le R$，故二点有平方可积包络 $C_D|x-y|^{-3/2+\epsilon}$。核的收敛用[协方差选择稿](../core/selection.md)的坐标单调夹逼，在固定的协方差收敛子列使用即可。各固定高阶连通核的 $L^2$ 收敛见[密度稿](density.md)。按分拆还原全矩，各乘积因子的变量各异。任意不到一个格胞的平移不改变强收敛，可先在略大盒上取极限，再用平移连续性。取 $2t$ 的 (4)，原来的混沌二次尾在第 $n$ 阶后至多 $C_{D,2t}2^{-n}$。识别极限只需在有限个光滑坐标上计算特征函数。

记 $A_R(x,y)=E S_R(x)S_R(y)$，$m_{R,D,t}(Z)$ 是以 $R$ 的先验解释报告 $Z$ 时对 $S_R|_D$ 的后验均值。由于每个自旋的平方确定，报告只施加实外场。高斯空间中的梯度满足
$$
 \nabla\log p_R=\sqrt t\, m_{R,D,t},\qquad
 0\le\nabla^2\log p_R(x,y)\le t A_R(x,y)                            \tag{5}
$$
按核逐项成立，用 FKG 和 [Ding–Song–Sun][DSS]。$m$ 关于报告为奇函数，对每个点用高斯 Poincaré 再积分，
$$
 E_\gamma\|\nabla\log p_R\|_2^2\le t^2\int_{D^2}A_R(x,y)^2\,dxdy\le C_{D,t}.
$$
因此 $\log p_R$ 的方差一致有界。由 (4) 和 $E_\gamma p_R=1$，$p_R\ge1/2$ 的概率有正下界，故 $\log p_R$ 均值有下界，上界用 Jensen。由 (5)，梯度范数一致 Lipschitz，从而各固定阶矩有界；再用高斯 Poincaré 于 $\log p_R$ 的整数次幂，归纳即得本身各固定阶矩有界。具体可先取二幂阶数 $2k$，将方差项上盖成 $k^2\|\log p_R\|_{2k}^{2k-2}\|\nabla\log p_R\|_{2k}^2$，吸收最高阶项。故 $p_X>0$ 几乎处处，$\log p_R\to\log p_X$ 于每个有限 $L^p(\gamma)$。两方可各自选网格平移，Cauchy–Schwarz 给
$$
             \mathsf D(P_R^{D,t}\Vert P_S^{D,t})
                 \longrightarrow \mathsf D(P_X^{D,t}\Vert P_Y^{D,t}).  \tag{6}
$$
平移选择任意，收敛对各自的格胞相位一致。

## 在错误先验下局部化

在同一个盒 $D$ 中观测真网格 $R$，用另一网格 $S$ 作推断。精度 $0\le a\le t$。真实报告记为 $Z_a=W+\sqrt a S_R$。则对任意 $x\in D$，
$$
           E_R|m_{S,D,a}(Z_a)(x)|^2\le C_t.                         \tag{7}
$$
常数与 $D,R,S$ 和两张网格的相对位置无关。先把报告限制在 $E=D\cap(x+Q)$，$Q=[-1,1]^3$。由 (5)，这里均值对高斯输入的逐点导数介于零和 $\sqrt a A_S(x,y)$。于是给定真实自旋后的高斯方差至多 $a\int_E A_S(x,y)^2dy\le C_t$。取完高斯均值，剩下的自旋函数 $F$ 关于某个真自旋 $\sigma_i$ 的翻转振幅至多是
$$
                    H=a\int_E A_S(x,y)S_R(y)\,dy
$$
在该坐标的翻转振幅。因而 $H\pm F$ 都是递增函数，由 FKG，$\operatorname{Var}F\le\operatorname{Var}H\le C_t$，末步用 $A_R$ 在单位盒上的算子范数和 $A_S(x,\cdot)$ 在该盒上的二次范数。零均值用同时翻号。至此已得局部报告版 (7)。

若 $E\subset D$ 包含 $D\cap(x+[-r,r]^3)$，$r\ge1$，遗漏的报告只在距离至少 $rS-O(1)$ 的假网格站施加外场。在任意共同的内部实场下，先以全正、全负边界夹住差，再用 [Ding–Song–Sun][DSS] 去掉公共实场。由[接线单臂](../core/wired.md)，
$$
 |m_{S,D,a}(Z_a)(x)-m_{S,E,a}(Z_a|_E)(x)|
       \le C S^3 b_S\sqrt{q(rS)}\le C r^{-1/2}.                    \tag{8}
$$
有界的 $rS$ 用确定性上界处理。末步由 $q(rS)/q(S)\lesssim1/r$。取 $r=1$ 得 (7)，真先验亦为特例。

净误差按精度积分恰是相对熵，
$$
 \mathsf D(P_R^{D,t}\Vert P_S^{D,t})
  =\frac12\int_0^t E_R\int_D
  |m_{R,D,a}(Z_a)(x)-m_{S,D,a}(Z_a)(x)|^2 dx\,da.                 \tag{9}
$$
两张网格的格胞指示张成有限维空间，可在这个空间证明。令 $Y_a=aS_R+B_a$，$B$ 为标准布朗运动。以 $T=R,S$ 的先验各自写相对于布朗运动的对数似然
$\log E_T\exp(\langle Y_a,S_T\rangle-a\|S_T\|^2/2)$。其空间梯度为相应后验均值，Itô 漂移中除均值与 $S_R$ 的内积外另有负的均值平方范数的一半。两者相减取真期望，在内积中把 $S_R$ 换成真后验，得 (9)。终点统计充分，且 $Y_a/\sqrt a$ 与 $Z_a$ 同律。有限盒、有限网格的路径计算不需要极限场具有点值。

## 同时取大盒和小格距

给定 $L\ge2K$，$K\ge2$，用边长 $K$ 的小立方分割 $Q_L$，允许任意平移网格，舍弃不完整的盒。由 (7)、(9)，舍弃区域的体积归一费用至多 $C_t K/L$。在每个完整盒内把 (9) 的后验只用本盒报告计算。距小盒边界 $r\ge1$ 的点，(7)–(8) 和平方差公式给误差至多 $C_t r^{-1/2}$，其余点用 (7)。逐点积分得到
$$
 \left|d_{R,S}(L)-L^{-3}\sum_{\text{完整盒 }D}
             \mathsf D(P_R^{D,t}\Vert P_S^{D,t})\right|
          \le C_t\left(K^{-1/2}+K/L\right).                          \tag{10}
$$

固定网格 $R,S$ 时，把铺法在 $[0,K]^3$ 内均匀平移后取平均。求和项成为小盒熵除以 $K^3$ 后按盒起点在 $[0,L-K]^3$ 的空间平均，再乘 $(1-K/L)^3$。小盒熵是两张格胞相位 $(Rx,Sx)\bmod 1$ 的连续函数。固定网格时这直接来自有限个格胞指示函数在 $L^2$ 中平移连续以及有限高斯混合的公式，格胞进入或离开窗口时以零体积延拓。对任意三角多项式，该空间平均都有极限，逐 Fourier 模积分即可；一致逼近给一般连续函数。令 $K\to\infty$，(10) 证明 $d_{R,S}$ 存在。

沿指定的两条子列，固定 $K$ 的小盒值按 (6) 一致趋于 $K^3 d_{X,Y}(K)$。先让 $L,R,S\to\infty$，再增大 $K$，(10) 同时证明 (2) 和
$$
                    |d_{X,Y}(K)-d_{X,Y}|\le C_t K^{-1/2}.          \tag{11}
$$
对后一句也可先固定 $L,K$，用 (6) 将 (10) 传给两枚平移不变切线。

若 $X=Y$，(2) 右侧每个盒熵都为零。若二者不同，用[体积阶区分](separation.md)的单窗检验；卷积独立白噪声和乘以已知非零常数保留有限维特征函数的差异。该检验使 $d_{X,Y}>0$。最后用实际切线族的序列紧性，即得 (3)。同一证明也可把第二个先验换成零信号，此时其后验恒为零，得到相对纯白噪声的熵率沿每条收敛子列的极限。

[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[DSS]: https://arxiv.org/abs/2107.09243
