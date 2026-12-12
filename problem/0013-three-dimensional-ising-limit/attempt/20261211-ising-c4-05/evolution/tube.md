# 二原子邻域随推进收缩时的局部能量矩阵元

**ising-c4-05 子研究，Lacia 的条件证明。** 用[实空间穿片 (2)–(4)](tomita.md)、[单侧势残差 (3)–(4)](sparse.md)以及 t16w [二原子邻域 (1)–(6)](../../20261211-conformal-locality/midpoint/tube.md)和[半圆定位 (1)–(4)](../../20261211-conformal-locality/midpoint/arc.md)。各输入保持候选状态。这里不要求实际光面位置谱给二原子集合本身正质量。$t$ 是推进参数，$\epsilon$ 另指二原子邻域半径。

## 一般矩阵元

仍在同一实际切线上，$S$ 为右楔 Tomita 算子。取 $\psi_\epsilon=e^{il b}\xi_\epsilon$，$l>0$ 固定，$\xi_\epsilon\in\operatorname{Dom}S$，在真空补空间。假定
$$
 \begin{aligned}
     \|(1+|k|)\psi_\epsilon\|+\|(1+|k|) S\psi_\epsilon\|
            &\le B_\epsilon,\\
     \|\sqrt a\,\psi_\epsilon\|+\|\sqrt a\, S\psi_\epsilon\|
            &\le B_\epsilon/\epsilon .
 \end{aligned}                                                      \tag{1}
$$
另假定在其内部位置谱支撑上，$\mu$ 至多相差 $C_0\epsilon$ 的二次 Wasserstein 距离即可成为某个至多 $n$ 原子的概率，$C_0,n$ 固定。此事件不读 $Y$，且 $S\psi_\epsilon$ 具有同一性质。

