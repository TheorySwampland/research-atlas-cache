# 只知道有限项有界时的谱刚性

**条件定理。** 在[带内投影](residue.md)及[密度比较](window.md)的条件下，对一列 $E=f(q)\le\mu q$ 的候选基态，将[短窗上界 (10)](window.md)中的严格阈值 $C(t)$ 改成任意有限常数。这个较弱输入无需猜测有限项的号。则两列纵向玻色密度的全部正频谱正是[二次模型](fluctuation.md)的两条谱，横向的形状方程也被固定。本文还证明形状方差有限部分的收敛及其与滤波核无关的范围。利用[空间流的进一步投影](curl.md)还可固定横向的另一条方程。

## 留下平方余量

沿用[密度比较](window.md)的 $U=(u,b)$、$p=\sqrt\lambda\, b$、$M_\tau$ 和 $D_\tau=\omega I-\sqrt{M_\tau}$。本文的 $p$ 对横向表示 $p_F$。每个角层的磁分量已作空间旋转平均，故同一块每个磁分量的谱相同。记
$$
e_{\ell,\tau}=\int |D_\tau U|^2d\alpha .
$$
直接保留该文式 (4)–(6) 中的非负项。由式 (9) 的可和下界，Fatou 时可将
$$
\frac12\sum_{\ell\ge1}2j(e_{\ell,0}+e_{\ell,t})
\tag{1}
$$
加到原来式 (3) 的右侧。对应的两个 $U$ 分属纵横两块。还可保留 $\kappa$ 不足带来的非负项。由正谱支配和 $E\le\mu q$，(1) 有限。此结论允许任何额外的、尚未识别的谱。

同样，逐层用不同的比较参数 $\tau_\ell$ 代替横向的 $t$ 仍然成立。因为这是[平方恒等式](window.md)中的参数，$N_\ell^*$ 的定义不变，尾估计在 $[0,1/2]$ 内一致。取固定 $0<\eta<\min(t,1/2-t)$ 和
$$
\tau_\ell=t+\eta\operatorname{sgn}(V_\ell-1).
$$
每层从原来要减去的 $t(V_\ell-1)/2$ 改为减去 $\tau_\ell(V_\ell-1)/2$，再补回 $\eta|V_\ell-1|/2$。由 $\sum |R_\ell(\tau_\ell)|<\infty$ 得
$$
\sum_{\ell\ge1}|V_\ell-1|<\infty.
\tag{2}
$$
因此短窗上界的有限性也等价于只减去 $\sum_{\ell\ge0}F_a(2j)$ 后有有限上界。在后一个方向先用 $\tau_\ell=0$，再用固定正的 $\tau_\ell$ 控制正偏差。负偏差可由 Jensen 估计 $V_\ell\ge j/\sqrt{\lambda+\delta}=1-O(j^{-2})$ 控制，它用[形状第一、第三矩](causal.md)。

此外令 $N_{\rm mod}$ 为在[正谱证明](residue.md)中保留的**实际正交分量**的测度，包含零层式 (6)，不把其径向项再削弱成第一矩。则对任何共同局部极限 $N$，
$$
0\le N-N_{\rm mod},\qquad
(N-N_{\rm mod})([0,\infty))<\infty.
\tag{3}
$$
因为 $N_q$ 在每个紧频带上局部有界，取极限后用非负测试逼近 $F_a$，得到 $\int F_a\,dN\le\limsup_q W_q^F(a)$。比较下界控制 $\int F_a\,dN_{\rm mod}$ 与同一减法的差，最后用单调收敛。这个结论也适用于有限带 Hilbert 超极限中得到的正测度。

## 带微分的残差

