# 固定倾斜相对熵后的标准差

给定一次 $0<c<\log2$，对零场磁化 $V$ 取[熵逆剂量稿 (1)](pressure-entropy.md)的唯一正根 $t=t_c(V)$，定义
$$
        S_c(V)^2=\operatorname{Var}_{t}(V),\qquad
        P=t E_t V,\quad C=t^2 S_c(V)^2,\quad H=t V.                 \tag{1}
$$
这是[熵反馈稿 (8)](pressure-entropy-feedback.md)只有一行、权为一时的主特征值的平方根。所有定标都在同一个物理窗上做。$V$ 可为原始未除方差的自旋和。令 $\lambda_c\tanh\lambda_c-\log\cosh\lambda_c=c$，$p_c=\lambda_c\tanh\lambda_c$。对非零非负窗，已得
$$
        0<C\le P\le p_c,\qquad
        v_V/\cosh^2\lambda_c\le S_c(V)^2\le v_V,\qquad v_V=E_0V^2 . \tag{2}
$$
这里用 GHS 及[双副本下盖 (1)](pressure-entropy-feedback.md)。$S_c$ 正一次齐次。

## 两个真实格距的收缩量

设
$$
        p_0=\frac{5-\sqrt{17}}2 .
$$
取 $p_c\le p_0$，例如 $c=1/10$。若 $A,B$ 是任意两个图上的非零非负磁化窗，且 $A\le_{\rm cx}B$，则
$$
      \boxed{\quad S_c(B)^2-S_c(A)^2
        \ge\frac{2-5p_c+p_c^2}{2\cosh\lambda_c}\,(v_B-v_A).
        \quad}                                                      \tag{3}
