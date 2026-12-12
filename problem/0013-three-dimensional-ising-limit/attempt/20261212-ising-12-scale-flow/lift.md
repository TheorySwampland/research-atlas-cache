# 高角动量的强插值与投影余量

Lacia，ising-12。采用[横向大推进 (1)–(5)](strip.md)、[角谱极限 (1)–(5)](packet.md)、06 [外正则截锥交 (1)](../20261211-c4-06-exterior-response/disk/intersection.md)、[条带 Hardy 交 (1)–(6)](../20261211-c4-06-exterior-response/disk/hardy.md)及其候选前提。后两稿所读 Git 对象为 098cc302、c4cf6314。仍在固定三维单位键最近邻精确临界零场无限自由态的任一实际磁切线上。目标是识别角谱稿 (1) **左端**与真实高角动量读数之间可能的差。即使左端取等，离 C 也还有一步。

## 记号与结论

在 $-\pi<\Im z<0$ 的物理 Hilbert 空间值 Hardy 空间 $\mathscr H$，范数取两边 $ds$ 的平方和。置 $z_0=-i\pi/2$，$k_0$ 为标量内点评价核，$N_0=\|k_0\|^2$，$\beta$ 为在 $z_0$ 唯一有单零的标准 Blaschke 因子。沿用条带稿的 $A_{\pm,R}=cL_R Q_\pm L_R^*\to A=Q_y/4$，令
$$
   B_{+,R}(z)=e^{i e^{-z}A_{+,R}},\qquad
   B_{-,R}(z)=e^{-i e^z A_{-,R}},\qquad
   B(z)=e^{i(e^{-z}-e^z)A}.
$$
省去的常值右酉不改变乘法值域。令 $P_R$ 为到 $B_{+,R}\mathscr H\cap B_{-,R}\mathscr H$ 的投影，$P$ 为到 $B\mathscr H$ 的投影。$U_R$ 按条带稿取值，下文先取 06 两份盘相同的半径，所以 $P_R$ 的像为 $U_R\mathscr H$。

任取角谱稿 (4) 的有限和 $\eta=\sum_j z_j\eta(t_j)$，$t_j>0$，令 $h_R=\sum_j z_j h_R(t_j)$，于是 $U_R(z_0)h_R=\eta$。本页构造一枚**固定**的 $v_\eta\in B\mathscr H$，使
$$
 \boxed{\quad
        \|h_R\|^2=\|e^{2A}\eta\|^2+
                     N_0\,\|(1-P_R)v_\eta\|_{\mathscr H}^2+o(1).
       \quad}                                                       \tag{1}
$$
这要求 $R\to\infty$，不替换为格点极限。若 06 条带稿 (6) 中的谱堆积能在所有 $v_\eta$ 上排除，则角谱稿 (1) 左端取等。无须对 $U_R(z_0)$ 的最小奇异值给出下界。

## 复杂时间点的一个指数域

在光轴 $n$ 的标架，用对称矩阵 $Z=\left(\begin{smallmatrix}u&x\\ x&v\end{smallmatrix}\right)$ 表示复时空点，$u=t-n\cdot\mathbf x,\ v=t+n\cdot\mathbf x$，$x$ 是横坐标。取 $\Im Z>0$，记 $W=-Z^{-1}$，用 $E_{11}$ 表第一坐标投影。若 $\lambda\ge0$ 且
$$
                         \Im W-\lambda E_{11}>0 ,
$$
则
$$
              \Psi(Z)\in\operatorname{Dom}e^{\lambda Q_n}.          \tag{2}
$$
所得范数至多按 $1+\|W\|+\lambda+\|(\Im W-\lambda E_{11})^{-1}\|$ 的某个固定幂增长。$Q_n$ 按正向 $v$ 的光荷规范。

为证明，置
$$
       \begin{pmatrix}a&d\\ d&e\end{pmatrix}
          =\Im\begin{pmatrix}-1/u&x/u\\x/u&v-x^2/u\end{pmatrix}.
$$
这份实矩阵减 $\lambda E_{11}$ 后仍为正定。事实上括号中的矩阵为
$$
    \begin{pmatrix}
        W_{11}-W_{12}^2/W_{22}&-W_{12}/W_{22}\\
        -W_{12}/W_{22}&-1/W_{22}
    \end{pmatrix}.
$$
其虚部是在 $\Im W$ 上以列向量 $(1,-W_{12}/W_{22})^T,(0,-1/W_{22})^T$ 作 Hermitian 合同。第一投影不变。该换元、其逆和 $1/|u|$ 的代价均至多为上述多项式。

