# 不微分模型的应力迹公式

采用[后验平方微分](slope.md)与[协方差单腿](leg.md)的候选输入。$H$ 另取外相容。真数据为 $Y=W+aX$，$a,b>0$。在半宽 $2R$ 的中心立方 $D_R$，用同一输入 $Y$ 计算

$$
 A_R(x)=aE_{a,D_R}[X(x)\mid Y],\qquad
 B_R(x)=bE_{b,D_R}[X(x)\mid Y],\qquad
 C_R(x,y)=b^2\operatorname{Cov}_{b,D_R}(X(x),X(y)\mid Y).
$$

第一项按真振幅，后两项按计算振幅。以下保留 $A_R$ 的下标，避免与 $H$ 的增长常数 $A$ 混淆。

## 结论

令 $f$ 为支在中心单位立方内的光滑实窗，$\int f=1$。取实光滑 $\chi$ 在半宽 $1/2$ 的立方恒一，在半宽一的立方外为零，$\chi_R(y)=\chi(y/R)$。定义

$$
 v_{R,x}(y)=\chi_R(y)(y-x),\qquad
 D_{R,x}=v_{R,x}(y)\cdot\nabla_y+
                           \tfrac12\operatorname{div}_y v_{R,x}(y).
$$

先固定 $a,b$，下式作为整体的极限存在，且与 $f,\chi$ 的选择无关，

$$
   V(a,b)=\lim_{R\to\infty} H\int f(x)B_R(x)
                         \int A_R(y) D_{R,x} C_R(x,y)\,d^3y\,d^3x .
                                                                    \tag{1}
$$

$D_{R,x}$ 只作用于模型协方差。用 $U$ 表[后验平方](square.md)。则

$$
 \boxed{\displaystyle
      H(\Theta_X)=\int_0^\infty
        \{3 U(ae^{-w},ae^w;0)+2 V(ae^{-w},ae^w)\}\,dw .}           \tag{2}
$$

两项分别绝对可积。$V$ 在近点可用空间弱导数，远处按 (1) 截断，未声称对 $y$ 的绝对积分可以先送 $R\to\infty$。在 [遍历对偶][dual] 的非尺度律情形，(2) 可取左侧为一。余下须排除该有号等式，尤其要控制计算模型协方差的空间伸缩项。

## 有界域内的白噪声等距换元

先给任一光滑速度 $v$，支在 $D_R$ 内且离边界至少二。记 $g_s$ 为其流。$U_s^v q=(\det\nabla g_s)^{1/2}\,q\circ g_s$ 为 $L^2(D_R)$ 的正交群，生成元 $D_v=v\cdot\nabla+\operatorname{div}v/2$。把模型信号 $X$ 改成 $U_s^v X$，仍保留原白噪声。因白噪声在此等距换元下不变，模型得分满足

$$
    B_{R,s}(Y)=U_s^v B_R(U_{-s}^v Y).
$$

令 $G(Y)=\int f B_R^2$，$P^H$ 是真报告的有号密度，$\gamma$ 是白噪参照。则

$$
 \left.\partial_s H\int f B_{R,s}^2\right|_{0}
    =-H\int (v\cdot\nabla f) B_R^2
       +E_\gamma\langle\mathbf D P^H,D_v\mathbf D G\rangle_{L^2}.
                                                                    \tag{3}
$$

第一项由换元后只剩 $f\circ g_{-s}$ 得到。第二项的正号来自 $G(U_{-s}^v Y)$ 的混沌核沿 $U_s^v$ 变化。确切地说，若第 $n$ 次混沌为 $I_n(G_n)$，则导数为 $I_n(\sum_{i=1}^n D_{v,i}G_n)$。对同阶 $P^H$ 配对，因对称性等于 $n n!\langle P^H_n,D_{v,1}G_n\rangle$，正是 (3) 的相应项。这里 $I_n$ 的范数平方取 $n!$ 倍对称核范数平方。由 [协方差单腿 (1)](leg.md) 的推论，$\mathbf D G(y)$ 在速度支撑内作 $y$ 的一阶导数仍平方可积，故混沌逐项有此弱导数。$\mathbf D P^H$ 也平方可积，按固定盒有界代表及提高真振幅的二阶密度界即可。上述配对级数由 Cauchy 绝对收敛。固定盒中的形变导数本身存在于白噪参照的 $L^2$，理由同 [后验平方微分 (3)](slope.md) 和该处的固定域论证。因此这里不必对未经磨光的白噪样本作空间微分。

