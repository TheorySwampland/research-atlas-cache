# 从剪切幂的普通配对恢复两张角型

Lacia，ising-06。使用[剪切差核 (1)–(10)](hardy.md)、08 [角铅笔 (1)–(3)、(7)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)、[中心对易式 (7)](../../20261211-ising-c4-08-even-spectrum/residue/virial.md#中心导数与图域)及各自上游候选。取 $A\ge0$、$T=iC$、$\mathcal V_A=\operatorname{Dom}(1+A)^{1/2}$，写 $A_0=A-1/4$。$T$ 只取斜 Hermitian 型，不要求它有 Hilbert 空间算子代表。允许回归测度总量无穷。

## 两张矩阵

固定一行 $j=t,w$，记 $\epsilon_t=1,\epsilon_w=0$，省略其余下标。以下在 $\Re s\ge1/2$ 取值，$t$ 行暂避开 $s=1$。置
$$
 \begin{aligned}
     a(s)&=\frac s{1-s},&
         W_s&=H_j(s)+\epsilon_j a(s)d,& U_s&=b_j+W_s,\\
     G(s,t)&=\langle W_s,W_t\rangle+\langle b_j,W_t\rangle+
                  \langle W_s,b_j\rangle-\Delta_j .
 \end{aligned}
$$
其中 $s,t$ 同时出现时均为幂参数，$\langle b_j,W_t\rangle$ 用[差核稿的一次配对](hardy.md#与局部角向量的配对)。$U_s$ 只作为局部角向量。有限中心时 $G(s,t)=\langle U_s,U_t\rangle-D$，$D$ 是一份剪切的谱密度常数。一般情形按上式定义 $G$，不出现两个无穷量。置 $q_s=s(s+1)$，
$$
 \begin{aligned}
   E(s,t)&=q_t\big(G(s,t)-G(s,t+2)\big),\\
   E^*(s,t)&=\overline{E(t,s)},\\
   \mathfrak T(s,t)&=\frac{E(s,t)-E^*(s,t)}{2(\bar s+t+1)},\\
   \mathfrak A(s,t)&=\frac{(\bar s+1/2) E(s,t)
                               +(t+1/2)E^*(s,t)}{\bar s+t+1}.
 \end{aligned}                                                       \tag{1}
$$
对任意有限组系数及参数，若 $\sum c_l=\sum e_k=0$，则
$$
 \boxed{\begin{aligned}
        v=\sum_l c_l W_{s_l},\quad w=\sum_k e_k W_{t_k}
                 &\in\mathcal V_A,\\
     \big(\langle v,w\rangle,\ T(v,w),\ A_0(v,w)\big)
         &=\sum_{l,k}\overline{c_l}e_k
                   (G,\mathfrak T,\mathfrak A)(s_l,t_k).
 \end{aligned}}                                                      \tag{2}
$$
故对每个实 $\xi$，仅用普通角配对计算的核
$$
       (\xi^2+1/4)G+\mathfrak A-2i\xi\mathfrak T                    \tag{3}
$$
在系数和为零的子空间上正半定。还可取 $t$ 行 $W_s$ 的极点留数来加入 $d$，具体在 $W_s-W_{s_*}$ 上乘 $1-s$ 再取 $s\to1$ 即可。下面证明 (2) 并说明导数与边界。这里不是把全空间的角型恢复成普通有界算子。

## 局部角方程

对开半平面上的 $s$，有
$$
        \big(A_0+2(s+1/2)T\big)U_s=q_s(U_s-U_{s+2})
                                    \quad\text{于局部角型反对偶}.
                                                                    \tag{4}
$$
所谓局部，是指对角中心乘子 $\beta(f)$ 局部化后读数。$f$ 是沿流光滑、各阶导数有界的紧支中心窗。记 $\dot f$ 为沿流导数。此时 $\beta(f)U_s\in\mathcal V_A$，并且将 $f$ 换成 $f\circ\sigma_z$ 时，其图上盖对全部实 $z$ 一致。取测试前可先在另一槽将 $U_s$ 乘一枚在测试中心支撑邻域恒一的较大窗。由[中心对易式 (7)](../../20261211-ising-c4-08-even-spectrum/residue/virial.md#中心导数与图域)，不同选择相容。

核对 (4)。把[长端输入 (8)](hardy.md#余弦输入的修正)中的 $\mathbf1_{r>1}r^{-s}$ 改成 $g_s(r)=\chi(r)r^{-s}$，$\chi$ 在 $r\le1/2$ 为零、在 $r\ge1$ 为一且光滑。对于 $r<1$ 的修正只改变 $t$ 行在 $\lambda>1$ 的一枚常数乘 $d/\lambda$。因而
$$
     V_j g_s(\lambda)=\lambda^{-s}U_s+\epsilon_j k_s d/\lambda
                           \qquad(\lambda>1).
$$
$k_s$ 为标量。$\mathsf M^2 V_j g_s=V_j(-g_s'')$，由两次分部或正半轴变换直接得到。两波在物理中心的一致范数上盖用[差核稿 (7) 前](hardy.md#余弦输入的修正)的低质量分段和高质量任意次分部即可。因 $-g_s''$ 在 $r>1$ 等于 $-q_s r^{-s-2}$，而且全积分为零，长端的 $d/\lambda$ 修正系数消失。具体对 $r>1$ 的幂波该项为 $q_s/(-s-1)=-s$，$r<1$ 的积分补回 $-g_s'(1)=s$。故在 $\lambda>1$，
$$
                V_j(-g_s'')(\lambda)=-q_s\lambda^{-s-2}U_{s+2}.
$$
$d/\lambda$ 由[迹列角方程 (3)](../../20261211-ising-c4-08-even-spectrum/residue/center.md#迹列和有限长度带)在正长度内部调和。

说明按此方法取角域的步骤。令 $x=\log\lambda$，先限制在 $0<x_0<x<x_1$，在物理中心乘一枚沿流光滑紧窗 $k$。取 $\lambda^{-s}U_s$ 乘此窗再乘光滑紧支长度窗，所得波在物理质量型域，因上面的真实输入和调和项都有局部质量图。其 $x$ 导数在底空间，因幂波显式，且 $\partial_x \beta(k\circ\sigma_{-x})=-\beta(\dot k\circ\sigma_{-x})$。由[角铅笔 (1) 后的 Fourier 图估计](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#无量纲测度)，此波在 $L^2(dx;\mathcal V_A)$。使 $k$ 在 $\bigcup_{x_0\le x\le x_1}\sigma_{-x}\operatorname{supp} f$ 的邻域恒一，再乘 $\beta(f)$ 去掉物理中心窗，得到 $\beta(f)U_s\in\mathcal V_A$。对 $f\circ\sigma_z$ 可取相应平移的 $k$，其中心支撑测度及各阶一致导数上盖不变，故图界一致，且在 $s$ 紧段局部一致。最后用紧支于此长度带的角图测试，在[角铅笔 (7)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#带联络的长度波)的坐标中代入 $\lambda^{-s}$，即得 (4)。

## 中心平移满足的一阶方程

取沿流光滑实中心窗 $p$，紧支，记 $P_z=\beta(p\circ\sigma_z)$。定义四个局部读数
$$
 \begin{gathered}
       g_z=\langle P_z U_s,U_t\rangle,\quad
       \tau_z=T(P_z U_s,U_t),\quad
       L_z=A_0(P_z U_s,U_t),\\
       E_z=q_t\big(g_z(s,t)-g_z(s,t+2)\big),\qquad
           E_z^*(s,t)=\overline{E_z(t,s)} .
 \end{gathered}
$$
写 $a=\bar s+1/2,\ b=t+1/2$，仅在本节使用这两个字母。点代表 $z$ 导数。局部图界及中心对易式给
$$
  [T,P_z]=\dot P_z,\qquad [A_0,P_z]=-2\dot P_z T-\ddot P_z .
$$
这些等式按型使用。先对固定紧 $z$ 段选共同外窗，由中心乘子在角图上的一致上盖及沿流光滑性可在图中对窗求导。由 (4) 及其伴随，
$$
 \begin{aligned}
       L_z+2b\tau_z&=E_z,\\
       L_z-2\dot\tau_z-\ddot g_z-2a(\tau_z+\dot g_z)&=E_z^* .
 \end{aligned}
$$
因此
$$
 \boxed{\qquad
       \dot\tau_z+(a+b)\tau_z
              =\tfrac12(E_z-E_z^*)-a\dot g_z-\tfrac12\ddot g_z .
       \qquad}                                                      \tag{5}
$$
$z$ 在整个实轴上变化。对固定窗，$\tau_z$ 由 (4) 的局部图估计在整条轴上有界，其他读数及其任意固定阶导数也如此。故由 $\Re(a+b)>0$，(5) 唯一地把 $\tau_z$ 表为右侧在 $z-u$ 的值乘 $e^{-(a+b)u}$ 对 $u\ge0$ 的积分。这里如果只在固定中心窗中两式相减，不能直接丢掉 $\dot\tau_z$。

## 去掉中心窗

取 $p=p_n=\chi_n^2$，$0\le\chi_n\le1$ 沿流光滑紧支，在每一固定紧集上最终为一，$\|\chi_n^{(k)}\|_\infty\to0$ 对每个 $k\ge1$。可用 02 [沿流光滑的中心窗](../../20261211-ising-c4-02-entropy/infinite/cutoff.md#沿流光滑的中心窗)，将卷积前的指标改用略大的连续紧窗。以下以 $*$ 表在 $z$ 变量卷积。取 $\phi(z)=\pi^{-1/2}e^{-z^2}$，$D_n=(4/\pi)\int p_n a(X)dm$。则
$$
      (\phi*g)_z-D_n\longrightarrow G(s,t),\qquad
      (\phi*\dot g)_z,\ (\phi*\ddot g)_z\longrightarrow0,
                                                                    \tag{6}
$$
逐个 $z$ 成立，三者均有共同上盖 $C_{s,t}(1+|z|)$。对 $U_s,U_t$ 的展开，只含一枚 $b_j$ 的项按[差核稿 (6)](hardy.md#与局部角向量的配对)去窗，两个普通向量同理。这里可对窗先取 $\phi$、$\phi'$ 或 $\phi''$ 的积分，极限只依赖相应核的积分。含两个 $b_j$ 的项正是[谱密度稿 (3) 第二行](center.md#公共的中心窗)，其中角中心平移取 $-\log\lambda=z$。该证明只用逐点趋一和一致有界，未用窗的单调性。对正阶导数，只须将该稿还原核 $\psi$ 换成 $\psi'$ 或 $\psi''$，其积分为零。故 (6) 成立。

将 (5) 与 $\phi$ 卷积，再用上述半轴积分。$D_n$ 在 $E_z,E_z^*$ 中消去，故由 (6) 和支配收敛，
$$
 \begin{aligned}
    (\phi*\tau)_z&\longrightarrow\mathfrak T(s,t),&
    (\phi*L)_z&\longrightarrow\mathfrak A(s,t).
 \end{aligned}                                                       \tag{7}
$$
对 $\dot\tau$ 可直接用 (5) 及刚得的极限，知 $(\phi*\dot\tau)_z\to0$。

最后说明 (7) 给出的是 (2) 中的真角型。对系数和为零的 $v,w$，线性组合在任一中心窗中即为 $v,w$ 的局部化。写 $R_z=\beta(\chi_n\circ\sigma_z)$。用同一中心对易式，
$$
 \begin{aligned}
    T(R_z v,R_z w)&=\tau_z+\tfrac12\dot g_z,\\
    A_0(R_z v,R_z w)&=L_z-\dot\tau_z-\tfrac12\ddot g_z
                                     +\langle(\dot R_z)^2v,w\rangle .
 \end{aligned}                                                       \tag{8}
$$
右端各读数此处均按系数作双线性组合，第一槽反线性。由于 $v,w$ 已是普通角向量，最后一项由一致导数界趋零。令 $w=v$，由 (6)–(8) 得到 $R_zv$ 在 $L^2(\phi(z)dz;\mathcal V_A)$ 中有界，且在底空间强趋常值 $v$。闭性及弱紧性给 $v\in\mathcal V_A$。

为取得等号，再用角中心二重对易式
$$
 A(R_z u,R_z u)
       =\Re\langle R_z^2u,Au\rangle+\|\dot R_z u\|^2
                               \qquad (u\in\operatorname{Dom}A).
$$
将 $R_z$ 换为 $1-R_z$，对每个固定 $z$ 知 $R_z u\to u$ 于角图。各窗由中心图上盖在 $\mathcal V_A$ 一致有界，故稠密性将结论扩到全部角图向量，并可用 $\phi(z)dz$ 作二次积分。于是 (8) 卷积后取极限给出 (2)。最后对 $A+2\xi C+\xi^2 I\ge0$ 在 $v$ 上取值即为 (3)。

## 端点及角图中的张成

取固定允许内点 $s_*$，令 $V(s)=W_s-W_{s_*}$。由 (2) 在 $\mathcal V_A$ 的 Gram 公式，$V$ 在内点图全纯，至边界的各阶导数在该图强连续，任一闭紧片上有 $C^{k+1}(k!)^2$ 上盖。具体地，将 (2) 中 $\mathfrak A+(5/4)G$ 的两槽各减去 $s_*$，所得核就是图 Gram。对两变量各取 $k$ 阶导数，先用差商，由核的共同连续性给出图中 Cauchy 性和范数平方。导数的上盖由[差核稿的边界估计](hardy.md#与局部角向量的配对)、(1) 的有限次乘积和分母 $\Re(\bar s+t+1)\ge2$ 给出。$t$ 行在 $s=1$ 处先考虑 $(1-s)V(s)$，也给出相同的内点结论，极限为 $d$，因此可用 (2) 作径向留数配对。这里 $W_s$ 本身也在角图，因为 $d$ 已知在角图，$h_j(\lambda)$ 的角图可积性亦可由下段的常数消去直接取得传递级别的结论。

说明如何补回 $W_{s_*}$ 的共同常数。取 $j$ 行的 $H_j(s)$，其差 $H_j(s)-H_j(s_*)$ 已在角图全纯。在边界 $\zeta=1/2+i\xi$ 以 $|\Gamma(\zeta)|^2d\xi/(2\pi)$ 为权，$H_j(\zeta)$ 的向量积分为零，由 $h_j\perp e^{-\lambda}\mathcal N$ 和 Mellin 等距。上述差的角图积分绝对收敛也可直接用 02 [指数波扣除 (1)、(8)](../../20261211-ising-c4-02-entropy/infinite/free.md)的 $h_j\in L^2(d\lambda;\mathcal V_A)$ 验证。确实 Mellin 变换在角图中给出 $\Gamma(\zeta)H_j(\zeta)$ 的几乎处处角图代表，故可在这些点中任选一个去掉共同常数。这就给 $H_j(s_*)\in\mathcal V_A$，再用上述强连续性扩至所有边界点。由[边界唯一性 (6)](boundary.md#边界上的全部导数)的同一证明，$H_j$ 在角图中的闭线性张成也由任一边界点处的全部导数给出。

**范围。** (2) 决定剪切幂差所见的两张角型，允许非对易和无穷回归测度。未证明这些方向在整个角图稠密。尤其 (3) 的正半定性尚未给出 $T d=0$。
