# 两份自旋的带标记概率律与方向相关

本端为 `ising-c4-03`。模型为题定三维最近邻、单位耦合、临界零场无限体积自由态。先给出有限图的精确恒等式，再在实际切线上读取严格快于三次的方向行列式。[比较稿](comparison.md) 说明为什么要把其它读数的协方差与这个量比较。**没有证出那项比较。**

## 带标记的概率律

在零场铁磁图上取两份独立真自旋 $\sigma,\tau$，记
$$
 q_i=\sigma_i\tau_i,\quad
 S_i=(\sigma_i+\tau_i)/2,\quad T_i=(\sigma_i-\tau_i)/2,\quad
 I(F)=\frac{F(\sigma)-F(\tau)}{\sqrt2}.
$$
取非负权 $a_i,b_j,c_k,d_l$。对 $A=\sigma(a)\sigma(b)$、$B=\sigma(c)\sigma(d)$ 记 $p=\operatorname{Cov}(A,B)>0$。在域标 $q$ 和两对有序标记 $(i,j),(k,l)$ 上定义
$$
 d\mathbb P_*=\frac{a_i b_j c_k d_l}{p}\,
  E[I(\sigma_i\sigma_j)I(\sigma_k\sigma_l)\mid q]\ d\mathbb P(q)
 \tag{1}
$$
并对四标取计数测度。条件期望非负。事实上 $I(\sigma_i\sigma_j)=\sqrt2(S_iT_j+T_iS_j)$，固定域标后两种非零符号在各自的诱导图上是独立的双倍耦合零场 Ising，直接用两张图的二点非负即可。总质量由 $E[I(A)I(B)]=p$ 得到。此证明先对自由有限宿主做，任意有限域标柱事件上的非负性随耗尽保留，无需无限图有显式条件配分。可和的权用截断。

这份概率中 $q_i=-q_j$，$q_k=-q_l$。记
$$
             \xi=q_i,\qquad \zeta=q_k .
$$
整体交换两色即翻转单份自旋，故二者均为公平符号，三元期望中奇于换色的项均为零。对两枚观测 $U=U(i,j,q)$、$V=V(k,l,q)$，置
$$
 W_a(U)=\sum_{i,j}a_i b_j I(\sigma_i\sigma_j)U(i,j,q),\qquad
 W_c(V)=\sum_{k,l}c_k d_l I(\sigma_k\sigma_l)V(k,l,q).
$$
下标只作左右端的标识。则有
$$
 \begin{split}
 p\,\operatorname{Cov}_*(U,V)
   &= E[W_a(U) W_c(V)]\\
   &\quad - E[W_a(U)I(B)]\,E[I(A) W_c(V)]/p .                  \tag{2}
 \end{split}
$$
若 $U,V$ 对整表 $q\mapsto-q$ 不变，两份 $W$ 都在每份原自旋翻号下为偶，交换副本则变号。

方向读数的结构不同。在第一端，
$$
 W_a(\xi)=\frac{\sigma(b)\tau(a)-\sigma(a)\tau(b)}{\sqrt2}.
$$
从而记 $G(e,f)=E[\sigma(e)\sigma(f)]$，有
$$
 \boxed{\quad p E_*[\xi\zeta]=G(a,c)G(b,d)-G(a,d)G(b,c).\quad}    \tag{3}
$$
公式允许标记重合。换色奇读数与换色偶读数协方差为零。

## 原格选窗

取 $s\to\infty$，固定 $0<r<1/8$。在原格上半径 $u$ 的单站权取
$$
 e_i^{[u]}=u^{-3}g_u^{-1} e(i/u),\qquad
 g_u=\sqrt{E\sigma_0\sigma_{\lfloor u\rfloor e_1}} .
$$
以下 $a,b$ 取 $u=rs$，$c,d$ 取 $u=s$。作为参考，固定两枚非负径向 Schwartz 窗 $\phi,\psi$，前者恰在 $|x|<2$ 内严格正，后者恰在 $|x|>1/2$ 上严格正，取
$$
 a=\phi,\qquad b=(1+|x|^2)\phi,\qquad
 c=(1+|x|^2)\psi,\qquad d=\psi .                                  \tag{4}
$$
权函数及其原格权用相同的字母，以下依上下文区分。外窗允许无界支撑，以便用有界的标记权选择其中任意紧支小窗。

沿格宽 $s$ 的一条收敛列，取单位轴距二点为一的实际切线 $X$，$K(u)$ 为其径距 $u$ 的二点，$\gamma(r)=\sqrt{K(r)}$，$X_{[r]}=X(r\,\cdot)/\gamma(r)$。写 $p_X(r)$ 为 (1) 中 $p$ 的切线极限，即
$$
            p_X(r)=\operatorname{Cov}(X_{[r]}(a)X_{[r]}(b),X(c)X(d)).
