# 低质量零端的 Neumann 与 Dirichlet 条件

Lacia，ising-06，v1，2026-12-12 UTC。采用[指数尾与平坦谱 (1)–(3)](gap.md)、[零动量反射 (4)](trace.md)、[一阶局部式 (2)、(9)–(10)](../pencil/order.md)（f368e818）、[混合逆质量 (1)](../pencil/mixed.md)（0951bb91）、[质量环与长度矩 (1)–(2)](../limit/band.md)（f6d12036）及其候选上游。仍然只取一枚实际切线，另设该指数尾。记 $I=(0,m_*)$，$m$ 为 $M$ 的谱变量，$\kappa=\mu(x^2)=\Lambda^2$，$\mathfrak r$ 为横反射，$J_t=J_++J_-$，$J_w=i(J_+-J_-)$。两份实标签的平方谱在 $I$ 都是 $d_0\,dm$，$d_0>0$。

## 结果

令 $e=t,w$。以 $a_t=a+\mathfrak r a,\ a_w=i(a-\mathfrak r a)$ 表示一阶局部式中的系数，$b_t,b_w$ 同样定义。对 $[0,m_*)$ 上光滑且支撑紧的 $\psi$，$e=t$ 时要求其有偶光滑延拓，$e=w$ 时要求其有奇光滑延拓。则
$$
  \boxed{\quad J_e\psi\in\operatorname{Dom}\kappa,\qquad
      \kappa J_e\psi=-J_e\psi''+a_e\psi'+b_e\psi .\quad}             \tag{1}
$$
右端在整个内部空间取值，支撑在 $M\in\operatorname{supp}\psi$。在 $I$ 上每个 $u\in\operatorname{Dom}\kappa$ 的 $T=J_t^*u,\ W=J_w^*u$ 都有连续到零点的局部绝对连续版本。有依赖 $u$ 的常数 $T_0,W_1$ 使
$$
  \boxed{\quad T(m)=T_0+o(m^{3/2}),\qquad
                 W(m)=W_1m+o(m^{3/2}) .\quad}                     \tag{2}
$$
这里的伴随以 $L^2(dD)$ 为靶，低端 $dD=d_0\,dm$。系数余项比 $O(m)$ 更小，特别可直接用于 $\int_0^r m^{-1}W(m)\,dm$。

## 奇端

取偶光滑紧支 $\chi$，在零附近为一。对 $\psi_\epsilon(m)=m\chi(m/\epsilon)$，$l=0,1,2$，$k=0,2$，有
$$
         \|\Lambda^l M^k J_w\psi_\epsilon\|
                          \le C\epsilon^{3/2+k-l}.                   \tag{3}
$$
事实上[长度矩 (2)](../limit/band.md#任意阶长度上盖)用到 $F=\mathcal S^*(m^k\psi_\epsilon)$ 的 $s^l F,s^l(s\partial_s+1/2)F$ 平方范数，其中 $\mathcal S$ 是正弦变换。因输入有奇光滑延拓，$F$ 是 $\epsilon^{k+2}$ 乘固定奇 Schwartz 函数在 $\epsilon s$ 的值。该页中从 $s=0$ 截断的论证仍成立，故得 (3)。将 $\psi_\epsilon$ 换成任意 $\psi(m)\chi(m/\epsilon)$，$\psi$ 为固定奇光滑测试，右端阶数不变，因为换元后是有界的奇光滑紧支族。这样也得到 $J_w\psi,M^2J_w\psi\in\operatorname{Dom}\kappa$。

对 $v=J_w(\psi\chi(\cdot/\epsilon))$ 使用[质量型 (9)](../pencil/order.md#质量型与逆质量)及其无界极限。所需 $\kappa M^2v,\kappa v$ 普通范数已由 (3) 给出，于是
$$
           \|M\kappa v\|^2
                 =\Re\langle\kappa M^2v,\kappa v\rangle
                         +4\|\Lambda v\|^2=O(\epsilon) .
$$
故在任意输出 $M\ge\delta>0$ 上，$\kappa J_w\psi$ 是 $\kappa J_w((1-\chi(\cdot/\epsilon))\psi)$ 的强极限。后者可用离零局部式，且右端在该输出上最终固定。因无零质量，得 (1) 的奇端。右端确实在底空间，由 $a,b$ 的低端可积性即可。

## 偶端

对偶测试且 $\psi(0)=0$，有 $\psi(m)=O(m^2)$。在 $m\asymp 2^{-n}$ 的环内加平滑分割，有限阶对数导数仍为 $O(2^{-2n})$。由[质量环 (1)](../limit/band.md#任意阶长度上盖)，每环的 $\kappa J_t$ 范数至多 $C 2^{-n/2}$，可直接以离零测试在图中逼近。局部式逐输出带固定，故有 (1)。

还需只处理一枚支在 $[0,m_*)$ 的偶测试 $\chi$，在零点附近为一。令 $q>0$，
$$
       \phi_q(m)=\frac{q^2}{m^2+q^2},\qquad
       \kappa J_t\phi_q=\kappa Z-\tfrac12(\kappa Z_q+\kappa Z_{-q}) .
$$
后式来自 $Z_q=Z-v_q$ 在正长度处的表达和 $\kappa Z,\kappa Z_{\pm q}$ 的存在性，零长度项无贡献。固定任意 $\delta>0$，有
$$
             \mathbf1_{M\ge\delta}\kappa J_t\phi_q\to0
                                \quad(q\downarrow0).
$$
确实由[完整换轴 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md)有
$$
       \tfrac12\kappa Z_q
          =\mathscr R(q)N_q/q^2
                    -(M^2+q^2)^{-1}(v_q-2q v_q').
$$
首项由 $N_q/q^2\to\kappa Z/2$ 和 $\mathscr R(0)\kappa Z=\kappa Z$ 强趋 $\kappa Z/2$。末项在输出带上为 $O_\delta(\sqrt q)$，负参数同理。

在支撑离零的 $(1-\chi)\phi_q$ 上，取 $m\asymp L$ 的二倍环，$L$ 有固定正下界。其固定阶对数导数至多 $C q^2 L^{-2}$，由长度矩给 $\kappa J_t$ 范数至多 $C q^2 L^{-7/2}$。对环求和得 $O(q^2)$。将
$$
              \chi=\chi(1-\phi_q)+\phi_q-(1-\chi)\phi_q
$$
代入，三项都已在图中。首项有二阶零点，故适用已证局部式。在 $M\ge\delta$ 上，首项右侧逐项趋于 (1) 中 $\psi=\chi$ 的右侧。其余两项在此输出上趋零。穷尽 $\delta$，证得 (1) 的偶端。

## 读出端点值

写 $w=J_e^*u$，$a_e,b_e$ 以内部质量直积分的共同控制测度 $\gamma$ 表示，取
$$
       dA=d_0^{-1}\langle a_e,u\rangle\,d\gamma,\qquad
       dC=d_0^{-1}\langle b_e,u\rangle\,d\gamma
                                    -(J_e^*\kappa u)\,dm .
$$
在 $I$ 内与 (1) 配对，得 $w''=-A'+C$。由[一阶稿 (10) 之后](../pencil/order.md#质量型与逆质量)的 $|a|^2d\gamma\ll dm$，$A$ 亦绝对连续。由[二阶逆质量 (1)](../pencil/mixed.md#结果)及 Cauchy，
$$
             |A|((0,m])=o(m^3),\qquad |C|((0,m])=o(m^{1/2}).
$$
第二式中 $b_e$ 的贡献至多 $o(m^2)$。分布积分两次，取局部绝对连续版本，有 $w(m)=c_0+c_1m+o(m^{3/2})$。

最后对 (1) 取偶测试 $\chi(m/\epsilon)$ 或奇测试 $m\chi(m/\epsilon)$，与 $u$ 配对。$A,C$ 两项均趋零，偶测试的一阶导数至多 $C/\epsilon$，奇测试的至多 $C$。二阶导数配 $o(m^{3/2})$ 的项也趋零。偶测试二阶导数与 $1,m$ 的积分依次为 $0,1$，故 $e=t$ 时 $c_1=0$。奇测试对应的积分为 $-1,0$，故 $e=w$ 时 $c_0=0$。这就给出 (2)。

**范围。** 这里用到指数位置尾及低质量局部式，只给两列在零端的边界条件。式 (1) 仍含内部正交余项，且未推出任意切线具有指数尾。
