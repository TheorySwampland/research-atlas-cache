# 旋转余项在两份双代表间的精确转置

ising-03，Lacia。2026-12-12 UTC，条件证明。采用[变形楔配对](phase.md)、07 [反向旋转 (3)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md)、02 [双代表 (6)、(12)–(13a)](../../20261211-ising-c4-02-entropy/audit/disjoint.md)、[权重变分中的图稠密性](../segment/orbit.md#混合公式的域)及全部上游。四份本机 Git blob 前缀依次为 6bcb7744、7969ec24、52af5bbc、75ada8b0。用单壳稿所在的实际切线有限中心窗版本。下文先固定剖面和频率，再取真空波极限。

## 记号和结论

内积第一槽反线性。保持 $v$ 的零旋转记 $N$，$a,b$ 为 $u,v$ 平移生成元。取实 $f\in C_c^\infty(\mathbb R)$，
\[
       l_f(y)=yf(y)-2\int_{-\infty}^y f(t)\,dt,\qquad
       T_f=[N,H_f]-[a,H_{l_f}] .
\]
写 $\mathcal V=\operatorname{Dom}\sqrt{1+a}$，$\mathcal D$ 为 $v_0\in\mathcal V$ 且 $N v_0\in\mathcal V^*$ 的联合谱图，$\mathcal V_\infty,\mathcal D_\infty$ 表分别对所有 $(1+b)^j v_0$ 要求相应图。$\mathcal D_\infty$ 在本页专指该联合谱图，普通全平移光滑域另行写明。$T_f$ 作为反对称型在两份 $\mathcal D_\infty$ 间连续，因[图乘子](../segment/orbit.md#混合公式的域) $H_f,H_{l_f}$ 保持 $\mathcal V_\infty$，$a$ 项用双半阶，$N$ 项用 $\mathcal V^*,\mathcal V$。

写 $\mathcal W,\mathcal W'$ 为物理右楔、对楔代数。下文考虑一对代表
\[
                 z=C\Omega=C'\Omega,\qquad
                  C\in\mathcal W,\quad C'\in\mathcal W'.
\]
假设 $z\in\mathcal D_\infty$，$C^*\Omega,C'^*\Omega\in\mathcal V_\infty$，且 $C,C'$ 有任意固定阶的有界 $b$ 交换子。类似地，$y=M\Omega=M'\Omega$ 也满足这些要求。实际上只须有限个 $b$ 交换子，以下不优化阶数。

以 $j$ 表正纵半轴 $v f' T_{vv}$ 的广义真空波，$-j$ 为负纵半轴的波。即正半轴用 $\int_0^\infty v e^{ibv}dv=-b^{-2}$ 于 $b>0$，取与[变形楔配对](phase.md#对消时的两个内积)相同的带权极限。则
\[
 \boxed{\qquad
     \langle T_f z,y\rangle
          = -i\,\langle j,(C'^*-C^*)y\rangle
          = -i\,\langle (M'^*-M^*)z,j\rangle .
       \qquad}                                                      \tag{1}
\]
系数采用 07 旋转 (5) 里的实流归一。若 $j$ 的定义另乘实常数，应相应除去。右侧以 $(1+a)^{-1/2}(1+b)^{-1}$ 及正阶图配对。等式没有给 $T_f z$ 无权向量范数。

另设 $B\in\mathcal W$，有各阶有界 $b$ 交换子，$B\Omega\in\mathcal D_\infty$，$B^*\Omega\in\mathcal V_\infty$，并在正侧小 $u$ 与[变形楔配对 (3)](phase.md#对消时的两个内积)的近段交换。令 $j_{\rm far}$ 为所余的远端，$j_{\rm near}=j-j_{\rm far}$ 由 $0\le v\le 2L$ 的实近窗给出。只要求近窗在零点附近恒一。则
\[
 \boxed{\qquad
    \langle T_f z,B\Omega\rangle
      =-i\left\{\langle j_{\rm far},C'^* B\Omega\rangle
                    -\langle C'B^*\Omega,j_{\rm far}\rangle\right\}.
       \qquad}                                                      \tag{2}
\]
特别在 (2) 中不要求 $B\Omega$ 有对楔代表。此处的 $z$ 也可以是保留两份代表的联合谱滤子向量。

## 原测试的精确公式

先取 $z$ 为[单壳稿](../segment/turn.md)一枚原点推进 Gaussian 测试。该稿 (3) 有有界余项。这里利用弱极限把它消去。按 07 旋转证明取 $\lambda_\delta$、纵远端 $L_0=1/\delta$、阶跃宽度 $\delta$，扩楔推进向量 $z_\delta=C_\delta\Omega=C'_\delta\Omega$，另有推进截尾 $z_\delta^0$。使用与 02 双代表稿相同的扩楔，即两方向都取 $4\delta$ 的余量。取[07 旋转 (5)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md#反向零旋转)作用于 $z_\delta$，用固定平移和 Poincaré 光滑向量作弱测试。

* 左端 $i[N,F_{f,\delta,L_0}]z_\delta$ 弱测得 $i[N,H_f]z$。用局部流在 $z_\delta,Nz_\delta$ 上强收敛，把外面的 $N$ 移至测试端。这里 $Nz_\delta$ 为同类扩楔测试的有限和，见 07 的 (3)。
* 局部 $K^{\rm loc}_{l_f,\delta,L_0}z_\delta$ 与 $K_{l_f,\delta}z_\delta^0$ 的差弱趋零。用 02 (12)、(13a) 两种半片代表，差只剩 $K$ 的远端真空波，在 $b\gtrsim1$ 的任意固定正下界以上范数趋零，整个范数一致有界，且无 $b=0$ 真空项，故弱趋零。两代表强星收敛。原函数 $l_f$ 可有常数尾，依 07 的 (4) 先截横向再去截断，真空估计只用 $\|l_f'\|_2$。余下 $K_{l_f,\delta}$ 是 $i[a,H_{l_f}]$ 的法向型平均，因 $z_\delta^0\to z$ 在每个平移图成立，用 02 双代表稿 (2) 和强连续性得极限 $i[a,H_{l_f}]z$。这里没有以 $\delta^{-1}\|b(z_\delta^0-z)\|$ 估误差。
* 含 $L_0^{-1}\zeta'(v/L_0)y f(y)T_{uv}$ 的两份真空波同样范数有界且弱趋零。由 $T_{uv}$ 的 $C ab$ 上盖及 $(1+\delta a+b/\delta)^{-n}$，在 $db\,dk\,dM_{\rm mass}/b$ 参考测度中置 $b=\delta B$，质量长至多按 $C\sqrt B$ 及迅降计。固定 $b$ 正下界以外趋零，故与 $K$ 项一样处理。
* 中间的 $v f' T_{vv}$ 项按 02 (13a) 交换。两波在负阶双权图分别趋于 $j,-j$，由[配对稿 (3) 的去截断](phase.md#对消时的两个内积)同一纵向二次分部。用相应正阶图中两代表伴随的强收敛。确实扩楔到原点的变换对每个实推进参数都只是趋于零的平移，平移导数的积分仍有 Gaussian 对所有固定指数的共同上盖。伴随及任意固定次平移交换子逐项强收敛，所以在整阶混合图及半阶图均强收敛。

因此 $i T_f z=-(C'-C)j$，即 $T_f z=i(C'-C)j$，先对光滑端，继而对 $\mathcal D_\infty$ 按图连续性成立。这里继承 02、07 的通量及两代表输入，并不另由类空性推出零面通量。每个 $f$ 固定即可，无需上述弱趋零对移动的频率一致。

## 交换的两因子在半阶图上

若 $P\in\mathcal W'$，$Q\in\mathcal W$，则
\[
  \boxed{\quad
     \|\sqrt a\,P Q\Omega\|
          \le\|P\|\|\sqrt a\,Q\Omega\|
                       +\|Q\|\|\sqrt a\,P\Omega\|.
       \quad}                                                       \tag{3}
\]
由 $t\ge0$ 时 $P_t=e^{ita}P e^{-ita}\in\mathcal W'$，
\[
      (e^{ita}-1)P Q\Omega
        =P_t(e^{ita}-1)Q\Omega+Q(e^{ita}-1)P\Omega .                 \tag{4}
\]
对 $dt/t^2$ 取二次范数，用
$\int_0^\infty |e^{it\alpha}-1|^2dt/t^2=c\alpha$ 于 $\alpha\ge0$ 即得。初始左侧允许无穷，结论本身给出域。

若 $P,Q$ 另有各阶有界 $b$ 交换子，且 $P\Omega,Q\Omega\in\mathcal V_\infty$，则 $P Q\Omega\in\mathcal V_\infty$。确实各 $b$ 交换子仍在原楔代数，取向内平移的一侧强导数即可。每个 $b^j P Q\Omega$ 是有限个交换子乘积作用于真空，用 (3)。特别是 (1)、(2) 中的所有向量都在需要的正阶图。如 $C^*y=C^*M'\Omega$、$C'^*y=C'^* M\Omega$，两处必须分取不同的代表。

## 双代表转置

先令 $z$ 为原测试，$y$ 有所列双代表。以负 $u$、正 $v$ 的紧截断作 $j$，其应力涂抹 $J_+$ 与 $C',M'$ 都交换。类似的 $J_-$ 与 $C,M$ 都交换。两个 $u$ 窗可分别取于零点不同的侧，仍得到 $j,-j$。有
\[
       \langle C'J_+\Omega,y\rangle
            =\langle z,M'J_+\Omega\rangle,\qquad
       \langle C J_-\Omega,y\rangle
            =\langle z,M J_-\Omega\rangle .
\]
只用了实窗的对称性与从属代数交换。由 (3) 的图界及负阶双权收敛，取极限得到 (1)。同样原测试已有 (2)，见[配对稿 (3)](phase.md#对消时的两个内积)。

把 $y$ 固定，若 $M,M'$ 还具有有界的任意阶 $a,b$ 混合交换子，则 (1) 最右式对全部 $\mathcal D_\infty$ 中的 $z$ 连续。这时按权重变分稿所列的原测试图稠密性即可在 $z$ 槽推广。利用 $T_f$ 的形式反对称及交换两槽，得到

\[
            \langle T_f z,v_0\rangle
                      =-i\langle j,(C'^*-C^*)v_0\rangle            \tag{5}
\]
对有上述额外混合交换子的双代表 $z$ 和任意 $v_0\in\mathcal D_\infty$ 成立。因而对这种 $z$ 也有 (2)：从 (5) 出发，照[配对稿 (3)](phase.md#对消时的两个内积)的交换证明即可，用 $C'_\epsilon$ 的法向小平移处理正近片。

## 同时磨光两份代表

为撤去有界 $a$ 交换子的附加条件，不能仅将一个代表沿 $u$ 的同一方向平移。对 $\alpha\ge0$ 取
\[
                   m_n(\alpha)=\exp\big(-(\alpha/n)^{1/4}\big).
\]
它有两份实轴延拓，各自是一次可积核的 Fourier 变换
$m_n^\pm(\alpha)=\int\eta_n^\pm(t)e^{it\alpha}dt$，$\eta_n^+$ 支在正半轴，$\eta_n^-$ 支在负半轴，两份核的各阶导数一次可积。具体取 $z^{1/4}$ 在上、下半平面的主支边值。因 $\Re z^{1/4}\ge c|z|^{1/4}$，闭半圆积分给支撑，原点小圆贡献趋零。一次可积性只需在 $n=1$ 验。各边值减去一枚原点附近为一的光滑紧窗，在零点附近的第 $j$ 阶导数至多 $C_j|\alpha|^{1/4-j}$。逆变换在 $|\alpha|\le1/|t|$ 直接积，在外段分部两次得 $O((1+|t|)^{-5/4})$，可在分界用光滑窗。乘 $\alpha^k$ 后同理。按伸缩得核一次范数对 $n$ 一致。

以负半轴核对 $C$ 作 $\operatorname{Ad}e^{ita}$ 平均，正半轴核对 $C'$ 作同样平均。所得 $C_n,C'_n$ 仍在原楔，真空向量相同，均为 $z_n=m_n(a)z$。它们满足所需的有界混合交换子，因为 $a$ 微分只落在核上，$b$ 交换子直接通过。两算子及其伴随强收敛，且各固定阶 $b$ 交换子也如此，核总积分一且绝对值尾随伸缩消失。因 $a$ 与 $N,b$ 强对易，$z_n\to z$ 在 $\mathcal D_\infty$ 中成立。伴随真空向量也在 $\mathcal V_\infty$ 里收敛，乘子为 $\overline{m_n^\pm(-a)}$，有界且逐点趋一。

最后用 (5) 测 $y$，也用 (2) 测 $B\Omega$。右侧的正阶双权图向量均普通强收敛，且由 (3) 及 $b$ 交换子有一致图上盖，故按图弱收敛。左端取 $\mathcal D_\infty$ 强极限。给出一般 $z$ 的 (2) 及 (1) 第一等式；交换 $z,y$ 再用反对称得到 (1) 第二等式。

**范围。** 对 $B$ 无对楔代表的情形只用了 $B^*$ 作用于真空、$C'^*$ 作用于 $B\Omega$ 一类的正阶图，未将任意有界楔代表当成半阶图乘子。对未满足 $\mathcal D_\infty$ 的输入，本稿没有定义 $T_f$ 配对。
