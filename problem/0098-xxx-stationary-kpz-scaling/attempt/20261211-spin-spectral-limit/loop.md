# 两快度矩形的布朗环行列式

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导。这里先消去 [射影积分](projective.md) 式 (9) 的点合流与小半径极限。余下的是两个互相独立的三维标准布朗运动以及一个正的 Fredholm 行列式权。没有将两组真实的射影坐标视为独立。

## 结论

给定不同的实数 $x,y$、非负实数 $s,t$，记 $d=x-y$，
\[
 K_d(s,t)=\int (1-e^{-is p_x})(1-e^{it p_y})\,d\mathfrak m .
\]
取独立的三维标准布朗运动 $W,\widetilde W$。定义 $SL_2(\mathbb C)$ 矩阵函数 $M_{x,s}(w),\widetilde M_{y,t}(w)$，第二个相应换坐标和驱动，
\[
 dM_{x,s}(w)=M_{x,s}(w)
  \sum_{a=1}^3\frac{-i\sigma^a}{2(w-x)}\circ dW_s^a,\qquad M_{x,0}=I .
 \tag{1}
\]
实轴外也按三个**实**噪声作 Stratonovich 积分。这是关于 $w$ 的随机全纯函数，定义域为去掉 $x$ 的黎曼球，$M_{x,s}(\infty)=I$，$M_{x,s}(\bar w)^\dagger=M_{x,s}(w)^{-1}$。对 $w=y$ 为中心、半径 $0<r<|d|$ 的正向圆周，$T(g)$ 表示向量 Hardy 空间上以矩阵环 $g$ 作乘法再投到非负 Fourier 次数的 Toeplitz 算子。定义
\[
 \begin{split}
 \mathcal T(B,L)&=\det\nolimits_{\rm Fr}
   \big[T(B)^{-1}T(BL)T(L)^{-1}\big],\\
 \mathcal Z&=\mathcal T(M_{x,s}^{-1},\widetilde M_{y,t})^{-2}.
 \end{split}
 \tag{2}
\]
$B$ 在闭圆盘内、$L$ 在闭外域全纯可逆，均在圆周有延拓。则
\[
 \boxed{\displaystyle
 \mathcal Z>0,\qquad \mathbb E\mathcal Z=1,\qquad
 K_d(s,t)=\mathbb E\big[\mathcal Z W_s^3\widetilde W_t^3\big].}
 \tag{3}
\]
在密度 $\mathcal Z$ 下两个环及相应的各自端点组成的两组变量保留各自边缘。可以把右侧的 $W_s^3\widetilde W_t^3$ 换成 $W_s\cdot\widetilde W_t/3$。圆周半径的选择不影响结论。

## 有限有理环

在 [射影积分](projective.md) 中取两组互异点 $I,J$，第一组及其共轭在圆周外，第二组及其共轭在圆内。记相应有理乘积为 $G_I,G_J$，$D_I=\det G_I$，$D_J=\det G_J$。用两组各自的射影律作独立输入。真实联合律相对这一独立律的密度，按该文式 (1) 恰为
\[
 \frac{\det C_{I\cup J}}{\det C_I\det C_J}
 \left(\frac{\det K_{I\cup J}}{\det K_I\det K_J}\right)^{-2}.
 \tag{4}
\]
这里 $K$ 表示射影 Gram 矩阵，$C$ 为标量 Cauchy 矩阵。现在证明
\[
 \boxed{\displaystyle
 \frac{\det K_{I\cup J}}{\det K_I\det K_J}
       =\mathcal T(G_I^{-1},G_J),\qquad
 \frac{\det C_{I\cup J}}{\det C_I\det C_J}
       =\mathcal T(D_I^{-1},D_J).}
 \tag{5}
\]