用实际两个密度而不是除过 $\sqrt\lambda$ 的密度构造
$$
r_u=(\omega^2-\lambda-1+\tau)u+p,\qquad
r_p=(\omega^2-\lambda)p+\lambda u.
\tag{4}
$$
零层总荷 $p=0$，$r_p=0$，$r_u=(\omega^2-1+\tau)u$。这些只涉及空间和时间微分，故实对称能量加权谱的余弦核仍满足微因果支撑。确实可先对原来的场交换子取时间导数和插入次序对称化，再施加空间 Laplace 与时间二阶导数的多项式。固定物理窗的大球极限和高能端分布收敛由[应力矩](stress.md)与[形状因果矩](causal.md)的角向多项式界保证。

取实偶光滑紧支撑 $g$，$\int g=1$，对已经取完的软极限定义
$$
G_{ab,\ell}(T)=2\int |\widehat g(T\omega)|^2
\,\omega\,\operatorname{Re}\langle r_a,r_b\rangle\,d\alpha,
\quad a,b\in\{u,p\}.
$$
此处 $T\downarrow0$ 是单位柱面时间。空间核支撑在角距 $\theta\le C_g T$，各层为非负矩阵。以 $h_u=0,h_p=1$ 记额外次数。由
$$
\begin{pmatrix}r_u\\r_p/\sqrt\lambda\end{pmatrix}
=(\omega I+\sqrt{M_\tau})D_\tau U
$$
及 $\|\sqrt{M_\tau}\|=O(j)$，对 $k\ge1$ 有
$$
|G_{ab,k}(T)|\le C j_k^{h_a+h_b}(T^{-3}+j_k^2/T)e_{k,\tau},
\qquad j_k=k+1/2.
\tag{5}
$$
零层 $G_{uu,0}=O(1+T^{-2})$，因为[共形切片](slice.md)控制了径向第三矩，形状零模更有精确的正频率。

### 比较不同球谐

将核固定于北极，以 $P_\ell(\cos\theta)-1$ 检验。因支撑限制，可先乘在支撑上等于一、在 $\theta\ge C'T$ 为零的光滑截断。所得测函数的第 $k$ 个 Legendre 系数（含 $2k+1$）至多
$$
C_{N,\ell}j_k T^4(1+j_k T)^{-N}.
$$
理由是测函数在缩放坐标下连同各阶导数均为 $O_\ell(T^2)$，面积另给 $O(T^2)$。高频用球面 Laplace 分部积分及 $|P_k|\le1$。若改用 $P_\ell-1-\lambda_\ell(P_1-1)/2$，则二阶项相消，$T^4$ 可换成 $T^6$。由 (1)、(5) 得
$$
\begin{aligned}
G_{uu,\ell}(T)-G_{uu,0}(T)&=O_\ell(T),\\
G_{up,\ell}(T)&=o_\ell(1),\\
G_{pp,\ell}(T)-\lambda_\ell G_{pp,1}(T)/2&=O_\ell(T).
\end{aligned}
\tag{6}
$$
中间一行用 $G_{up,0}=0$，逐项上界是可和的 $j_k e_{k,\tau}$ 乘 $C_\ell j_kT(1+(j_kT)^2)(1+j_kT)^{-N}$，由支配收敛趋零。这一步并未先假设各层五次矩有限。

## 纵向谱

当 $\tau=0,\ell=1$，由[应力锚点](stress.md)，$u+p$ 只有能差一。因此
$$
r_u+r_p=(\omega^2-1)(u+p)=0
$$
在能量加权空间中成立。由 (6) 的混合项，$G_{uu,1},G_{pp,1}$ 同时趋零。再用 (6) 的首末行，所有固定层的两种残差平方都趋零。由 Fatou，$r_u=r_p=0$ 在每个正频率上几乎处处成立。

非零层上 $\omega$ 只能是 $\ell,\ell+1$，且 $U$ 分别落在 $\sqrt{M_0}$ 的两个一维本征空间。第一矩矩阵为单位，故 $2\omega\,U U^\dagger d\alpha$ 的谱测度就是这两个正交本征投影分别放在相应频率上。零层同样给 $\omega=1$，质量由第一矩确定。这证明纵向谱的唯一性，远强于[切片的初步界](slice.md)。

## 横向形状及第一矩