## 真后验的替换

用外壳代表 $h_R$ 计算 $D_R$ 内的 $H$ 作用，外壳距 $D_R$ 至少 $cR$。记真报告密度为 $P$，$h_Y=E[h_R\mid Y]$。按 [报告估计 (4)][input]，

$$
 \frac{\mathbf D_y P^H}{P}
     =a E[h_R X(y)\mid Y]
     =h_Y A_R(y)+E_R(y),\qquad
   \|E_R(y)\|_{2}\le C_N A R^{3+\epsilon-N}                      \tag{4}
$$

于半宽 $R$ 的内盒。$a$ 固定为正，这里才使用真实后验的完整观测壳。取 $v(y)=\chi_R(y)y$，或 $v(y)=\chi_R(y)e_i$。由 [协方差单腿 (1)](leg.md) 的推论及每个单位立方的上界，$\|D_v\mathbf D G\|_{L^2(Y;L^2_y)}=O_f(R^{5/2})$。所以 (4) 的余项对 (3) 只贡献任意幂小量。由于 $\mathbf D_y G=2\int f(x)B_R(x) C_R(x,y)\,dx$，第二项化为

$$
      2 H\int f(x)B_R(x)
                  \int A_R(y)D_v C_R(x,y)\,dy\,dx                 \tag{5}
$$

加任意幂小量。将 $D_v$ 移入 $x$ 积分时，扣去 $b^2J$ 的核用 [协方差单腿 (1)](leg.md)，裸项用 $\nabla J\in L^1$ 和卷积估计。$H$ 在每个固定 $R$ 都有有界代表，故换序合法。

## 消去原点的选择

先将 (3) 用在 $v=\chi_R y$ 与 $f$ 上。由[后验平方微分稿的远速度消去](slope.md#去掉远速度)，左边在 $R\to\infty$ 时为 $V^{3/2}(a,b)$。速度截断和乘数截断相差的 $\tfrac12 y\cdot\nabla\chi_R$ 也支在远处，故无影响。首项趋于 $3U(a,b;0)$，因为 $B_R^2$ 的配对极限是常数体积密度。

再依次用 $v=\chi_R e_i$ 与窗 $x_i f(x)$ 作相同计算。此时左边趋零，因为完整平移的得分为零。首项的极限也为零，因为 $\int\partial_i(x_i f)=0$。因此可从前一个 (5) 减去这三份，误差趋零。所得正好是 (1) 中的中心 $x$ 伸缩，故

$$
                   V^{3/2}(a,b)=3U(a,b;0)+2V(a,b).               \tag{6}
$$

这同时证明 (1) 的存在性和所述独立性。代入[后验平方微分 (2)](slope.md) 得 (2)，绝对可积性分别用该稿 (1) 及[平方稿 (8)](square.md)。所有这些极限的次序是先固定正振幅求 (1)，再沿 $w$ 积分。

## 校验

若 $X$ 有尺度维数 $\Delta$，则模型 $U_s X$ 的全空间均匀伸缩只把振幅乘 $e^{(3/2-\Delta)s}$。此时 (6) 左边恰为 $(3/2-\Delta)\partial_{\log b}U(a,b;0)$。虽然 (2) 的左边为零，(6) 右侧在错配振幅上不必逐点为零。在一般切线上直接把模型坐标伸缩换成改变振幅，正是尚未得到的输入。

[input]: ../information/input.md
[dual]: ../../20261211-scale-rigidity/mirror/dual.md