记 Hardy 正、负投影为 $P_+,P_-$，常数在正侧。令 $L=G_J$，写
\[
 E f=(v_j^\dagger f(z_j))_{j\in J},\qquad
 R c=-i\sum_{j\in J}\frac{v_j c_j}{w-\bar z_j}.
\]
$E$ 有界，$R$ 的像在负侧。由 $L$ 在外域全纯可逆，$T(L)^{-1}=T(L^{-1})$。给定正侧 $f$，令 $g=T(L)^{-1} f$。则
\[
 Lg=f+R K_J^{-1}E f .
 \tag{6}
\]
事实上 $P_- Lg$ 的部分分式只含 $\bar z_j$ 的单极点，留数方向为 $v_j$。在盘内各 $z_j$ 用 $v_j^\dagger L(z_j)=0$，得到 $Ef-K_J c=0$。对多项式先证再由有界性延伸。置 $B=G_I^{-1}$。由 (6)，(2) 内的算子等于
\[
 I+T(B)^{-1}P_+ B R K_J^{-1}E.
\]
用有限秩行列式交换次序。$P_+$ 作用在 $B(w)v_j/(w-\bar z_j)$ 上时只须把分子中的 $B(w)$ 换为 $B(w)-B(\bar z_j)$，所以
\[
 \big(K_J+E T(B)^{-1}P_+ B R\big)_{ij}
 =C_{ij}\,v_i^\dagger B(z_i)^{-1}B(\bar z_j)v_j .
\]
由于 $G_I(\bar z_j)^{-1}=G_I(z_j)^\dagger$，这正是 [射影积分](projective.md) 式 (7) 的 Schur 补。除以 $\det K_J$ 即为 (5)。单分量、全部 $v_j=1$ 时证明逐字适用，给出标量式。

## 去掉标量

设 $M_I=D_I^{-1/2}G_I,\ M_J=D_J^{-1/2}G_J$。取各自无零点区域内的全纯平方根，第二个在无穷远取值一。则 (4) 等于
\[
 \mathcal T(M_I^{-1},M_J)^{-2}.
 \tag{7}
\]
给出 Toeplitz 行列式的标量分解证明，以免在小半径极限中留下发散的纯相位。