$$
这条比较适用于[原格格胞插层 (10)](order.md#原格上可证明的跨尺度序)的所有实倍率。特别对任意固定的二进网格掩模 $E$，$R,S$ 取能精确分割的整数且 $S\ge R$，可取
$$
           A=S^{-3}\sum_{z/S\in E}\sigma_z,\qquad
           B=R^{-3}\sum_{z/R\in E}\sigma_z .
$$
两格距分别调到同一个 $c$，(3) 给出各自截断方差之差的非负下盖。若在同一站表上增加任意铁磁耦合，(3) 也成立。本文不声称 $p_0$ 最优。

**证明。** 取 $t=t_c(B)$，此段的 $P,C$ 属于 $B$。定义 $Z_V=E_0\cosh(tV)$，$P_A=t E_{t,A} A$，以 $\Delta$ 表 $B$ 减 $A$。令
$$
      \phi(y)=(y^2+P^2-C)\cosh y-2P y\sinh y .
$$
$E_0\phi(tB)=0$，而 $E_0\phi(tA)/Z_A$ 是 $A$ 在相同 $t$ 下、以 $P$ 为中心的二阶矩减 $C$。故
$$
 \begin{aligned}
     C-t^2\operatorname{Var}_{t,A}(A)
         &=\frac{\Delta E_0\phi(tV)}{Z_A}+(P_A-P)^2,\\
     \phi''(y)
         &=(y^2+2-4P+P^2-C)\cosh y+(4-2P)y\sinh y\\
         &\ge 2-5p_c+p_c^2 .
 \end{aligned}
$$
这里用 $C\le P\le p_c$。凸序给 $\Delta E_0\phi(tV)\ge t^2(2-5p_c+p_c^2)(v_B-v_A)/2$，并有 $Z_A\le Z_B\le\cosh\lambda_c$。由[熵插层序 (1)](pressure-entropy-order.md)，$t_c(A)\ge t$，故 GHS 给 $S_c(A)^2\le\operatorname{Var}_{t,A}(A)$，即得 (3)。对于同表增键，$\phi''$ 的幂级数各项系数也非负，减去下盖常数仍如此，故用 GKS 的偶矩比较替代凸序即可。

## 归一化能恢复全场

在[题定模型](../../../problem.md)上，令 $V_R(f)=R^{-3}\sum_z f(z/R)\sigma_z$。取一个固定非零非负紧支光滑 $p$，$f$ 遍历同类窗。对任意固定 $0<c<\log2$ 有
$$
 \boxed{\quad
     \mathrm C\quad\Longleftrightarrow\quad
     \forall f,\quad\lim_{R\to\infty}
                 \frac{S_c(V_R(f))}{S_c(V_R(p))}\text{ 存在}.
      \quad}                                                        \tag{4}
$$
在物理窗上只看固定相对熵处的一个倾斜方差值。即使 (3) 右侧为正，也仍需控制 (4) 中两窗收缩量的差。

**证明。** C 的必要后果由[熵稿 (7) 后的根与协方差传递](pressure-entropy.md#单位的导数恰为截断二点的边缘)直接得到。反之，取[两端增长记录 (4)](order.md#格胞窗与一枚参照场)的一枚场 $X$ 和任意另一场 $Y$。按一个正常数缩放其中一方，(4) 右侧给 $S_c(X(f))=S_c(Y(f))$。由 (2)，所有非负窗的二阶矩对两场一致可比。先在固定盒内作光滑逼近，再取大盒平均，知 $Y$ 和 $X$ 一样没有空间常数分量。

对每个 $k\ge1$，将同一窗的 $k$ 份远移副本相加，按[稀疏副本论证](absolute.md#从一个绝对矩泛函恢复场律)同时在两场取极限。独立同律和的倾斜相对熵与截断方差分别为单份的 $k$ 倍，故 $S_{c/k}(X(f))^2=S_{c/k}(Y(f))^2$。对任一固定 $V=X(f)$ 或 $Y(f)$，$s\mapsto S_s(V)^2$ 在零附近解析。事实上 $I_V(t)$ 为 $t^2$ 的解析函数，首项 $t^2 v_V/2$，可关于 $t^2$ 反解。$W_V''(t)$ 也为 $t^2$ 的解析函数。故两场的小 $s$ 曲线相同。又
$$
                   t_s(V)^2=2\int_0^s \frac{du}{S_u(V)^2},         \tag{5}
$$
因为 $I_V'(t)=t W_V''(t)$。于是两场有相同的 $I_V$ 芽，进而由 $tW_V'-W_V=I_V$ 和零均值获得相同的 $W_V$ 芽。对非负窗作任意正组合，再用联合解析性得到同律，回到同一标准差单位即得 C。

## 正锥上的凸性

在 $p_c\le p_0$ 时，$S_c$ 作为非负系数的函数凸。以下计算也供[方差的变分对偶](pressure-variance-dual.md)使用。在有限铁磁图上令 $H=h\cdot\sigma$ 本身已调至 $J(h)=c$，即 $t_c(H)=1$。记 $\Gamma$ 为该场下的协方差，定义双线性型
$$
 \begin{aligned}
   T(U,V)&=-\kappa_{3,h}(H,U,V),\qquad
   D(U,V)=\kappa_{4,h}(H,H,U,V),\\
   C&=\Gamma(H,H),\qquad \eta=T(H,H)/C .
 \end{aligned}
$$
[有号 GHS](pressure-current.md#插层时的第三累积量)给 $T\succeq0$，故 $\eta\ge0$。用 $\mathcal S(V)=S_c(V)^2$。对任意一阶方向 $A$、任意切向 $\Gamma(H,B)=0$，有
$$
 \begin{aligned}
      D_A\mathcal S(H)
          &=(2+\eta)\Gamma(H,A)-T(H,A),\\
      D_B^2\mathcal S(H)
          &=(2+\eta)\Gamma(B,B)-(4+\eta)T(B,B)+D(B,B).             \tag{6}
 \end{aligned}
$$
第一式由 $D_A t_c(H)=-\Gamma(H,A)/C$ 直接求导。第二式沿 $H+sB$ 微分两次，第一次的公共剂量导数为零，第二次为 $-(\Gamma(B,B)-T(B,B))/C$，参见[熵单位的二阶式 (4)](pressure-entropy-order.md#同一个阈值以下的范数)。对[双副本 (1)](pressure-entropy-feedback.md)，有逐项 $0\le T_{ij}\le2P\Gamma_{ij}$，故 (6) 第一行对非负 $A$ 给 $D_A\mathcal S(H)\ge(2-2P)\Gamma(H,A)\ge0$。

现取切向 $B$，记 $G_B=\Gamma(B,B)$，$s=T(B,B)/G_B$，假定 $G_B>0$。由[熵二阶下盖 (4)](pressure-entropy-order.md#同一个阈值以下的范数)和 $P\le1$，
$$
                0\le s\le P .
$$
由中心矩公式及 $\Gamma(H,B)=0$，
$$
 \begin{aligned}
        D(B,B)&=E_h[(H-P)^2(B-E_h B)^2]-C G_B
                       \ge(s^2-C)G_B,\\
        (D_B\mathcal S)^2&=T(H,B)^2\le\eta C s G_B .
 \end{aligned}
$$
第一行用 Cauchy–Schwarz，第二行用 $T\succeq0$。代入 (6)，
$$
  D_B^2\mathcal S-\frac{(D_B\mathcal S)^2}{2C}
       \ge \big[2-4s+s^2-C+\eta(1-3s/2)\big] G_B
       \ge (2-5p_c+p_c^2)G_B .                                    \tag{7}
$$
这正是 $2 S_c(H)D_B^2 S_c(H)$。若 $G_B=0$，则有限图上 $B$ 恒为零。任意方向都能减去径向化为切向，而一次齐次使径向属于 Hessian 的核，故得凸性。边界和耗尽极限按连续性处理。这给正锥的三角不等式，不对不满足 GHS 的有号总场作此断言。
