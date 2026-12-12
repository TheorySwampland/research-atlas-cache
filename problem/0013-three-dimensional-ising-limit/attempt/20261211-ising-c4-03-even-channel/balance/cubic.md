# 盘内外奇差与真实模生成元的三阶等式

本端 ising-03，Lacia。2026-12-12 UTC。沿用[向量 Laurent (1)–(4)](strip.md)、02 [对数时间窗 (1)](../../20261211-ising-c4-02-entropy/isolate/limit.md)、[两侧差 (1)–(5)](../../20261211-ising-c4-02-entropy/isolate/cubic.md)及全部候选输入。固定三维题定模型的一枚实际磁切线，增广网。本页不预设两侧荷的混合乘积域。$c$ 为相切圆盘直径的倒数。

## 结论

用右楔 $W$ 与相切菱形 $D_c=W_c^+\cap W_c^-$，底圆心 $(1/(2c),0)$。取 $a$ 在某个 $D_{c_0}$ 的标准实空间，或按前稿取任意有限个固定楔内磁点的实组合。记
$$
 \begin{gathered}
  \eta=\Delta_W^{1/4}a,\quad x_c=\Delta_{D_c}^{1/4}a,\quad
  z_c=\Delta_{D_c}^{-1/4}J_Wa,\quad
  F_+=\|x_c\|^2,\quad F_-=\|z_c\|^2,\\
  A=Q_+,\quad B=Q_-,\quad S\eta=A\eta+B\eta,\quad
  D(c)\eta=K_W\eta-K_{D_c}\eta,\qquad q_1=\langle\eta,S\eta\rangle,\\
  C_{AB}=\langle A^2\eta,B\eta\rangle+\langle A\eta,B^2\eta\rangle,
  \qquad C_3=\langle\eta,(A^3+B^3)\eta\rangle .
 \end{gathered}
$$
两个 $Q$ 与 $J_W$ 对易，所写常数为实。$C_{AB}$ 只用两份单独的图。内积第二槽线性。则在 $c\downarrow0$ 时
$$
 \boxed{\begin{aligned}
   D(c)\eta/c&\longrightarrow S\eta\qquad\text{强},\\
   x_c-z_c&=2D(c)\eta+O_\eta(c^2),\\
   F_++F_-&=2\|\eta\|^2+4c^2\|S\eta\|^2+o(c^2),\\
   \frac{F_+-F_-}4
      &=\langle\eta,D(c)\eta\rangle
                 +c^3\left(\frac23 C_3+2 C_{AB}\right)+o(c^3).
 \end{aligned}}                                                      \tag{1}
$$
最后一行保留真实生成元，未把它替换成一阶近似。写 $r^\epsilon(\eta)$ 为 02 两侧差稿 (4) 的剩余向量，范数取 $L^2(ds/(\pi\cosh s))$。则
$$
 \boxed{\begin{aligned}
 \tfrac14\sum_{\epsilon=\pm1}\|r^\epsilon(\eta)\|^2
    &=\langle\eta,D(c)\eta\rangle-cq_1+c^3 C_{AB}+o(c^3),\\
 \liminf_{c\downarrow0}
    \frac{\langle\eta,D(c)\eta\rangle-cq_1}{c^3}
    &\ge\|\sqrt A B\eta\|^2+\|\sqrt B A\eta\|^2-C_{AB}.
 \end{aligned}}                                                      \tag{2}
$$
右端允许正无穷。**一列** $c\downarrow0$ 上左端商有共同上盖就足以取得两个混合半阶图。例如对定虚时间磁点，此时可调用 02 [磁自旋图 (1)](../../20261211-ising-c4-02-entropy/isolate/spinmoment.md)。该上盖尚未证。

## 两侧系数

取 $V(s)=U_{D_c}(-s)U_W(s)\eta$。因楔推进把两侧曲率乘 $e^{\pm s}$，可取 $T=\log(c_0/c)$。用前稿 (1)，
$$
   V(s)=\sum_j v_j e^{js},\qquad
      \|v_j\|\le C(Cc)^{|j|},\qquad J_{D_c}v_j=(-1)^jv_j .
$$
常数可依赖输入及 $c_0$。固定点输入把 $c_0$ 预先减小以容纳小邻域。对每个整数 $j\ge1$，
$$
 \boxed{\quad
    c^{-j}v_j\longrightarrow (iB)^j\eta/j!,\qquad
    c^{-j}v_{-j}\longrightarrow(-iA)^j\eta/j! .
       \quad}                                                        \tag{3}
$$
确实令 $e^s=p/c$ 并在小正 $p$ 处用 02 对数时间窗 (1) 的伴随，$V(s)$ 强趋 $e^{ipB}\eta$。负次项固定 $p$ 时趋零，正次与常数项在固定小复圆盘内一致有界。由实段强收敛及有界全纯族的唯一性，Taylor 系数逐个强收敛，可用前稿去窗段末尾的变动单位向量论证。单侧指数图由 02 [偏心点 (1)、(3)](../../20261211-ising-c4-02-entropy/isolate/cap.md)及实空间包含给出。取 $e^s=c/p$ 同理。该步骤与 02 [推进 Gaussian 的强导数](../../20261211-ising-c4-02-entropy/front/laurent.md)相容。