从 t16w [单磁波 (1)](../20261211-conformal-locality/light/scalar.md)的动量公式对横动量作酉逆 Fourier 变换。在光向动量 $b>0$ 与横位置 $Y$ 上，外部振幅模与内部波分别为
$$
      \sqrt{2b/|u|}\,
       \exp[-b(aY^2+2dY+e)],\qquad u_\zeta=J[e^{-M^2/(4\zeta)}],
                    \quad\zeta=ib/u .
$$
这里 $\Re\zeta=ab$。置 $s=(a-\lambda)b>0$，$w=(\zeta/s-1)/i$，于是 $\Im w\le0$。按照[纤维收缩 (2)](cone/fiber.md#固定一个动量的收缩)，
$$
       \|e^{\lambda b\kappa}u_\zeta\|
          \le |o_s(w)|\le C\sqrt{g(s)}(1+|w|)^{\delta_+}.
$$
第二式在实轴由滑动幂给出，半平面用 $\log|1+iw|$ 的 Poisson 表示。$1+|w|$ 与 $b$ 无关，仍是多项式代价。外部乘上 $e^{\lambda bY^2}$ 后两元二次型严格正，故平方以 $db\,dY/b$ 积分至多为多项式乘 $\int_0^\infty b^{-1/2} g((a-\lambda)b)e^{-c_0 b}\,db$，$1/c_0$ 仍是多项式代价。滑动幂得所需结论。

## 同时属于两份值域的插值

仍以 $u_y,v_y$ 为光坐标。若 $Q_n$ 的方向 $n$ 在这张平面为 $(n_x,n_y)$，第一投影在这张矩阵坐标下表示为
$$
                   D(n)=\frac12\begin{pmatrix}
                          1+n_y &-n_x\\-n_x&1-n_y
                              \end{pmatrix},
$$
即 $\operatorname{tr}(D(n)Z)=t-n\cdot\mathbf x$。令 $n_{\pm,R}$ 为[条带稿 (5)](strip.md#共向极限)中的两个转过的方向，$\ell=\log R$，定义
$$
       D_\pm=\frac{\cosh\ell}{2R}D(n_{\pm,R}),\qquad
       D_++D_-=\operatorname{diag}(1/2,1/(2R^2)).
$$
故对每个固定 $t>0$，一切充分大 $R$ 有
$$
 \begin{aligned}
       C_R&=\operatorname{diag}(1,1/t)-D_+-D_->0,\\
       W_R(z)&=i C_R+e^{-z}D_+-e^z D_-,\\
       Z_R(z)&=-W_R(z)^{-1},\qquad
       F_{R,t}(z)=e^{-z^2-\pi^2/4}\,\Psi(Z_R(z)).
 \end{aligned}                                                     \tag{3}
$$
在中点 $W_R(z_0)=i\operatorname{diag}(1,1/t)$，故 $F_{R,t}(z_0)=\eta(t)$。在 $z=s-i\theta$，$0\le\theta\le\pi$，有
$$
             \Im W_R(z)=C_R+\sin\theta\,(e^{-s}D_++e^sD_-).
$$
因此用 (2) 分别在 $n_{+,R}$ 和 $n_{-,R}$ 的标架上消去 $B_{\pm,R}$，各自的逆作用均有定义，范数至多为 $C_t e^{-s^2+C_t|s|}$。确实 (2) 需要减掉的正矩阵正好是相应的一个加项。先对生成元作有界谱截断，按内紧一致上盖及谱穷尽，逆乘后的函数在带内全纯，在两边给出 Hardy 边值。故
$$
          F_{R,t}\in P_R\mathscr H,\qquad
          F_{R,t}\longrightarrow F_t
                               \quad\text{在 }\mathscr H\text{ 中强收敛}. \tag{4}
$$
后者由 (3) 在两边逐点强收敛及同一支配即可。$F_t$ 直接取 $D_+=D_-=E_{11}/4$。在此极限，(2) 可以一次减去两项之和，所以 $F_t\in B\mathscr H$。这一步只对共向的极限使用同时反解。

## 不用最小奇异值

取 $F_R=\sum_j z_j F_{R,t_j}$，$F=\sum_j z_j F_{t_j}$。定义
$$
          F_*=\frac{k_0}{N_0} B e^{2A}\eta,\qquad
          v_\eta=\frac{F-F_*}{\beta}\in B\mathscr H .               \tag{5}
$$
后者因 $B(z_0)=e^{-2A}$ 单射，提取 $B$ 后差在中点为零。标量内点零因子可在 Hardy 空间等距除去，由圆盘换元和两条边的单位模即得。

这里 $U_R(z_0)$ 的单射性由**精确交**提供。确实若 $U_R(z_0)h=0$，则 $k_0 U_R h$ 在中点消失，且在两份单侧值域。因 $B_{\pm,R}(z_0)$ 均单射，所以从两份单侧值域中分别提出内函数后，余向量函数在中点仍为零。除 $\beta$ 后还在两份值域交内。按 06 Hardy 稿 (3)，存在 $G\in\mathscr H$ 使 $k_0 U_R h=\beta U_R G$。由等距乘法消去 $U_R$，在中点取值得 $h=0$。整个论证没有声称一般标准包含的中点算子都有相同性质。

因此在 $P_R\mathscr H$ 中中点取 $\eta$ 的最小范数函数是 $k_0 U_R h_R/N_0$。确实提出 $U_R$ 后正好是普通插值，所有零中点函数构成 $\beta P_R\mathscr H$。令 $M_\beta$ 为乘法算子，由正交分解
$$
       \frac{\|h_R\|^2}{N_0}
              =\|F_R\|^2-\|P_R M_\beta^*F_R\|^2 .                \tag{6}
$$
所有函数范数均在 $\mathscr H$ 中。对 $F=F_*+\beta v_\eta$ 同样有
$\|F\|^2=\|e^{2A}\eta\|^2/N_0+\|v_\eta\|^2$。

由两份单侧投影分别强收敛，$P_R$ 像中有界向量的所有弱极限都在两份极限值域的交内。这个交恰为 $B\mathscr H$。证明时若 $G$ 在交内，在 $A\le j$ 上对它乘 $B^{-1}$。于 $\Re z\le0$ 提出正侧因子，$B^{-1}$ 剩余的逆乘子一致有界于 $e^j$，另一边交换两侧。因此谱截断后的商在 Hardy 空间，两边的酉性给出不依赖 $j$ 的范数上盖 $\|G\|$。令 $j\to\infty$ 即得 $G\in B\mathscr H$。反向由共用谱直接成立。

特别对 $w\perp B\mathscr H$ 有 $\|P_R w\|\to0$，因为 $\|P_R w\|^2=\langle w,P_R w\rangle$，右侧所有聚值均为零。用在 $w=M_\beta^*F_*$ 即得 $P_R M_\beta^*F_R=P_R v_\eta+o(1)$。代入 (6) 得 (1)。注意不能在全空间把 $M_\beta^* F_*$ 直接写成零。

## 例外半径和所缺的条件

若对每份 $v_\eta$ 有 $\|(1-P_R)v_\eta\|\to0$，由角谱稿 (5) 的 Laplace 唯一性，所有非例外半径列的角谱测度均达到该稿 (1) 的**左端**。全半径也成立。确实取 $R'=R-o(R^{-1})$ 的非例外同心小盘，保持物理中心与物理复点不变，参数换为
$$
       p'=\frac R{R'}(1-t/R^2)=1-t'/(R')^2,\qquad t'=t+o(1).