$$
采用 t13s [固定窗 (3)](../20261211-tangent-uniqueness/shell/pair.md) 的热比较及[滑动幂](../20261211-tangent-uniqueness/rigidity/upper.md)，有
$$
 p_X(r)>0,\qquad p_X(r)\le C r^{1+\delta},\qquad
 \gamma(r)^{-1}\le C r^\alpha,\quad \alpha>1/2 .                    \tag{5}
$$
这里和后面只需 $r$ 充分小。参考窗改变不影响热尺度。下盖在每一端保留两块有正距的正窗，用 GKS 和[热分离](../20261211-tangent-uniqueness/thermal/separation.md)。上盖用两端读数固定二阶矩和热混合。上式的 $\delta>0$ 还用[热外幂 (1)](../20261211-tangent-uniqueness/thermal/wedge.md)。以下把 $p E_*\xi\zeta$ 在切线上的值写为 $j_X(r)$。

## 方向读数的准确尺度

对 (4) 有
$$
 \boxed{\qquad j_X(r)\asymp r^2/\gamma(r)^2
                      \ \le C r^{2+2\alpha}=o(r^3).\qquad}          \tag{6}
$$
比较常数对实际切线一致。只有上盖时，只需每个内窗的一次矩为零并使用核在分离区的二阶导数界。正号、下盖和尺度另可如下证明。

按 [t13s 径向倒数稿 (5) 后](../20261211-tangent-uniqueness/rigidity/inverse.md)，用正测度写
$$
             K(t)=\frac1t\int_{[0,\infty)} e^{-mt}\,\rho(dm).
$$
测度不集中在一点。若只有零质量则违反严格磁上幂，若为单个正质量则违反大半径的多项式下盖。在 $u<t$ 时，半径 $u,t$ 两个均匀球面的二点平均为
$$
       \frac1t\int e^{-mt}\,\frac{\sinh(mu)}{mu}\,\rho(dm).
$$
这由距离的密度 $z/(2ut)$ 直接积分，$m=0$ 取连续值。对内窗 $e$、外窗 $f$，置
$$
 L_e=\int e,\quad Q_e=\int |x|^2 e(x)\,dx,\quad
 U_f=\int f(y)K(|y|)\,dy,\quad
 V_f=\int f(y)\frac1{|y|}\int m^2 e^{-m|y|}\rho(dm)\,dy .
$$
于是 (3) 的四项由下式计算，
$$
 E[X_{[r]}(e)X(f)]
    =\gamma(r)^{-1}\big(L_e U_f+r^2 Q_e V_f/6+O(r^4)\big).
$$
泰勒尾用 $r|x|\le1/4\le |y|/2$ 及指数吸收 $m^4$。严格正和大小来自
$$
 \gamma(r)^2 j_X(r)=
      \frac{r^2}{6}(L_aQ_b-L_bQ_a)(U_c V_d-U_d V_c)+O(r^4).
 \tag{7}
$$
第一括号是正权下 $|x|^2$ 的方差乘正数。第二括号中 $V_f/U_f$ 是
$$
 b_*(t)=\frac{\int m^2 e^{-mt}\rho(dm)}{\int e^{-mt}\rho(dm)}
$$
对权 $fK$ 的平均。$b_*$ 严格递减，因为导数是 $m$ 与 $m^2$ 在对应概率下的负协方差。$c$ 比 $d$ 多一枚径距递增的因子，故第二括号也正。各项对切线连续，$V_f$ 可由分离区 $\Delta K$ 积分，无穷尾由指数吸收及二点比较一致控制。实际切线紧性把严格正性提升为统一下盖。

## 原格待证比较

对换色偶读数 $U,V$，只要 $E_*\xi\zeta\ge0$，就有代数等价
$$
  |\operatorname{Cov}_*(U,V)|\le C E_*[\xi\zeta]
  \quad\Longleftrightarrow\quad
  \operatorname{Cov}_*(\xi+C^{-1/2}U,\ \zeta\pm C^{-1/2}V)\ge0
 \tag{8}
$$
右边的正负两式都要成立，$C>0$。对固定充分小 $r$，(6) 及紧性保证 $s$ 充分大时 (3) 的右边为正。这里未声称 (1) 保持原始域标的 FKG 格条件，例如 $q_i$ 与 $q_j$ 在给定一对有效内标记后必异号。所需的是跨半径、经立方平均后的一类协方差比较。具体量词和足够性见[比较稿](comparison.md)。

有限图 (1)–(3)、(8) 为直接代数及条件化。切线部分以所引全尺度、分离核与谱稿为条件，未作独立全链核验或形式化。
