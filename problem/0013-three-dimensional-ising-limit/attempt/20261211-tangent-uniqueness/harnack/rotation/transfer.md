# 远楔快度平均消去固定的非零纵向转移

延续[向量半圈](tomita.md)，仍只需[整楔稿的输入 1、2](wedge.md#输入及几何)。这里取 $p=(p_0,p_1,0)$，即源的平移只在实时间和纵向，两者作二维涂抹，横窗已收入 $B_{n,p}^\pm$。假定 $m\ge1$，若原图阶为零则另需 $\sup_n\|E^\eta z_n\|<\infty$，某个 $\eta>0$。以下固定一枚实际切线，用 $P_M=\mathbf1_{A\le M}$，$T(r)$ 及 $\tau_r$ 的二维参数 $r$ 取同一平面。主要使用 t16x [远楔稿 (5)–(7)](../../../20261211-ising-kac-fold/mirror/remote.md)的条带唯一性。这里不置 $C^*C$，以两条边分别照顾两种符号，保留快度积分。这使**全部非零纵向转移**都可处理，包括把能量往上抬的部分。

## 结论与范围

任取 $L_n\to\infty$，$\|C_n\|\le1$，$C_n\in\mathcal W_+(L_n)$。令
$$
    C_n[\varphi]=\int_{\mathbb R^2}\varphi(r)\tau_r(C_n)\,d^2r,
                 \qquad
    V_k(C)=\int k(u)\alpha_u(C)\,du .
$$
固定 $\varphi$ 为 Schwartz 核，$k\in L^1(\mathbb R)$。若 $\int\varphi=0$，则
$$
       \boxed{\qquad
               \|V_k(C_n[\varphi]) z_n\|\longrightarrow0 .
           \qquad}                                                    \tag{1}
$$
可取固定紧集内的任意一批核，紧性分别按一次范数取。(1) 对 $C_n^\sharp$ 也成立。因而对任意固定的概率磨光核 $\varphi$，取[向量半圈稿](tomita.md)的整核 $k$，写 $F_n(w)=V_{k(\cdot-w)}(C_n[\varphi])$，则
$$
 \boxed{\begin{aligned}
       \|(F_n(w+i\pi)-F_n(w)^\sharp)z_n\|&\longrightarrow0,\\
       \sup_{\|H\|\le1,\,H\in\mathcal W_+(0)}
       |\omega_n(H F_n(w+2i\pi))-\omega_n(F_n(w) H)|&\longrightarrow0 .
 \end{aligned}}                                                       \tag{2}
$$
$w$ 可跑遍固定复紧集。$\varphi$ 在此可取任一固定正宽度，尤其**不再要求宽度发散**。若 $C_n$ 本身在两维平移下有一致的算子范数连续模，则 (2) 可完全省去 $\varphi$。对整个楔单位球，不施加任何连续模时，记 $G_n(w)=V_{k(\cdot-w)}(C_n)$，仍有
$$
  \boxed{\quad
       \|E^{-\gamma}(G_n(w+i\pi)-G_n(w)^\sharp)z_n\|
                          \longrightarrow0\qquad(\gamma>0).
          \quad}                                                      \tag{3}
$$
相同负图下 $\|E^{-\gamma}(\tau_r G_n(w)-G_n(w))z_n\|\to0$，一致于固定 $r$ 紧集。此页的 $(1)$–$(3)$ 全部对任意两列 $n,L_n$ 的相对速度成立。可在卷积前将 $C_n$ 换为 $\alpha_{s_n}\tau_{q_n} C_n$，只要
$$
                e^{-|s_n|}(L_n-|q_{n,0}|-|q_{n,1}|)\longrightarrow\infty.
$$
这是由两零坐标的几何余量直接给出。横向 $q_{n,2}$ 任意。要点是这时物理卷积放在推进之后。

## 点型的两条边

先取 $\widehat\varphi$ 光滑紧支，支在 $\Delta a>0$、$\Delta a<0$、$\Delta b>0$、$\Delta b<0$ 其中之一。这里 $a,b$ 分别为 $(t-x)/\sqrt2,(t+x)/\sqrt2$ 两个平移坐标的动量，谱锥给 $0\le a,b\le\sqrt2 A$。转移是输出动量减输入动量，因而在有界能带配对时 $\tau_r$ 积分乘上 $\widehat\varphi$，约定正指数。$C^\sharp$ 的转移同时反号，由 $(\tau_r C)^\sharp=\tau_{-r} C^\sharp$ 及 $\sharp$ 复线性。实推进分别将两分量乘 $e^u,e^{-u}$。

设 $D_n=C_n[\varphi]$，先在积分中将 $\varphi$ 光滑截断至 $|r|<L_n/4$，记所得为 $\widetilde D_n$。它严格在右楔内，固定阶纵时导数有一致算子上盖，撤去截断对这些导数的误差均趋零。横向光滑性若为交换定义所需，可再以横向近似单位卷积，最后在每个固定 $n$ 送回去。因为推进不动横向，所有用到的图上盖只依赖纵时导数。对整个楔先取严格内局域收缩的强星逼近，见[半圈稿 (3)、(4)](tomita.md)。

任取 $M<\infty$、任意 $\xi_n=P_M\xi_n$、$\|\xi_n\|\le1$ 及任意源参数 $p_n$。简写 $B^\pm=B_{n,p_n}^\pm$、$v_n^\pm=B^\pm\Omega$。在上条带取
$$
             f_n(w)=\langle\xi_n,B^+ U_w\widetilde D_n\Omega\rangle ,
                      \qquad 0\le\operatorname{Im} w\le\pi .
$$
逐字用[整楔稿的条带两边](wedge.md#条带的两边)，此处没有 $T(p)$，在下边、上边分别得
$$
 \begin{aligned}
       f_n(u)&=\langle \xi_n,\alpha_u D_n\, v_n^+\rangle
                                    +o(1)e^{c|u|},\\
       f_n(u+i\pi)&=\langle \xi_n,\alpha_u(D_n^\sharp)\,v_n^+\rangle
                                    +o(1)e^{c|u|}.
 \end{aligned}                                                        \tag{4}
$$
上边先把 $B^+$ 换成 $B^-$，交换后才将 $v_n^-$ 换回 $v_n^+$。两者的负图差为 $O(\delta_n)$。截断也是在交换之后撤去，故 (4) 误差无 $M_n$。两边均有 $C_M e^{c|u|}$ 上盖。原函数有同类粗上盖，可以依赖 $M_n$，故 $e^{-w^2} f_n(w)$ 在闭条带由最大值原理有一致上盖。

若 $\Delta a>0$，在充分大的正 $u$ 构成的一段开区间上，$\alpha_u D_n$ 把任何输入的 $a$ 推到 $\sqrt2 M$ 以上，故 (4) 下边主项为零。配负图时可先对 $v_n^+$ 截能带再取极限。$\Delta a<0$ 用上边的 $\alpha_u(D_n^\sharp)$，$\Delta b$ 用负 $u$ 即可。于是按 t16x [边界唯一性](../../../20261211-ising-kac-fold/mirror/remote.md#用一边的开段消失)，$f_n$ 的两条边均在任意固定紧区间上弱星趋零。确实将有界解析函数组映到圆盘，边值任一弱星聚点仍为有界解析函数边值，且在开弧上消失。Cauchy 积分在该弧解析延拓，故该聚点为零。乘回固定紧段上有界的高斯倒数即可。

因 $\xi_n,p_n$ 任意，对支在固定紧段的任一 $k\in L^1$ 得
$$
                \sup_p\|P_M V_k(D_n) B_{n,p}^+\Omega\|\to0 .          \tag{5}
$$
反射算子同样成立。没有将分布收敛换为单一快度的点值。亦没有对 $\xi_n$ 要求快度连续模。

## 恢复源的二维平移

在紧段上有精确的负图配对
$$
  P_M V_k(D_n) z_n
     =\int T(p)P_M\int k(u)\alpha_u\big(\tau_{-\Lambda_{-u}p}D_n\big)
                                         B_{n,p}^+\Omega\,du\,dp .
$$
将 $\Lambda_{-u}p$ 在 $p,u$ 的固定紧集上分成有限个直径小于 $\epsilon$ 的单元，用每单元一个固定值替换。可直接在 $p,u$ 上取有限个乘积小矩形。替换误差在 $E^{-m}$ 上至多 $C\epsilon$，因为平移核及至多 $m$ 阶时间导数的一次范数有此差，实推进停留在固定紧段，$B_{n,p}^+\Omega$ 只付固定负图。余下每项应用 (5)，将 $k$ 乘以相应区间的指示函数，$\varphi$ 作固定平移，频率支撑不变。送 $n\to\infty$ 后令 $\epsilon\downarrow0$，得到每个 $M$ 的输出截断趋零。另一方面 $V_k(D_n)z_n$ 有一致正图上盖，由平移核的固定阶微分及 $z_n$ 的正图即可，故能撤去 $P_M$。若只有分数正图，可先在算子范数和一阶图间插值。对一般 $k\in L^1$ 用算子范数截尾。

上述结论可加有限个频率片。若只有 $\int\varphi=0$，先用平滑 Fourier 截断去掉无穷远，按一次范数逼近。再去掉原点的 $\epsilon$ 邻域。具体地，取 $\widehat\rho$ 紧支且在原点附近恒一，$\rho_\epsilon(r)=\epsilon^2\rho(\epsilon r)$。因 $\varphi$ 积分为零，
$$
        \|\rho_\epsilon*\varphi\|_1
          \le \int |\varphi(r)|\,
                    \|\rho_\epsilon(\cdot-r)-\rho_\epsilon\|_1\,d^2r
                           \longrightarrow0 .
$$
紧支离零后可用光滑单位分解归入上述四类。故 (1) 成立。核族在一次范数中的紧性可用有限网处理，由 $\|V_k(C_n[\varphi])z_n\|\le C\|k\|_1\|\varphi\|_1$。

## 固定分辨率与完全无涂抹

在 (1) 中取两个概率核之差，一个是所需的固定核，另一枚是宽度 $D$ 的紧支核。对每个固定 $D$，在 (2) 的向量关系两侧均可更换核。再用[半圈稿 (1)](tomita.md)的 $O(\sqrt{\delta_n+1/D})$ 上盖，先送 $n$，再送 $D$ 即得 (2) 首式。该稿的平移卷积可以只取纵时两维，理由同 (4)。次式按[半圈稿 (2)](tomita.md)移动反射侧即可，因为 $F_n(w)^\sharp$ 对紧支核最终在左楔代数内，对一般 Schwartz 核则先按一次范数作紧支近似。若 $C_n$ 有一致平移连续模，可以在 (2) 令固定宽度趋零，直接由算子范数比较撤卷积。

最后取任意 $M,N<\infty$，只考察 $P_M$ 输出和 $P_N$ 输入。对 $|u|\le S$，两能带在 $\alpha_u C_n$ 上读取的原算子转移落在半径 $C(M+N)e^S$ 的固定二维球内。取 $\widehat\varphi$ 在这个球恒一，光滑紧支，于是
$$
     P_M\alpha_u(C_n)P_N=P_M\alpha_u(C_n[\varphi])P_N .
$$
反射也成立。亦可使 $\|\varphi\|_1$ 不依赖 $M,N,S$，用同一核缩放即可。对 $|u|>S$ 用一次范数截尾，对 $1-P_N$ 作用在 $z_n$ 上用正图。固定 $M$，依次增大 $S,N$，对每组固定参数应用 (2)，得 (3) 的 $P_M$ 版。最后负图用 $M^{-\gamma}$ 支付高端。对平移差同样先插入上述 $\varphi$。在快度紧段将 $\Lambda_{-u}r$ 作有限近似，差代价由核平移的一次范数支付，余项是平移核减原核，故由 (1) 消去。

**尚缺一端**　(3) 在完全无涂抹时不含高能输出的范数控制。此时若 $H z_n,H^*z_n$ 的高能尾一致消失，按能带插入仍有 (2) 次式。任意 $H$ 未给这一条件时，不能径直把 (3) 用在两份不受控的高能输出之间。