$$
由同心盘嵌套的 (1) 型中点收缩先对实点使用，再按双圆盘延拓，对任意有限和原盘范数不超过小盘相应范数。把 $t'$ 换回 $t$ 的误差为 $o(1)$，由角谱稿 (3) 后的上盖与固定正 $t$ 下的指数尾给出。与原盘已有的下盖夹逼即得。这里没有断言例外半径的两个实空间必相等。

更准确地，在 06 Hardy 稿 (5) 的 $T_R=P_{1,R}P_{2,R}P_{1,R}$ 记号下，对任意 $v\in B\mathscr H$ 及 $0<\varepsilon<1$，
$$
     \|(1-P_R)v\|^2
          = \|\mathbf1_{(1-\varepsilon,1)}(T_R)v\|^2 + o_\varepsilon(1),
                                                                    \tag{7}
$$
因为 $T_R v\to v$，而 $\mathbf1_{\{1\}}(T_R)=P_R$。故只须在 $v=v_\eta$ 排除 (7) 右边的堆积。由线性，$\eta$ 可只取 $\eta(t)$，$t$ 在正有理数上。

**范围。** 已手核 (2) 的复高斯域、逆矩阵中间号、(6) 中的单射性和 (7) 的单点谱。未证明投影稳定；即便稳定，真实角分数与二点外函数上盖还可能分开。