取左楔有界紧局域、平移光滑的 $C$。令 $0<t<d<1/4$，$f_d$ 为[稀疏稿末节](sparse.md#取幂次和回到正位置型)沿正半面从 $x\asymp d$ 至固定宽度的平滑带权，含固定光滑紧支横窗，$\tau=\sqrt2 t$。有
$$
 \boxed{\quad
   |\langle\tau B_t L_{f_d}B_t^* C\Omega,\psi_\epsilon\rangle|
       \le C_*\ B_\epsilon\,\frac{t}{d^2}
                 \left(\sqrt d+\sqrt\epsilon(d/t)^{1/4}
                                            +\frac{\sqrt{td}}{\epsilon}\right).
       \quad}                                                       \tag{2}
$$
同样适用于一枚 $x\asymp d$ 的平滑环窗。取 $d=t^\gamma$，$1/2<\gamma<3/5$，$\epsilon=t^{1/2}d^{1/6}$，右边至多 $C_* B_\epsilon t d^{-5/3}=o(B_\epsilon)$。这是对**随 $t$ 变化的向量**相对于其范数上盖的改进，不从固定输入的强收敛推得。

## 估计

取[单侧势残差 (3)–(4)](sparse.md#一侧位置窗的有界势残差)中 $r$ 尺度、$s\ge r$ 的一枚实局部归一乘子 $F$。$s\le1$ 时对每枚乘子分别取穿片公式中的 $W=s$，$Z=e^{-i L t s a}$。由 (1)，
$$
                 \|(1-Z)\psi_\epsilon\|
                       \le C B_\epsilon\sqrt{ts}/\epsilon .
$$
对 $X=B_t F B_t^*$ 使用[穿片 (3)](tomita.md)。若在 $1-P$ 上，则 $\mu$ 给 $[q-Y-Ds,q-Y+Ds]$ 的质量至少为 $c t/s$。给定内部谱点，取一组至多 $n$ 个原子，其概率与 $\mu$ 的二次 Wasserstein 距离至多 $2C_0\epsilon$。若该区间离这组原子距离 $h$，则运输平方费用至少为 $h^2 c t/s$。故 $q-Y$ 必在某个原子的
$$
                         D s+C\epsilon\sqrt{s/t}
$$
邻域内。对固定谱点，只用这一集合的长度上盖，不用可测地选择逼近原子。对 $Y$ 用一维 Sobolev 不等式，再对其余谱变量积分，得到
$$
       \|(1-P)\psi_\epsilon\|+\|(1-P)S\psi_\epsilon\|
             \le C B_\epsilon(\sqrt s+\sqrt\epsilon(s/t)^{1/4}).
$$
于是按[稀疏稿 (5)](sparse.md)，此次将 $Z\psi_\epsilon$ 当场换回 $\psi_\epsilon$，
$$
   |\langle B_t[F,C_t]\Omega,\psi_\epsilon\rangle|
         \le C B_\epsilon
             \left[\sqrt s+\sqrt\epsilon(s/t)^{1/4}
                                          +\sqrt{ts}/\epsilon\right].
$$
$s>1$ 用常数上盖仍成立。先按 $s=2^j r$ 求和，乘子的系数总量至多 $C r^{-2} 2^{-jp}$，$p>1$，故只留首档固定倍。再按各个 $r\gtrsim d$ 求和，三项幂次均以首档为大。乘 $\tau$ 即得 (2)。

## 用于 t16w 的移动管

令 $m_\epsilon=m_X(L,U;\epsilon)$ 取[二原子邻域稿 (1)](../../20261211-conformal-locality/midpoint/tube.md)的正长度紧段和权重紧段。用该稿末节前的
$$
       V_\epsilon=f(Y)\,\chi(W,B,Y,T)\,
                  \psi_0(V/\epsilon^2)\,\omega(Y) S_0,\qquad
                            S_0=J_\ell H .
$$
这里 $S_0$ 为实的余弦平台波，与 Tomita 算子 $S$ 不同。$\epsilon$ 的几何常数按邻域稿 (4)–(6) 选定。$\chi$ 的支撑可再限在组内均值 $u<v$ 分别处于两枚固定小横窗的稍大邻域中，仍覆盖该稿 (5) 的全部必要支撑。分组函数 $\theta$ 可在这两枚稍大邻域再加正余量后分别恒零、恒一。$V$ 是组内平方偏差。由邻域稿，$V_\epsilon$ 的支撑满足 (1) 前后的概率条件，且
$$
   \|V_\epsilon\|+\epsilon\|\sqrt{k^2+M^2}\,V_\epsilon\|
                            \le C\sqrt{m_\epsilon}.
$$
用到的邻域距离在单位方差坐标，换回实际概率后乘长度 $\Lambda$，它在固定紧段。

还有 $\|k V_\epsilon\|\le C\sqrt{m_\epsilon}$，这里不能直接丢掉上一式中的 $\epsilon$。对 $Y$ 微分时，位置概率整体平移。在邻域稿 (6) 的一阶公式取速度恒一，两组内线性偏差的积分因均值定义正好为零。因此
$$
      \partial_Y V=p\big(\theta'(x)
                        [(x-v)^2-(x-u)^2]\big),\qquad
                         |\partial_Y V|\le C V
$$
于 $\chi$ 支撑。这里 $p$ 表含 $Y$ 的完整位置概率。最后一界因 $\theta'$ 支撑紧且与 $u,v$ 均隔正距，该处两组加权平方和有正下盖。故 $\partial_Y\psi_0(V/\epsilon^2)$ 一致有界。其余系数的 $Y$ 导数也一致有界，$B=p(x\theta)$ 用 $\theta+x\theta'$，$T=Y^2+\Lambda^2$ 用 $2Y$。所有非零项都限在同一邻域和固定 $Y$ 紧集。以该稿的 $\mathbf1_{\Lambda\in L}S_0=-2\mathbf1_{\Lambda\in L}Z_0$ 得到所需估计，$Z_0$ 为该稿接触波。

取实光滑 $h$ 紧支于 $(2l,\infty)$，积分为零，令
$$
           \psi_\epsilon(b)=\widehat h_+(b)V_\epsilon,\qquad
                       \widehat h_+(b)=\int e^{ib v}h(v)\,dv .
$$
在 $db/b$ 光向表示，$\widehat h_+(b)=O(b)$ 于零且高频快降，故再乘 $b^{-1/2}$ 仍二次可积。$a=(k^2+M^2)/(2b)$。$V_\epsilon$ 对楔的内部共轭为实，因剖面、$Y$、实迹槽及实截断均保持该实结构。对 $h$ 及其左移 $l$ 后的波，按[剖面稿的模半圈](../../20261211-conformal-locality/shellflux/profile.md#缺口内的模位移)取右楔的正半圈即可，正支撑使指数在上半平面衰减，终值为共轭。因此 $\psi_\epsilon=e^{il b}\xi_\epsilon$，$S\psi_\epsilon=\psi_\epsilon$，可在 (1) 取 $B_\epsilon=C\sqrt{m_\epsilon}$。若 $m_\epsilon=0$，按零向量解释。

**界限。** 这给出了[二原子必要下盖](../../20261211-conformal-locality/midpoint/tube.md)所用移动波与一侧局部位置能量的弱配对。没有将 $C$ 取成依 $t$ 改变的高频磁乘积，也未得到 $m_\epsilon$ 本身的上盖。特别 (2) 尚不足以推出 C。
