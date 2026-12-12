# 三矩阵乘子和单轴加权的二次项

这一节将二次超荷看成**标量三矩阵乘子**的超荷导数。它也给出一个只含二次项的单轴自旋交换子。将三个指标的次序固定后，以下所有等式使用[旋转定义](rotation.md#算符与空间)，实颜色括号写为 $F_{ij}=[x_i,x_j]_{\mathfrak k}$。避免把标量三次乘子和[剪切中心矩](moment.md) 的能量权混同。

## 三个方向上的恒等式

固定 $k$，取依赖 $X_k$ 的光滑规范不变实标量 $\phi$，记 $f=\nabla\phi$、$H=D^2\phi$，都只对第 $k$ 轴的无迹颜色变量求导。定义
\[
 \mathcal B_{ijk}(f)=f\cdot F_{ij},\qquad
 M^{lm}_\alpha(H)=-\sum_{a,b}(\theta^a)^t\gamma^{lm}e_\alpha
                         H_{ab} F_{lm}^b .
\]
三个指标互异。$M^{lm}$ 对交换两指标不变。取 $\phi=|x_k|^2/2$ 时，$H=I$，$\mathcal B_{ijk}=x_k\cdot F_{ij}$ 是全反对称三形式。物理核上
\[
 \boxed{\quad
   M^{ij}_\alpha(H)+M^{jk}_\alpha(H)+M^{ki}_\alpha(H)
     =-i\sum_\delta [Q_\delta,\mathcal B_{ijk}(f)]\,
                                     \gamma^{ijk}_{\delta\alpha} .
 \quad} \tag{1}
\]
证明用 $[x_j,f]_{\mathfrak k}=H F_{jk}$，来自颜色协变性。在 $k,i,j$ 三个方向，乘子的梯度分别为 $H F_{ij}, H F_{jk}, H F_{ki}$。由 $\gamma^k\gamma^{ijk}=\gamma^{ij}$ 以及循环换序得 (1)。因此
\[
 M_\alpha=-\tfrac i7\sum_{i<j<k,\delta}
                [Q_\delta,\mathcal B_{ijk}]\gamma^{ijk}_{\delta\alpha}.
 \tag{2}
\]

另有二费米的等式。记
\[
 S_I(H)=\tfrac i4\sum_{a,b}H_{ab}(\theta^a)^t\gamma^I\theta^b,\quad
 C_\rho(f)=\sum_a f_a\theta_\rho^a,\quad
 U(L)=\tfrac1{16}\sum_{\rho,\delta}L_{\rho\delta}
                          \{Q_\delta,C_\rho(f)\}.
\]
这里 $|I|=2,3$。由 CAR 得
\[
 \begin{aligned}
 U(\gamma^{ij})&=-\mathcal B_{ijk}(f)+\tfrac14 S_{ijk}(H),\\
 U(\gamma^{ijk})&=\tfrac14 S_{ij}(H),\\
 U(-\gamma^k\gamma^{ijl})&=\tfrac14 S_{ijl}(H)
                  \qquad(l\not\in\{i,j,k\}) . \tag{3}
 \end{aligned}
\]
核对最后一行，$L=-\gamma^k\gamma^{ijl}$ 对称，与一、二伽马正交，微分项为 $-i(\theta^a)^t\gamma^k L^t\theta^b H_{ab}/16$。因此得到 $S_{ijl}(H)/4$。另两行 $L$ 斜对称，$-\gamma^k L^t$ 分别为 $\gamma^{ijk},\gamma^{ij}$。这些计算中 $L$ 的缩并按实矩阵元进行，未用复共轭的伽马基。

## 加权的纯二次交换子

取 $k=9$，令 $\mathcal I$ 是所有二、三指标集。按 $I$ 为横向两指标、横向三指标、含九的三指标、含九的两指标，依次置权 $a_I=3,2,1,0$。有
\[
 \boxed{\quad i\sum_{I,\beta}a_I\gamma^I_{\alpha\beta}
                    [Q_\beta,S_I(H)]
   = 28\sum_{i\le8}M^{i9}_\alpha(H)
                 +4\sum_{i<j\le8}M^{ij}_\alpha(H) .\quad} \tag{4}
\]
$H$ 只假设是单轴 Hessian，无需在谱隙上常值。

先对所有动量取对称次序。此时未对 $H$ 微分的四类系数按[自旋交换子](spin.md#直接恒等式) 算 $\sum \gamma^I L\gamma^I$，尚未乘 $-1/2$，依次为下表。

| $L$ | 横向二 | 横向三 | 含九的三 |
| --- | ---: | ---: | ---: |
| $\gamma^9$ | $-28$ | $56$ | $-28$ |
| $\gamma^i$ | $-14$ | $14$ | $14$ |
| $\gamma^{i9}$ | $-14$ | $-14$ | $14$ |
| $\gamma^{ij}$ | $-4$ | $4$ | $-4$ |

其中 $i,j$ 横向互异。每项由交集大小和 $\gamma^I$ 的平方是 $-I$ 得出，最后按 $3,2,1$ 求和，动量系数为零。

剩下的项由 $\partial_c H_{ab}$ 乘反对称化的三个费米子给出。因三阶张量完全对称，只需核对
\[
 \sum_I a_I \gamma^I\wedge(\gamma^9\gamma^I v)=0
 \qquad(v\in\mathbb R^{16}) .
\]
把斜矩阵视为二形式。设 $\gamma^9 v=\epsilon v$。横向二、三两类的
$\sum\gamma^I\wedge(\gamma^I v)$ 相同，记为 $A$，这是[单轴循环式 (4)](axis.md#恒等式)。含九的三指标那一类的和为 $-A$。事实上在 $v$ 所在手性上的纯三形式部分为零，由[九维旋转四级消失](rotation.md#算符与空间) 限制到这一手性再缩并 $v$ 得出，含九的两指标在同手性上本来为零。余下部分有两个另一个手性的指标和一个本手性的指标，$\gamma^{ij9}$ 的两个因子较 $\gamma^{ij}$ 多出两个相反的符号。补回 $\gamma^9$，三类之和为 $\epsilon(3A-2A-A)=0$，证得 (4)。

由 (3) 第一行，可见只把 (4) 中的二、三指标旋转换成超荷插入仍留下 $\mathcal B(f)$。尤其右侧是 (1) 对所有 $i<j\le8$ 求和再乘四。因而在同能迹上，(4) 和 (3) 中出现的同一个三矩阵响应不能作为两项独立条件来计数。

## 去掉支撑条件

由[绝对三矩阵界 (1)](locality.md#命题)，$\mathcal B_{ijk}$ 的绝对值在 $D(h_N)$ 上有界，按图范数的二次型意义。压到 $\Pi_q=\mathbf1_{[0,q^2]}(h_N)$ 后，记 $B_{ijk}=\Pi_q\mathcal B_{ijk}\Pi_q$。对任意有限 $q$，有
\[
 \boxed{\quad
 \Pi_q \mathfrak m_\alpha\Pi_q=
  -\tfrac i7\sum_{i<j<k,\delta}
          [Q_\delta|_{\Pi_q},B_{ijk}]\gamma^{ijk}_{\delta\alpha}.
 \quad} \tag{5}
\]
对谱带中两列同时乘半径 $R$ 的紧开关，用 (2)。左侧按[自旋形式](spin.md) 收敛。超荷未打在截断上的各项由绝对三矩阵界和支配收敛得到，超荷像本身仍在同一谱带。超荷打在截断上的各项至多为 $C/R$ 乘两侧绝对三矩阵平方根范数的乘积。局部计算可用光滑核逼近。这说明 (5) 是原始物理算符上的等式，无需假设 $\mathcal B_{ijk}$ 将谱带映入 $L^2$。

## 原子上的非零三次响应

记 $E=q^2>0$，$W$ 是[完整旋转超多重态](rotation.md#算符与空间)，$\Gamma_\alpha$ 为输入归一化超荷。取 $R_I=i\Gamma^t\gamma^I\Gamma/8$，$I$ 为任意三指标。则
\[
 \boxed{\quad
 \tau(R_I[\mathcal B_J]_W)=\tfrac1{36}\delta_{IJ},
 \qquad
  \sum_{i<j<k}\langle|\mathcal B_{ijk}|^2\rangle_W
                     \ge \tfrac7{54} .
 \quad} \tag{6}
\]
平方矩允许为无穷。核对第一式，将 (5) 再压到 $W$，左乘 $\Gamma_\alpha$ 取迹，在 $\alpha$ 上平均。由[同能恒等式](diagonal.md#同一原子)，左端是 $q/3$。对任一三指标，有
\[
 -\frac i{16}\sum_{\alpha,\delta}\gamma^I_{\delta\alpha}
      \tau(\Gamma_\alpha[\Gamma_\delta,B])=\tau(R_I B)
\]
由迹循环和反对称性即得。因此对角和为 $7/3$。不同三指标的交叉项为零，可以将一个只出现一次的轴与一个未出现的轴同时反号。各对角值相同，由 $84$ 个方向均分即得。与[二、三指标自旋归一化](fermion.md#输入自旋的校准) 同理，$\tau(R_I^2)=1/2$，由 Cauchy 得平方矩之和至少 $84\cdot 2/36^2=7/54$。

## 尺度与轴方向的差异

取[有界余场](locality.md#有界余场) $f_L=I_{\rm map}-G_L$，记
\[
 H_e(x)=Df_L(X_e),\qquad
 X_e=\sum_m e_m X_m,\qquad e\in S^8 .
\]
这是无迹颜色空间的对称算符。对实三形式 $T$，$S_T,\mathcal B_T,R_T$ 表示按升序坐标的线性组合，$P_eT=e\wedge\iota_e T$ 为含 $e$ 分量的正交投影。对 $0<q\le1,\ L\ge(C N)^C$，
\[
 \boxed{\quad
  \|\Pi_q(S_T(H_e)-4\mathcal B_{P_eT})\Pi_q\|
       \le C |T|\big(N^{3/2}qL+P_N L^{-1/2}\big).
 \quad} \tag{7}
\]
确实，先把 $e$ 转到第九轴，再将 (3) 用于 $f_L$。乘子 $C_\rho(f_L)$ 的点态范数至多 $C N^{3/2} L$，故其与超荷的反对易子压到谱带后至多 $C N^{3/2} q L$。紧截断的极限同上。有 $e$ 的三指标使用 (3) 第一行和[截去远隔谱组 (2)](locality.md#命题)；无 $e$ 的三指标使用 (3) 第三行。相加得到 (7)。

特别地，在上述原子上有
\[
 \left|\tau(R_{T'}[S_T(H_e)]_W)
             -\tfrac19\langle T',P_e T\rangle\right|
   \le C|T||T'|(N^{3/2}qL+P_N L^{-1/2}).
 \tag{8}
\]
所以若两项误差都足够小，取 $T=T'$ 为单位坐标三形式，$e$ 为其一个轴，$e'$ 为垂直轴，两个加权自旋配对就必须相差接近 $1/9$。这与未加权的三指标自旋均值 $-1/9$ 不同。差异要求在一整段尺度上存在对切片方向敏感的响应。现有秩多项式决定了 (8) 直接有用的能量范围，尚未覆盖 $q\asymp N^{-1/2}$。
