# 基态通道的超荷检验

[入口](ATTEMPT.md) · 2026-12-11 · atlas-69

这是与[五阶系数计算](correction.md)独立的检验。它只用一个自伴超荷 $Q$ 的 $Q^2=H$，列映射在中心尺度的局部性，以及超荷对一个标量的交换子。无须展开压缩超荷，或假设子连续谱与零之间有间隙。

## 命题

在九维中心变量 $x=C/R$ 的一个固定小开球 $O\Subset\{1<|x|<3\}$ 上取有限维系数空间 $V_0$。令 $T=-\Delta_x/2$，$a(x)=(\sqrt{3/2}|x|)^{-5}$，$A=A^*$ 为常矩阵。$J_R$ 把 $L^2(O;V_0)$ 一致有界地映到物理 Hilbert 空间。假设以下各项成立。

1. 对 $f\in C_c^\infty(O;V_0)$，$J_R f\in D(H)$，且

    $$
    H J_R f=R^{-2}J_R(T+R^{-3}aA)f+e_R(f),\qquad
    \|e_R(f)\|\le C R^{-5-\epsilon}\|f\|_{H^k}
    \tag{1}
    $$

    对某个 $\epsilon>0$ 和固定有限 $k$ 成立。常数允许依赖测试支撑所在的固定紧子集。
2. 若 $f,g$ 支撑于分离的固定紧集，则存在光滑实物理截断 $b_R$，$0\le b_R\le1$，$\|[Q,b_R]\|\le C/R$，使

    $$
    \|(1-b_R)J_R f\|+\|b_R J_R g\|
    \le C R^{-3-\eta}(\|f\|_{H^l}+\|g\|_{H^l})
    \tag{2}
    $$

    对某个 $\eta>0$ 和有限 $l$ 成立。在 $b_R$ 的导数支撑还要求 $J_R g$ 有相同小量，可以用稍大截断取得。
3. 有实有界物理乘子 $\widetilde a_R$ 保持 $D(Q)$，使对每个固定测试 $f,g$ 有

    $$
    \begin{aligned}
    &\|J_R(af)-\widetilde a_R J_R f\|=o(1),\\
    &R\langle J_R f,[Q,\widetilde a_R]J_R g\rangle
    \longrightarrow \langle f,-i\sum_j\kappa_j(\partial_j a)g\rangle .
    \end{aligned}
    \tag{3}
    $$

    $\kappa_j$ 为常 Hermitian 矩阵，$\{\kappa_i,\kappa_j\}=\delta_{ij}I$，$[A,\kappa_i]=0$。

则 $A=0$。换言之，在这些假设下，中心运动的五阶纯静态项不能单独有非零系数。此命题并不禁止同时存在其它同阶动量项的表示。

## 证明

由 (1) 和 $Q^2=H$，$\|QJ_R f\|\le C R^{-1}\|f\|_{H^{k+2}}$。令 $D_R=R J_R^*QJ_R$，仅作为测试函数间的对称形式使用。其分布核在紧集上一致有界。对于分离支撑，利用 (2) 将左输入分为 $b_R$ 和 $1-b_R$。在第一部分把 $Q$ 移至左侧，第二部分直接估计，得

$$
|\langle f,D_R g\rangle|\le C R^{-3-\eta}
\|f\|_{H^{l+k+2}}\|g\|_{H^{l+k+2}}.
\tag{4}
$$

这里可分别取 $g=0$ 和 $f=0$ 使用固定的两个支撑集及同一截断的界。由 (3) 及 $R\|QJ_R f\|=O_f(1)$，有分布核极限

$$
[D_R,a]\ \longrightarrow\ -i\sum_j\kappa_j(\partial_j a).
\tag{5}
$$

右边表示乘法算子。确实，在 $\langle QJ_R f,J_R(ag)\rangle-\langle J_R(af),QJ_Rg\rangle$ 中两次使用 (3) 第一行，剩下的就是第二行。

对 $u,v\in D(H)=D(Q^2)$，谱演算给出 $\langle Qu,Hv\rangle=\langle Hu,Qv\rangle$。取 $u=J_R f,v=J_R g$，代入 (1) 后乘 $R^3$，

