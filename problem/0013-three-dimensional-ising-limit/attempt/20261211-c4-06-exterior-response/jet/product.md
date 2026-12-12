# 两磁窗共同法向移动的一阶消去

Lacia，ising-06。取[反向实位移 (1)–(4)](hyperbola.md)、[严格负转移 (1)–(9)](transfer.md)的设定及上游。另用 [08 有界光面位移](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)的 [02 指定纤维版本](../../20261211-ising-c4-02-entropy/balance/ward.md)、t16w [外磁窗的局域式 (2)–(3)](../../20261211-conformal-locality/shellflux/outside.md)（Git blob `b5fdcd0c`）与[双磁点有限能带](../../20261211-conformal-locality/shellflux/shift.md#真实两磁点的变换)。关于实际切线的前提均取候选。与 t16w [双楔稿 (1)](../../20261211-conformal-locality/shellflux/twin.md)及[应力波 (2)](../../20261211-conformal-locality/shellflux/packet.md)相比，这里使用任意内部测试、固定有限阶横向导数和较低法向图阶，要求横质心在开间隙中。共同的法向热时有固定宽度的对数 Gaussian 平滑。

## 结论

两零坐标为 $u,v$，平移动量 $a,b$，$2ab=M^2+k^2$，$E=1+a+b$。两磁点位于 $u=v=0$，横窗 $I<J$ 有正间隔。$\eta\in C_c^\infty(I\times J)$，$\Psi_\eta$ 为去真空后的波。设 $g$ 实光滑紧支，支撑离两横窗有正距。取 $K\Subset(\sup I,\inf J)$，$0<b_0<R$，$\delta=\beta-1/2<r<1/2$。令
$$
        F(p)=\int_\mathbb R q_0(w)e^{-e^w p}\,dw
$$
其中 $q_0$ 是固定的 Gaussian 概率密度。则有 $\gamma>0$、整数 $n$ 使
$$
  \boxed{\quad
      |\langle H_g\xi,F(\epsilon a)\Psi_\eta\rangle|
         \le C\epsilon^{1+\gamma} N_n(\xi),\qquad
     N_n(\xi)=\sum_{j=0}^n\|E^r k^j\xi\| ,
   \quad}                                                           \tag{1}
$$
其中 $\xi$ 支于 $b\in[b_0,R],Y=i\partial_k\in K$，$0<\epsilon\le1$。常数可用固定有限阶横窗半范数控制。$q_0$ 乘任一固定多项式后仍可用。与直接使用单腿消去的区别是此处热截断为 $F(\epsilon a)$，不选定磁腿。

## 楔中的乘法

先取 $\eta=f\otimes j$ 为实乘积窗。用[负转移稿](transfer.md)的 $A,B$。当 $A$ 在 $u<0<v$ 内作实光滑紧支涂抹、$B$ 在反楔内作实光滑紧支涂抹时，有
$$
     \langle H_g\xi,A B\Omega\rangle
             =\langle B\xi,H_g A\Omega\rangle+
                      \langle A\xi,H_g B\Omega\rangle .             \tag{2}
$$
先设 $g\ge0$，$V=e^{i\lambda H_g}$，$\lambda\ge0$，$\xi\in\mathcal E_{1/2}$ 且 $b$ 带有界。因 $V$ 向内，$V A V^*$ 的闭包与 $B$ 分属互相对易的代数。故
$$
     \langle\xi,V A B\Omega\rangle
       =\langle B\xi,V A\Omega\rangle+
                  \langle A V^*\xi,(1-V^*) B\Omega\rangle .
$$
左边先把 $A$ 移至 $V^*\xi$，给右边第二项加上 $\langle V A V^*\xi,B\Omega\rangle$，后者再弱交换即可。这里普通时空窗将 $\operatorname{Dom}(E^{1/2}(1+b)^2)$ 连续送入 Hilbert 空间，$V,V^*$ 在此图有界并强连续。故所需两槽均在域内。对闭对称从属算子的弱交换可先分别用极分解截断 $A\mathbf1_{|A|\le N}$ 和 $B\mathbf1_{|B|\le N}$，在对应域上取算子与伴随的极限。伴随的截断在原闭算子的域中收敛到同一值。只在 $\lambda=0$ 取一次右导数，因第二项有 $(1-V^*)B\Omega$，无需对其第一槽求导。由 $H_g\le\|g\|_\infty b$ 可取导，得 (2)。任一实紧窗可写成两枚同样避开端点的非负窗之差。若两楔方向对调，先交换两个磁场。复测试按线性扩展，对移到第一槽的磁窗取共轭。

在 $A,B$ 的横窗上取前述 $f,j$。沿 $u$ 方向分别在两个反号半轴涂抹，令各自 $v$ 坐标从相应楔内趋零。结论是，对 $\sigma=\pm1$，
$$
 \begin{split}
   &\langle H_g\xi,\Delta(\sigma s,-\sigma t)\rangle\\
   &\quad =
    \langle (B(-\sigma t)-B(0))\xi,H_g A(\sigma s)\Omega\rangle\\
   &\qquad\quad+
    \langle (A(\sigma s)-A(0))\xi,H_g B(-\sigma t)\Omega\rangle,
                              \qquad s,t>0 ,                         \tag{3}
 \end{split}
$$
按两实变量的涂抹解释。这里 $\Delta$ 包括减去两份单腿和加回未移动波。第三份常数配对为零，因为 $H_g\Psi_\eta=0$。下面说明取极限的细节。

* 左端先只看未减去的双腿项，投影在 $b\le R$ 后取极限。对有界普通能带由两磁点在严格类空处的光滑性即可。没有 $a$ 上界时，双磁点核投影至 $E\le N$ 的范数至多按 $N$ 和位置大小的固定多项式增长。这里 $u$ 可大，$v$ 分别留在所需的两个闭半轴内，故类空间隔平方至少固定横距的平方。在局部 Fourier 截断证明中可取半径为 $c/(1+|u_1|+|u_2|)$ 的邻域，全部温和费用仍为多项式。对输出 $a$ 的每一幂可把共同 $u$ 导数移到测试上，从而在 $b$ 有上界时尾部一致迅降。因此两条实轴上任意在零处全阶平坦的 Schwartz 核都可用。去掉 $v$ 涂抹后，左端由[位移公式](../../20261211-conformal-locality/shellflux/shift.md#真实两磁点的变换)正是 $U_y(\sigma s)U_z(-\sigma t)\Psi$ 的配对，真空项由 $H_g$ 消去。
* 一条腿的 $u$ 恒为零时，对应磁窗先保留 $v$ 的光滑近似单位。此时不对贴零的 $u$ 核用上一条的共同微分估计。具体用[核验稿的贴零步骤](../jetcheck/audit.md#双楔和贴零)，对未移动的磁点在零面插入 $\rho(P_i)$，其中 $P_i$ 是移动端的 $b$ 剖面读数，$\rho$ 在 $[0,R]$ 邻域为一。它和 $H_g$ 均按点型对易于不动磁点。由[共同纵坐标 (2)、(4)](../../20261211-conformal-locality/marginal/axis.md)，真空槽按图去掉 $v$ 涂抹后就是单腿位移配对。内段的负转移使有效带上 $\rho(P_i)=1$，其余带的撤除只花任意幂误差，见该核验稿。因此 (3) 的锐单腿项可按频带极限直接取，或在有限格上保留这一误差。
* 对右端的每一项先在真空腿的 $u$ 变量涂抹，再在另一实变量积分。对任意固定 $v$ 光滑窗，两条 $u$ 半轴上的 Schwartz 涂抹都可由紧支乘积逼近。因磁点型及涂抹的普通图上盖只花固定阶 Schwartz 半范数，核等式延至两变量 Schwartz 涂抹。亦可先在紧盒作 Fourier 展开，再按二幂段求和。下面只用[反向位移 (2)](hyperbola.md#对数平滑)乘该文两枚整窗后的核。它在每一固定 $\epsilon$ 时是上述一类核。撤去 $v$ 涂抹由[负转移 (4)–(9)](transfer.md#位置截断的误差)的频带求和，具体的积分上盖见下节。因而 (3) 只用于这类有收敛保证的核。

## 反向形状和时间大小

只处理 (3) 右端第一项。第二项对调两轴，同一计算。固定 $t>0$，令
$$
              s_0=\epsilon^2/t,\qquad v_0=\log(\epsilon/t).
$$
将 $s=s_0e^l$ 代入，$ds/s=dl$，则带截断核为
$$
       B_\epsilon(t)\,
       \frac{q_0(l/2)B_\epsilon(s_0e^l)}
                              {4\pi\cosh(v_0+l/2)} .                \tag{4}
$$
对 $|\Im l|\le\pi/2$，$|\cosh(v_0+l/2)|\ge2^{-1/2}\cosh(v_0+\Re l/2)$。两枚整窗在该带内一致有界。因而去掉因子 $B_\epsilon(t)e^{-|v_0|}$ 后满足[负转移稿](transfer.md)的共同 Gaussian 上盖。取该稿中的 $0<\eta<\lambda$，$P=3$。当 $t\in[\epsilon^{2-c},\epsilon^c]$ 时，$s_0$ 也在同一段内，故 (1) 所需这一项至多为
$$
   C N_n(\xi)\int_{\epsilon^{2-c}}^{\epsilon^c}
                e^{-|v_0|}\big(t^\lambda s_0^{1+\eta}+\epsilon^3\big)
                                      \frac{dt}{t}
          \le C' N_n(\xi)(\epsilon^{1+\eta+\lambda}+\epsilon^3).
$$
确实 $t=\epsilon e^{-v_0}$，故正端指数为 $\eta-\lambda<0$。这里保留两次差所多得的 $t^\lambda$ 正是可积的原因。

为核对 $t$ 外段的支配，允许在[负转移的图估计](transfer.md#位置截断的误差)中只求有限次幂上盖。$B\le1$ 的各 $b'$ 带用 (5) 及任意转移的型上盖，直接相加。充分大的 $B$ 在 $I'$ 外用 (6) 的 Taylor 证明，容许任意 $s_0,t$，其费用只增 $(1+s_0+t)^{C_N}$，因只用固定阶。$I'$ 内由 (8) 强制左槽的 $|Y|\gtrsim B$，用 $\xi'$ 的空间矩支付，固定 $n$ 可选得使和收敛。故去掉 $B_\epsilon(t)$ 后有 $C N_n(\xi)(1+t+s_0+s_0^{-1})^m$ 上盖，包含涂抹趋零前的值。由[两端时间的去除](hyperbola.md#两端时间的去除)，$B_\epsilon(t)$ 使外段任意幂小。这给出 (3) 使用的支配收敛。

最后按[反向实位移 (2)–(4)](hyperbola.md)恢复两个单腿，得 (1)。起初可取 $\xi$ 具有任意高的质量正则性，再由 $M$ 截断和 (1) 的上盖取极限。该截断与 $k,Y,b$ 对易，保持横质心支撑。一般光滑 $\eta$ 在两窗内用有限阶 Fourier 半范数控制的乘积展开即可。

**限制。** (1) 没有撤掉共同热时的平滑。它也未给出当横质心趋近任一磁点时的共同常数。端点内的该估计尚不蕴含真实迹势的线段缺陷消失。