将圆周变为单位圆。内侧全纯可逆的 $B$ 和外侧全纯可逆的 $L$ 的 Fourier 系数在对应方向指数衰减。$T(BL)-T(B)T(L)=P_+B P_-L P_+$ 为迹类，由两个 Hilbert–Schmidt 因子的乘积即可看出。因此 (2) 的行列式有定义，且在环带上一致全纯收敛及相应逆收敛下连续。对内侧标量 $a=e^f$，$f=\sum_{n\ge0}f_n\zeta^n$，有
\[
 \mathcal T(aB,L)
 =\mathcal T(B,L)\exp\left(\sum_{n\ge1}n f_n(\log\det L)_{-n}\right).
 \tag{8}
\]
确实 $T(aBL)=T(BL)T(a)$，因 $a$ 为标量可移到最右。$T(a)$ 与 $T(B)$ 交换，故新增因子为
$\det_{\rm Fr}[T(a)^{-1}T(L)T(a)T(L)^{-1}]$。这一分解通过把原行列式内的 $I+$ 迹类算子用 $T(a)$ 相似变换，再乘上述交换子得到，未假设 $T(BL)$ 可逆。令 $A=T(f)$，$A'=T(L)A T(L)^{-1}$，二者之差为迹类。对 $e^{-uA}e^{uA'}$ 的 Fredholm 行列式作对数微分，利用迹的相似不变性得到 $\operatorname{tr}(A'-A)$。对单项 $\zeta^n$，写 $S$ 为单边移位，
\[
 \operatorname{tr}(T(L)S^nT(L)^{-1}-S^n)
 =\sum_{k=1}^n k\,\operatorname{Tr}\big(L_{-k}(L^{-1})_{-(n-k)}\big)
 =n(\log\det L)_{-n}.
\]
第一式的和来自 $[(S^*)^k,S^n]$ 的边界项，$k>n$ 时乘外侧算子不贡献对角。第二式是外侧变量 $\zeta^{-1}$ 的幂级数对数导数。指数衰减允许逐项求和，得到 (8)。取伴随把内、外互换，得到外侧标量乘法的相同公式。

对两个行列式均为一的矩阵环，任一侧单独乘标量不改行列式。两侧都乘标量 $a,l$ 时，新增因子是 $\exp(2\sum_{n\ge1}n(\log a)_n(\log l)_{-n})$。代入 $a=D_I^{-1/2},l=D_J^{1/2}$，就是 (5) 中标量行列式的正平方根。事实上在圆心为实数的圆周上，$D(\bar w)^*=D(w)^{-1}$ 使解析对数的每个非零 Fourier 系数为纯虚数，故指数中内、外系数的乘积为实数。式 (7) 即使只用平方也消去分支。

## 非零性

对本篇实轴酉的环，取 $B=M^{-1}$、$L=\widetilde M$，其中 $M,\widetilde M$ 分别在闭内域、闭外域全纯可逆并满足 $M(\bar w)^\dagger M(w)=I$ 和同类等式。则 $T(BL)$ 没有核。事实上若 $T(BL)f=0$，可写 $BL f=h$，其中 $f$ 为正侧、$h$ 为负侧边界值。于是 $L f=M h$。在圆内构造标量 $f(\bar w)^\dagger f(w)$，在圆外构造 $h(\bar w)^\dagger h(w)$。由实轴酉性两者在圆周的 $L^1$ 边界值相同，因圆心实且反射保圆。前者只有非负 Fourier 次数，后者只有严格负次，故均为零。令 $w$ 在盘内实轴上取值即得 $f=0$。由于 $T(BL)$ 被两个可逆算子夹后为恒等加迹类，它也满射，(2) 中的行列式非零。

## 独立边缘的布朗极限

取 $I$ 的每个点趋于 $x+i\xi$，$J$ 的每个点趋于 $y+i\xi$，先固定 $\xi$ 和有限个槽，$\xi$ 充分小。各组独立输入的自然坐标是其内部按顺序的独立单位球面向量 $n_j$，由 [射影积分](projective.md) 式 (4)。因 (7) 在独立输入上只涉及有理矩阵乘积，可将每个乘积在点合流后直接使用。固定长度下方向空间紧，行列式连续且无零，因而 (7) 作为密度的归一和各自边缘均传到合流后。这一步避开了在退化的 Gram 矩阵中直接求逆。

取 $I$ 槽数为 $s/(4\xi^2/3)$ 的最近整数。每个归一化后因子为
\[
 \frac{I-i\xi\,n\cdot\sigma/(w-x)}
      {\sqrt{1+\xi^2/(w-x)^2}}
 = I-\frac{i\xi\,n\cdot\sigma}{w-x}
       -\frac{\xi^2 I}{2(w-x)^2}+O(\xi^3).
\]
在任意避开 $x$ 的紧集上，右端展开及平方根的选择一致。令 $\Delta W=2\xi n$，$dt=4\xi^2/3$，故 $\mathbb E\Delta W=0$、$\mathbb E(\Delta W^a\Delta W^b)=\delta_{ab}dt$。上式二次项恰为 (1) 的 Itô 漂移 $-3I\,dt/(8(w-x)^2)$。因此整个乘积及 $\mathcal Q_I=\sum\Delta W$ 联合趋于 $(M_{x,s},W_s)$。

给出所需收敛的细节。任取有限个 $w$，把矩阵实虚部和 $\sum\Delta W$ 看作同一向量。有限步增量为线性系数乘共同 $\Delta W$，加上述线性漂移及有界于 $C\xi^3$ 倍当前矩阵范数的余量。任意固定有限时间上各矩阵的二、四阶矩一致有界，因为一次条件展开的一次项均值为零，高阶项最多使矩乘 $1+C\xi^2$。可先把每个因子的 $\Delta W$ 逐个替换为同方差的独立高斯增量，并用同一线性 Itô 步。对有界三阶导数测试，固定该位置前后的独立矩阵乘积后作 Taylor 展开，一、二阶矩匹配使单步期望差至多 $C\xi^3$，使用了前后乘积的四阶矩一致界。共 $O(\xi^{-2})$ 步，故误差趋零。高斯线性 Itô 离散的均方收敛由 Itô 等距和线性 Lipschitz 系数的离散 Grönwall 不等式得到。

对任意避开极点的紧集，外扩一圈仍可用统一二阶矩界。由圆盘均值不等式和有限覆盖，紧集上确界的平方期望有界，Cauchy 估计同时给出等度连续的紧性。故上述有限维联合收敛提升到局部一致的全纯函数收敛（依分布），可取包括所选圆周的一条闭环带。无穷远用坐标 $1/(w-x)$。行列式为一及实轴酉性由有限乘积继承。这也构造了 (1) 的全纯版本。第二组完全相同，独立性保留。

## 密度的一致可积性

仅有行列式的依分布收敛不足以断言 (3)。给出在此所需的熵估计。设联合密度相对独立边缘为 $\mathcal Z_\xi$。在相异点时有
\[
 \mathbb E_{\rm ind}\mathcal Z_\xi\log\mathcal Z_\xi
 =\sum_{i\in I,j\in J}
    \left[u_{ij}\coth(u_{ij}/2)-2\right],
 \qquad
 u_{ij}=-\log\left|\frac{z_i-z_j}{z_i-\bar z_j}\right|^2 .
 \tag{9}
\]
确实 [射影积分](projective.md) 式 (6) 在独立顺序球的坐标中每一步的对数 Jacobian 是
$\log|\det G_{<j}(z_j)|^2+4\log\|G_{<j}(z_j)^{-\dagger}s_j\|$
（$s_j$ 取单位代表）。由各槽独立且各向同性，计算范数对数的期望时每个因子给出的平方范数增量乘数为 $1+(e^u-1)r$，$r$ 条件均匀于 $[0,1]$。其对数均值为 $u/(1-e^{-u})-1$。所以一对的总贡献为 $-u+2(u/(1-e^{-u})-1)$。从全体相对独立球的熵中减去两组内部各自的熵，只余跨组的 (9)。固定有限个槽取合流由上一节的紧性及非零性直接成立。

合流后 $u=\log(1+4\xi^2/d^2)$，而 $u\coth(u/2)-2=u^2/6+O(u^4)$。槽数分别为 $s/(4\xi^2/3),t/(4\xi^2/3)$ 取整，所以 (9) 的极限为 $3st/(2d^4)$。特别地密度一致可积。全纯函数收敛和非零性给出 $\mathcal Z_\xi\Rightarrow\mathcal Z$，故 $\mathcal Z$ 为严格正的实数且有期望一，乘任意有界连续测试可传极限。各自的边缘保持原来的布朗律。在加权概率下两个端点的乘积仍一致可积，因为各自四阶矩由边缘一致控制。于是 (2) 的权乘端点内积可取极限。由 [射影积分](projective.md) 式 (3) 及极化，即得 (3)。这里只用熵的上界，未将极限熵无条件等同于 (9) 的极限值。

## 余下渐近

写 $h>0$，$s=t/(2h)+x/2,r=t/(2h)-x/2$。由 [射影积分](projective.md) 式 (8)–(9)，
\[
 \boxed{\displaystyle
 \mathcal G(x,t)
  =\lim_{h\downarrow0}
      \big[s+r-2 h^2 K_1(s/h^2,r/h^2)\big].}
 \tag{10}
\]
这里用了平移与膨胀，交换快度差的符号对矩形均值无影响，这也可在球面门中同时反转全部初始向量并取相反的 $d$ 来看。(3) 与 (10) 只需两个固定极点的随机全纯矩阵，原题还要求求出大时间对角带中的首个非抵消项，并比对指定的函数。