有 $\eta=V(0)$，且 $V'(0)=iD(c)\eta$，因为前稿 (1) 保证 $\eta$ 的盘模指数图，楔端也有指数图。因而
$$
     D(c)\eta=-i\sum_j j v_j,\qquad
       (x_c-z_c)/2=-i\sum_j\sin(\pi j/2)v_j .
$$
结合前稿 (2) 及 (3) 得 (1) 前三行。

## 只留下相距至少三的奇对

由 $J_{D_c}$ 奇偶性，$\langle v_j,v_k\rangle$ 在 $k-j$ 偶时为实，奇时纯虚。取 $V(\mp i\pi/2)$ 的范数差，在生成元一项将 $\eta$ 也展开，得到绝对收敛的精确式
$$
   \frac{F_+-F_-}4-\langle\eta,D(c)\eta\rangle
    =\sum_{j<k}\Big(\sin\frac{\pi(k-j)}2-(k-j)\Big)
                             \Im\langle v_j,v_k\rangle .            \tag{4}
$$
相距一的系数为零。相距三时系数为 $-4$，只需四对 $j=-3,-2,-1,0$ 与 $k=j+3$。四个虚部之和除以 $c^3$ 趋于 $-C_3/6-C_{AB}/2$。其他项的总和为 $O(c^5)$，由几何级数即得。这就证明 (1) 末式。

按 02 两侧差稿 (3) 及 (5) 后的等式，令 $d_\pm^\epsilon$ 表两份单侧轨道差，有
$$
 \begin{aligned}
   \|r^\epsilon(\eta)\|^2
      &=\epsilon\left(F_\epsilon-
        \langle\eta,(e^{2\epsilon cA}+e^{2\epsilon cB}-1)\eta\rangle\right)
                        +2(d_+^\epsilon,d_-^\epsilon),\\
   (d_+^\epsilon,d_-^\epsilon)&=-2\epsilon c^2\langle A\eta,B\eta\rangle
                                      -c^3 C_{AB}+O(c^4).
 \end{aligned}
$$
内积取实部。对两号求和后用 (1)，即得 (2) 首式。次式用该稿 (5) 分别取下极限。

## 逐尺度测两枚一阶系数的范数误差

本节再要求 $a$ 为固定楔内光滑紧支实磁窗，或 $a\in G(D_{c_0})\cap\operatorname{Dom}K_W$，$G$ 表标准实空间。令 $\eta_t=U_W(-t)\eta$，$|t|\le1$，记
$$
  E_A(c)=i v_{-1}/c-A\eta,\qquad E_B(c)=-i v_1/c-B\eta .
$$
有
$$
 \boxed{\quad
  \|E_A(c)\|^2+\|E_B(c)\|^2\le C_\eta c^2+
       \frac C{c^2}\int_{-1}^1\sum_{\epsilon=\pm1,\ j=0,1}
                     \|r^\epsilon(\partial_t^j\eta_t)\|^2\,dt .
       \quad}                                                       \tag{5}
$$
$\partial_t\eta_t$ 仍来自普通实输入，因为 $U_W(-t)a$ 的实导数在一枚共同稍大盘内。楔实输入的图范数由普通范数控制，故也可在四分之一次幂后微分。各式只要求充分小 $c$。

为核对 (5)，令
$$
  R_t(s)=\frac1{2c}U_W(s)
           \big(r^+(\eta_t)(s)-r^-(\eta_t)(s)\big).
$$
按两侧差稿 (2)，在 $|s|\le1$，单侧量贡献为两份
$$
         U_W(s)e^{ic e^{-s}A}\sinh(cA)\eta_t/c,\qquad
         U_W(s)e^{-ic e^s B}\sinh(cB)\eta_t/c .
$$
其和为 $U_W(s)S\eta_t+O_\eta(c)$，用两份单侧一致指数图。盘量按 (1) 第二行是 $U_{D_c}(s)D(c)\eta_t/c+O_\eta(c)$，常数对 $t$ 一致，因该行只用 (1) 的向量 Laurent 界。故在对角 $t=s$，
$$
 \begin{aligned}
  R_s(s)&=-i V'(-s)/c-U_W(s)S U_W(-s)\eta+O_\eta(c)\\
        &= e^s E_A(c)+e^{-s}E_B(c)+O_\eta(c).
 \end{aligned}
$$
两枚实指数在固定区间上的 Gram 矩阵严格正。对每个 $s$ 用 $H^1([-1,1])$ 控制 $t\mapsto R_t(s)$ 的点值，再对 $s$ 积分得 (5)。因此不必直接在模时间零点采样 $L^2$ 余项。此界尚不含 02 [两横移 (1)–(2)](../../20261211-ising-c4-02-entropy/isolate/localangle.md)所需的端点可和性。
