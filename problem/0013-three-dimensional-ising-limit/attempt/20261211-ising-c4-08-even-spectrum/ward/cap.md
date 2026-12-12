# 抛物线差的远盖

这是[法向半阶估计](domain.md)的应用。记 $L=b(h-\kappa)$，$Q=b(Y^2+h)$，$E=a+b$。沿用[有界通量 (5)](flux.md) 的远盖流向量 $E_{R,\delta}$，下标用来区别能量 $E$。该稿的 $O(1/R)$ 范数界适用于有界剖面，不能直接用于 $L$。现在取增广代数中的有界 Hermitian、Poincaré 群光滑、紧局域的 $A_0,C_0$，两者类空，且属于同一个磁翻号奇偶扇区。令 $Z=C_0 A_0\Omega$。要证明远盖在变分中仍然消失，具体结论见 (7)。

## 缩放及分块

在 $R$ 足够大时，令 $\epsilon=\delta/R$，按 [flux (5)](flux.md) 缩放可写
$$
         E_{R,\delta}=V_R F_\epsilon,\qquad
         L V_R=R V_R L,\qquad E V_R=R^{-1} V_R E.                    \tag{1}
$$
第一式先在 $b$ 离零的紧带上理解。$F_\epsilon$ 中的截断形状固定，只有法向半空间阶跃的宽度为 $\epsilon$，$0<\epsilon\le1$。极限 $F_0$ 取锐阶跃。$L$ 与 $b,k$ 强对易，容许在 $b$ 带内计算。对**输入** $a,b$ 用光滑非负二幂分割，$a$ 尺度 $A=1,2,4,\dots$，第一段含 $0\le a\le1$，其余支在 $[A/2,2A]$。$b$ 尺度 $B=2^j$，$j\in\mathbb Z$，支在 $[B/2,2B]$。本页字母 $B$ 专指此尺度。各段的一定阶对数导数一致有界，第一段在零附近为常数。记局部化的波为 $f_{AB}^\epsilon$。置
$$
      l=\sqrt{AB},\qquad W_{AB}=(1+B)^{-N}\min(1,l^{-1/2}),\qquad
                         d_{AB}=\sqrt B+A^{-1/2}.
$$
对任意固定大 $N$，下列常数允许依赖 $N$ 和固定截断形状。

**分块界。** 记 $f=f_{AB}^\epsilon$。对任意固定整数 $n\ge0$，$f$ 也可以换为 $(1+k^2)^n f$。有
$$
 \begin{gathered}
 \|f\|\lesssim W_{AB},\qquad
 \|\sqrt Q f\|\lesssim d_{AB} W_{AB},\\
 \|L f\|\lesssim A^{-1} W_{AB},\qquad
 \|L a f\|\lesssim W_{AB},\qquad
 \|\sqrt Q L f\|\lesssim d_{AB} A^{-1} W_{AB}.                       \tag{2}
 \end{gathered}
$$
故由 [domain (7)](domain.md)，
$$
               \|\sqrt E\, L f\|\lesssim d_{AB} W_{AB}.              \tag{3}
$$
确实 $\|\sqrt a f\|\lesssim\sqrt A W_{AB}$，$d_{AB}\ge A^{-1/2}$，$b$ 带不变。各固定 $A,B$ 上 (2) 与 (3) 所控制的向量还在 $\epsilon\downarrow0$ 时强收敛。

## 验证分块界

