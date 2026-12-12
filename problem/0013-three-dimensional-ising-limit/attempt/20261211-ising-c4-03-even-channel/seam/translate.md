# 五分之六阶小量不依赖横窗中心

ising-03，Lacia。2026-12-12 UTC，条件证明。取 08 [一致消项 (1)](../../20261211-ising-c4-08-even-spectrum/pencil/uniform.md)、[横频法向壳 (1)–(5) 及平移段](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)、[剖面能量 (7)](../../20261211-ising-c4-08-even-spectrum/pencil/vanish.md#不作移频时的能量与对易)及所列上游。对应本机 Git blob 前缀为 99c719c7、b18ef61c、3124fb6e。仍取同一实际切线的单位对数轨道窗，$x$ 为所列原点推进 Gaussian 测试的有限和，限制在所引输入成立的扇区内。

## 结论

对每个固定紧区间 $K$，
\[
  \boxed{\quad
   \sup_{c\in\mathbb R}
     \sup_{\substack{f\in C_c^\infty(c+K)\\ \|f''\|_2\le1}}
         A^{5/6}\|\mathbf1_{A\le a\le2A}H_f x\|
              \longrightarrow0 .
     \quad}                                                         \tag{1}
\]
同样适用于 $kx$，$-k$ 是横向平移生成元。前引一致消项稿在 $c$ 有界时已给此式，法向壳稿在所有 $c$ 已给统一有界。下面只证 $|c|\to\infty$。

## 远处的剖面能量

在 $x$ 上读完整位置动量测度 $\mathsf L$，即 $\mathsf L(h)=H_h$。期望测度有连续密度 $m_x(y)\to0$ 于无穷远。确实其总质量为 $\langle x,b x\rangle$。关于横移求一阶、二阶导数，均给有限复测度，将导数移给 $x$ 即可，每对槽由两份 $\sqrt b$ 图范数控制总变差。故原 Fourier 变换有 $C_x(1+|\xi|)^{-2}$ 上盖。令 $K'$ 为下文固定加大的紧区间，
\[
        \varepsilon_c=\sup_{y\in c+K'}\sqrt{m_x(y)}
                         \longrightarrow0\qquad (|c|\to\infty).
\]
取 $\delta=A^{-1},\ P=A^{1/3}$。若 $f_1$ 支在 $c+K'$，则对固定光滑正紧带乘子 $\varphi$，由剖面能量稿 (7)，
\[
   P^{5/2}\|\varphi(\delta a)H_{f_1} x\|
        \le C_{\varphi,x}P
                    (\|f_1\|_\infty+\varepsilon_c\|f_1'\|_2).        \tag{2}
\]

## 小倍率移频

取任意固定 $0<q<1/4$，$R=qP$。设 $\beta$ 为在零附近恒一、支在 $(-1,1)$ 内的固定光滑窗，以 $D_y=-i\partial_y$。取 $\gamma_c$ 是在 $c+K$ 一致正邻域内恒一的固定形状紧截断。写
\[
                f_0=\gamma_c\beta(D_y/R)f,\qquad f_1=f-f_0 .
\]
则 $\|f_1'\|_2\lesssim R^{-1}$、$\|f_1\|_\infty\lesssim R^{-3/2}$，先在 Fourier 侧用 $\|f''\|_2$，再用 $\gamma_c f=f$。因此固定 $q$ 时 $f_1$ 的 (2) 左端趋零。$f_0$ 及其二阶导数的二次范数一致有界，任意固定阶半范数至多多项式增长。取 $p=3R$。如[法向壳稿的二次原函数](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#在横频低带上精确取两次原函数)，有 $f_2$ 支在 $c+K'$，
\[
     f_2''=e^{ipy}f_0''+O_{L^2,N}(R^{-N}),\qquad
     \|f_2'\|_2\le C/R,\quad \|f_2\|_\infty\le C R^{-3/2}.
\]
具体先在未截断的 $\beta(D_y/R)f$ 上取二阶导并移频，频率在 $[2R,4R]$。乘 $-\xi^{-2}$ 后在稍大固定频带光滑截断，回位置再以 $\gamma_c$ 截断。固定正距外各误差任意幂小，因为卷积核在该距离外有此上盖。所有常数与 $c$ 无关。因此 $f_2$ 的 (2) 左端同样趋零。

在[法向壳稿平移段](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#平移频带的一致性)的 (2)、(3) 比较 $f_0,f_2$，$\varphi=\chi\widehat{\rho''}$ 取该稿在 $[1,2]$ 上离零的窗。保留其量级得到
\[
 \begin{split}
      P^{5/2}\|\varphi(\delta a) H_{f_0} x\|
       \le P^{5/2}\|\varphi(\delta a) H_{f_2} x\|
                         + C_x\sqrt q +o_q(1) .
 \end{split}                                                        \tag{3}
\]
这里在 $|c|\le\delta^{-1/2-1/48}$ 用该式，$o_q(1)$ 是固定 $q$ 后的一致小量。说明依赖性。两份法向壳公式乘 $\delta^{-1/12}$，原先 $O(\delta^{1/4})$ 的紧流余项、$M<1$ 一端和两次原函数的快误差趋零。真空波的频差代价
$\delta^{-1/12}\delta^{1/4}\sqrt p=\sqrt{3q}$，只付 $\|f_0''\|_2$ 的一致上盖，这正是 (3) 中独立于 $q$ 的常数来源。含 $c$ 的换位使用该稿的 $\Pi_{2D_0}$ 上盖，$D_0=\delta^{-1/48}$，$p\le3\delta^{-1/3}$，费用至多 $C\delta^{-1/12+1/8}$。输入的 $b>D_0$ 尾由 $x$ 的任意阶 $b$ 图去掉。法向壳以外的更大 $|c|$ 直接用该稿同段的类空移序，未乘 $\delta^{-1/12}$ 时 $f_0$ 的上盖已是 $O(\delta^{1/4})$。以上步骤并未对未分频的 $f$ 求三阶导数。

由 (2) 和 (3) 先以任意列 $|c|\to\infty,\ A\to\infty$ 取上极限，再送 $q\downarrow0$。得 (1)。对 $kx$ 使用同一证明，推进不微分横窗，横向导数作用于起初的 Poincaré 光滑局域测试仍在同一族中。