横向零层有 $\omega=\mu=\sqrt{1-t}$，故 $G_{uu,0}=0$。由 (6) 得所有层 $r_u=0$，即
$$
p=(\lambda+1-t-\omega^2)u .
\tag{7}
$$
又由[因果性](stress.md)的对角支撑论证，$p$ 的软第一矩为 $\kappa\lambda$，常数 $\kappa$ 与角层无关。它也必须取一。令 $A_\ell=\sqrt{M_t}$，$D=\omega I-A_\ell$，$J=\operatorname{diag}(1,\kappa)$。有
$$
2\int\omega^2\,\operatorname{Re}(UU^\dagger)d\alpha-A_\ell J
=2\int\omega\,\operatorname{Re}[(DU)U^\dagger]d\alpha=o(1).
$$
因为 $j e_{\ell,t}\to0$ 且 $\int\omega^2 |U|^2d\alpha=O(j)$，后者在 $\omega\le 2j$ 用第一矩，在 $\omega>2j$ 用 $|DU|\ge c\omega|U|$。左侧第一个矩阵为对称，而 $(A_\ell)_{12}\to-1/2$，所以 $\kappa=1$。于是由 (7)，形状场第三矩为 $\lambda+1-t$，混合第三矩为 $-\lambda$。

这个推论本身不排除 $r_p\ne0$。例如在单位二球的实标量及实一形式上考虑二阶波动算子，其空间矩阵为
$$
\begin{pmatrix}\Delta_0+1-t&-d^*\\-d&\Delta_1+\beta\end{pmatrix},\qquad \beta>0 ,
$$
其中 $\Delta_0,\Delta_1$ 是非负 Hodge Laplace 算子。令 $u$ 为标量，$p=d^*B$ 为一形式的余微分。主部为波速一的波动算子，保持因果性。梯度球谐的矩阵为 $M_t+\operatorname{diag}(0,\beta)$，正定，零标量模未变。取各本征向量除以 $\sqrt{2\omega}$ 作为响应，就有第一矩为单位，$r_u=0$，而 $r_p=\beta p$。因 $\sqrt{M_t+\operatorname{diag}(0,\beta)}-\sqrt{M_t}=O(1/j)$，每个模式的 $e_{\ell,t}=O(j^{-3})$，(1) 仍收敛。这只是对标量密度矩和因果约束的反例。要排除此机制，还应使用[空间流](curl.md)。

## 形状方差的有限部分

由于 (2)，取 $V_0=1/(2\mu)$ 的等时形状核减去单位球自由共形实标量的等时核后连续，其共点值为
$$
\frac{1}{4\pi}\sum_{\ell\ge0}(V_\ell-1).
$$
确实自由核为 $\sum_{\ell\ge0}P_\ell(\cos\theta)/(4\pi)=1/(8\pi\sin(\theta/2))$，可先用生成函数作 Abel 求和。余项由 (2) 绝对一致收敛。只计正能差，额外的静态质量仍需另计。

对形状第一矩概率 $d\nu_\ell=2\omega |u|^2d\alpha$，令 $x=\omega/j$，则 $V_\ell=\int d\nu_\ell/x$，$\int(x^2-1)d\nu_\ell=O(j^{-2})$。恒等式
$$
1/x=3/2-x^2/2+(x-1)^2(x+2)/(2x)
$$
结合 (2) 表明余项对所有角层可和。故若 $G$ 一致有界，在原点连续且取值一，且 $x\mapsto G(a j x,a j)$ 的前二阶导数在 $[1/2,2]$ 一致有界，则
$$
\lim_{a\downarrow0}\sum_\ell
\left[\int G(a\omega,aj)\frac{d\nu_\ell}{x}-G(aj,aj)\right]
=\sum_\ell(V_\ell-1).
$$
证明时对 $G(ajx,aj)/x$ 在一处减去常值和与一阶导匹配的 $x^2-1$ 倍数，余项一致受上面可和余项的常数倍控制。该结论允许在相同参考减法下变更平滑空间、时间或混合滤波。