令 $m=M^2$，仍按 $c_T,w,\ell$ 分三类。前两类偏振公式见 [flux](flux.md#负半层的边界)，另有
$$
  T_{yy}=(k^2-M^2)c_T+M^2\ell-2kM w,\qquad
  T_{yu}=-a(Mw-k c_T)-(k/b)T_{yy}.
$$
第一式用 $e=e_i-(k/b)n$ 展开，第二式用守恒。各项可写为 $M^j F_j(m,k,b)$，$j=0,1,2$ 分别配 $c_T,w,\ell$。在本带上 $|k|,M\le C l$。对于任意固定的有限阶 $s,i$，有
$$
 |\partial_m^s\partial_k^i F_j|
 \le C_{s,i,N'}\, l^{-j-2s}(1+l^{-1})^i
          (A^{-1}+l^{-1})(1+B+|k|)^{-N'}.                           \tag{4}
$$
$\partial_k$ 固定 $m,b$。说明各因子来源如下。

* 不含额外 $u$ 的 $\theta_-$ 积分有 $(1+a)^{-1}$ 衰减，含 $u$ 时为 $(1+a)^{-2}$。每次对 $a$ 求导多一因子 $u$ 和一次衰减。确实对 $u^d\theta_-(u)$ 乘固定光滑紧支函数分部 $d+1$ 次，阶跃微分的各项在宽 $\epsilon$ 上的 $L^1$ 一致有界。对 $v\rho,\rho$ 分别取 $b^{-2},b^{-1}$ 乘大 $b$ 迅降，如 [flux (5)](flux.md)。对 $y$ 任意次分部获得 $k$ 的迅降。上述各操作可同时进行，法向阶跃只含 $u$。
* 因此 $j_v$ 不拆偏振时的量级至多 $A^{-1}$。$j_y$ 的 $v T_{yv}$ 给 $b^{-2}b\,O(l)A^{-1}=O(l^{-1})$，$u T_{yu}$ 给 $b^{-1}O(A l)A^{-2}=O(l^{-1})$。在各偏振多项式中取出 $M^j$，相应上盖少 $l^j$，其余均为 $k,m$ 的多项式乘 $b$ 的幂和上述积分。
* $a=(m+k^2)/(2b)$，故 $m$ 微分付 $l^{-2}$，$k$ 微分付 $l^{-1}$ 或常数，分割自身同样。额外的 $(1+k^2)^n$ 由 $N'$ 付清。所有界在 $\epsilon=0$ 也成立，固定带的各阶系数随 $\epsilon\downarrow0$ 收敛，由 $u$ 积分的有界收敛。

对 $db\,dk\,dM/b$ 的体积先提出 $b$ 衰减，$M$ 长度 $O(l)$，带迅降的 $k$ 长度 $O(\min(1,l))$。于是范数上盖
$$
      C(1+B)^{-N'}(A^{-1}+l^{-1})\sqrt{l\min(1,l)}
                                  \lesssim W_{AB},
$$
因为 $l/A\le\sqrt B$，可加大 $N'$。$Y=i\partial_k$ 多付 $1+l^{-1}$。参考算子 $h_j$ 作用一次多付 $l^{-2}$，用
$$
     h_j(M^j F_j)=-M^j((4j+2)\partial_m F_j+4m\partial_m^2F_j).
$$
在 $M=0$ 各次作用后仍为 $M^j$ 乘偶光滑函数，满足 [截锥稿](../parabola.md#一维质量算子) 的三个边界条件。取二次及插值给所需半整数次幂。由 [截锥 (7)](../parabola.md) 的谱尾比较，物理 $h$ 的相应幂范数也有此上盖。对 $Y f$ 逐类用相同结论。因 $0\le L\le bh$ 且与 $Y,h,b$ 强对易，每次作用 $L$ 至多付 $B/l^2=A^{-1}$，每次 $\sqrt Q$ 至多付 $C\sqrt B(1+l^{-1})=C d_{AB}$。$a f$ 相应多付 $A$。这里均在同一谱演算中先把 $L$ 换成上盖，再作用于原来的输入。没有在 $L$ 之后使用 $a\sim A$。这证明 (2) 并验证 [domain (7)](domain.md) 的域前件。对与锐阶跃之差用相同计算，固定带内得 (2) 各个范数趋零，再由该半阶估计得 (3) 收敛。

## 输出角窗

令 $J$ 遍历全部正二幂，$\Pi_J=\mathbf1_{\{J\le E<2J\}}$。对区间或固定有限个角区间的并 $I$，用 $\mathbf1_I$ 限制空间动量方向。置 $Z^\circ=Z-\mathbb E_X(Z)\Omega$，这里 $\mathbb E_X(Z)$ 是逐纤维真空期望的有界中心乘法。对某个 $p'>1$，
$$
 \|\mathbf1_I\Pi_J V_R^{-1} Z^\circ\|
       \le C_Z |I|^{1/2}\min\{(J/R)^{p'},1\}.                        \tag{5}
$$
$C_0 A_0$ 自伴，翻号偶，支在同一固定大菱形内。其共同空间旋转的一阶导数亦然，因可在群卷积核上求导。两份中心化向量对低能投影的幂界由 [screen (5)](../screen.md) 逐纤维平方积分，所用菱形可以预先放入零时同心的更大菱形。$V_R$ 与转动对易。令 $U_\gamma$ 为转动，对 $\gamma\mapsto \mathbf1_I U_\gamma\Pi_J V_R^{-1} Z^\circ$ 使用圆周上的一阶 Sobolev 上盖，在平方积分中对角度平均恰得 $|I|/(2\pi)$ 因子，对导数亦同。这证明 (5)。非零能量处空间动量恰为零的子空间为零，因非平凡小推进将正时间轴送至不交的射线，与强连续性矛盾。

令 $W=L f_{AB}^\epsilon$。其 $b$ 仍在 $B$ 带，$|k|\le C l$。对输出 $J\gg B$，纵向空间动量模与 $J$ 可比，$|k|\le K$ 使空间方向落在总长至多 $C\min(1,K/J)$ 的角窗。若 $l\le1$，直接取 $K=C l$。若 $l>1$，分 $|k|\le1$ 及大 $k$ 二幂带，使用 (3) 的 $k$ 权和 (5) 求和，可以只付 $K=1$ 的量级。若 $J\lesssim B$ 则取整圈，允许额外付出 $C(1+B)^{1/2}$，因 $B\le1$ 时 $l\ge\sqrt B\ge B$。于是
$$
 \begin{aligned}
 R|\langle\Pi_J W,V_R^{-1} Z^\circ\rangle|
 &\le C_Z\,D_{AB}\frac{R}{J}
                          \min\{(J/R)^{p'},1\},\\
 D_{AB}
 &= (1+B)^{1/2} d_{AB} W_{AB}\min(1,l^{1/2})\\
 &\le C(1+B)^{1/2-N}(B/A)^{1/4}.                                   \tag{6}
 \end{aligned}
$$
其中一个 $J^{-1/2}$ 来自 (3)，另一个来自角窗。末行按 $l\le1$ 或 $l\ge1$ 分别用 $d_{AB}\le2A^{-1/2}$ 或 $d_{AB}\le2\sqrt B$，所以对 $A,B$ 绝对可和。$\sum_J(R/J)\min\{(J/R)^{p'},1\}$ 一致有界，且 $J/R$ 离开两侧足够大的固定倍率后尾部一致小。

对固定 $A,B$ 及 $\epsilon=0$，在 $J\to\infty$ 时，(3) 中 $\sqrt E$ 加任意所需 $k$ 权的固定向量的 $\Pi_J$ 范数趋零。因此对 $J/R$ 在固定正紧段内的有限多个二幂带，(6) 可再乘 $o(1)$。先在固定 $R$ 用 (2)–(3) 及 (6) 将 $\epsilon\downarrow0$，再按可和上盖令 $R\to\infty$，即得
$$
     \boxed{\qquad
       \lim_{R\to\infty}\lim_{\delta\downarrow0}
                  \langle L E_{R,\delta},Z\rangle=0 .\qquad}        \tag{7}
$$
这里左边**按 $b$ 带配对**，每个带内再按输入 $a$ 分割。$Z$ 可换为 $Z^\circ$ 因 $L$ 在 $b=0$ 为零。固定 $b$ 带、$\epsilon>0$ 时，$F_\epsilon$ 有法向迅降，按 $A$ 的原向量级数收敛。其 $L$ 像由 (2) 也收敛，闭性给这一带内的真正算子值。(6) 则保证各 $B$ 带配对可求和。总向量未经配对是否在 $L$ 域中，此处不作要求。