$$
[D_R,T]+R^{-3}[D_R,aA]=O_{\mathcal D'}(R^{-3-\epsilon}).
\tag{6}
$$

(4)–(6) 的分布解释可直接由分离变量测试推出。在紧小方盒上插入光滑截断并将任意光滑紧支撑二变量函数作双 Fourier 级数，系数快速下降，而上面用到的固定 Sobolev 范数只按频率的固定幂次增长。在离开对角线的紧集上，可先有限分片到两变量支撑分离的方盒。这也证明 (5) 的弱极限对所有这类核测试成立。

对 (6) 取矩阵迹测试，令 $W$ 为任意与 $A$ 对易的常矩阵，用

$$
K(x,y)=\phi((x+y)/2)\chi(x-y),\qquad
\chi=1\ \text{于零附近},\qquad K\in C_c^\infty(O\times O)
$$

乘 $\operatorname{tr}(W\,\cdot)$。这里 $\phi$ 是支撑于更小球的任意测试。第一项按分布分部积分，得到 $(T_y-T_x)K$ 配对 $D_R$。这个函数支撑远离对角线，因为两次同中心求导相消，仅余中心与差变量的交叉导数，故由 (4) 是 $o(R^{-3})$。第二项利用迹循环性变为

$$
(a(y)-a(x))\operatorname{tr}(AW D_R(x,y))
=\operatorname{tr}(AW[D_R,a](x,y)).
$$

将 (6) 乘 $R^3$ 后取极限，由 (5) 得

$$
\int\phi(x)\sum_j\operatorname{tr}(AW\kappa_j)\partial_j a(x)\,dx=0.
$$

取 $W=A\kappa_i$，$i\ne j$ 时 Clifford 反对易给 $\operatorname{tr}(A^2\kappa_i\kappa_j)=0$，$i=j$ 时为 $\operatorname{tr}(A^2)/2$。选球内不恒为零的一项 $\partial_i a$，得到 $\operatorname{tr}(A^2)=0$，即 $A=0$。证毕。

## 对旧稿的交叉检查

检查对象是[旧单元第 106 批的全局基态列](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-global-ground-column.md)，下文使用其编号。该检验指出若接受所列局部构造性质和非零子基态，则旧稿的源估计与正压缩结论不相容，毋需相信此前所有批次。

* 在 GGC15 中代入 $R^{-9/2}f(C/R)$ 得 $J_R$。GGC16 给等距性。GGC3 取任一 $\gamma=5+\epsilon>5$ 正是 (1)。所声称的 $A=G\mathcal M G$ 只作用于子变量，在慢中心 Clifford 因子上为恒等。它是偶算子。
* (2) 是该列的物理局部性。取缩放中心坐标的较小和较大缓冲，按正规足点拉回，并在子块和快变量上取固定小锥宽缓冲。导数是 $O(1/R)$，故超荷交换子有同样界。GGC14 的有限 Gram、响应和子截断不移动中心。GGC13 中正规形的一阶演化在原坐标只有有界传播距离。其余图核在中心按带宽 $\Lambda\to\infty$ 截断，对相距固定倍 $R$ 的两端可任意次分部积分。有限个图核的乘积亦然，分离的两端之间必有一步移动至少固定倍 $R$。对精确 Gram 级数先按旧稿 GGC11–GGC13 的小参数 $O(R^{-(1-\alpha)/2})$ 截断到范数余项 $O(R^{-6})$，前面的乘积只有固定有限个核。所有非零有限项在稍宽的正规图内有物理表示，光滑快法向截断和子缓冲保证支持在其内部。等价地，可先对簇谱投影切片构造平滑足点邻域。这里用的是相隔宏观距离的局部性，不要求精确逆平方根本身有紧支撑核。
* (3) 可取 $\widetilde a_R$ 为 $a(|X|/R)$ 的光滑内外延拓，这里 $a(s)=(\sqrt{3/2}s)^{-5}$，在所取环带上保持原值。给出收敛所需的列精度。对固定慢测试，GGC13 的有界图修正趋于零，GGC14 中 $m^{-5}Y$ 的范数为 $o(1)$，$N\to I$，$T G\to G$。正规形一阶演化在固定光滑紧支撑子输入上由 Duhamel 公式趋于恒等，因为系数和一阶系数导数趋零，再由酉性及稠密性推广。故在 $L^2$ 中只须检查裸二次真空列。先截到固定子半径，最后用子态 $L^2$ 尾去掉截断。快真空有 $|y|=O_{L^2}(R^{-1/2})$，在正规图中 $X/R$ 趋近 $g(xT_{\rm col})g^{-1}$，$T_{\rm col}$ 是单位迹零块标量。于是乘子差为 $o(1)$。$R[Q,\widetilde a_R]$ 是一致有界的 Clifford 乘子，主值为 $-i\sum_j\theta(\Gamma^jv)\cdot(gT_{\rm col}g^{-1})\,\partial_j a(x)$。规范等变拉回后正是中心 $\kappa_j$，快真空的固定宇称只可能产生共同符号。压缩后仍满足所需 CAR，得 (3)。这一检验不要求对趋零的列差求导。

若采用 [OpenAI 的 $SU(2)$ 零模存在性](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026/paper.pdf)，$G\ne0$。[旧稿的基态 Ward 正号 (1)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-ground-cubic-ward.md) 主张 $G\mathcal M G\ge(659/8-19\sqrt{13})G>0$（在其像上）。命题排除了这些性质同时成立。[独立的混合交换子计算](correction.md)具体指出为何把单独的 $\mathcal M$ 用作物理残差会出错。上述推论对正能子态不能照搬，因为那时 $\|QJ_R f\|$ 通常为常数量级，(6) 的误差阶也随之改变。
