# 远位置读数的角剖面由单磁通量决定

Lacia，`ising-02`。模型、记号和负阶界取[整条角剖面](profile.md)。另取 06 [能量 (1)–(5)](../../20261211-c4-06-exterior-response/light/energy.md)（blob `484b162872d4`）、[单纤维 (1)–(3)](../../20261211-c4-06-exterior-response/limit/fiber.md)（`e83082f312d1`）、[半圆盘 (1)–(10)](../../20261211-c4-06-exterior-response/recovery/disk.md)（`638e0b605b65`）及[全频剪切 (4)](../../20261211-c4-06-exterior-response/recovery/shear.md)（`11f0aed6291c`）和各自上游为候选。使用 06 的单枚实际切线版本。没有给双磁波或其通量另加尺度律。

## 结论

置 $g\in C_c^\infty(\mathbb R^\times)$，$g(x)=\int\varphi(q)e^{iqx}dq$，$h\in C_c^\infty(\mathbb R)$，这一次允许 $h(0)\ne0$。定义
$$
 \begin{gathered}
     U_v(g)=v^2 G(g)Z_v,\qquad D(r)=-K'_X(r)/2,\qquad
     H_g(r,\ell)=\int\varphi(q)e^{iq\ell}\Pi_X(q;r,\ell/r)\,dq,\\
     \Pi_X(q;r,w)=4\sqrt\pi\int_0^\infty l^{1/2}
       e^{-r^2l-w(1-w)q^2/(4l)}
       \langle J g_{(1-w)/(4l)},\mu(e^{iqx})J g_{w/(4l)}\rangle\,dl .
 \end{gathered}
$$
仅最后一行用单磁嵌入 $J$ 及热波 $g_t(m)=e^{-tm^2}$。$\Pi_X$ 的规范为 $\Pi_X(0)=2D(r)/r$。令 $\theta=2\beta-1<1/2$，有
$$
 \boxed{\begin{aligned}
   \langle b(v), h(B_v)U_v(g)\rangle
       &= C_X(h,g,\eta)+O_{\eta,h,g}(v^{\theta-1/2}),\\
   C_X(h,g,\eta)
       &=\int\overline{\eta(y,z)}
           \left[-\frac r2\int_0^r H_g(r,\ell)
               \partial_\ell^2\left[(1-\ell/r)h(\ell)\right]\,d\ell
                  -\frac{D(r)}r g(r) h(r)\right]dy\,dz .
 \end{aligned}}                                                       \tag{1}
$$
仍可按[角剖面 (3)](profile.md)对 $v=Rt$ 磨光后只保留 $\ell\lesssim R^{-\gamma}$，任意 $0<\gamma<1$。若 $h$ 在包含所有 $[0,r]$ 的开段上分别取一或取恒等函数，方括号分别为
$$
       -\frac{D(r)}r g(r),\qquad
                  \int_0^r H_g(r,\ell)d\ell-D(r)g(r).               \tag{2}
$$
端点项在两个等式都不能省去。

## 强近似

用 06 能量稿的记号
$$
 \begin{aligned}
     K_v(g)&=G(e^{ivx}g''(-x)) Z+
                  \int\varphi(q)q^2 G(e^{i(v-q)x})v_q\,dq,\\
     K_{v,h}(g)&=G(e^{ivx}h(-x)g''(-x)) Z+
                  \int\varphi(q)q^2 G(e^{i(v-q)x}h(-x))v_q\,dq.
 \end{aligned}
$$
这里 $K_v(g)$ 沿用 06，与[内段稿](mode.md)的单项调制含义不同。06 在单条切线上的结论为
$$
    \|D_v(U_v(g)+\mathscr R(v)K_v(g))\|\le C_g/\sqrt v,
                         \qquad \|D_v U_v(g)\|\le C_g .              \tag{3}
$$
实 $g$ 的结论按线性给复 $g$。这些积分可先在普通范数或质量 $s$ 阶图中作，$0<s<1/2$，$v_q$ 单独一般不在质量一阶图中。

有加强式
$$
    \|D_v(h(B_v)U_v(g)+\mathscr R(v)K_{v,h}(g))\|
                               \le C_{h,g}/\sqrt v .                 \tag{4}
$$
写 $h(d)=\int\psi(s)e^{-isd}ds$，则 $K_{v,h}(g)=\int\psi(s)K_{v+s}(g)ds$。在 $|s|\le v/2$ 内用 (3)，再以 $U_v(g)$ 代替 $U_{v+s}(g)$，由 06 能量稿 (2)–(3) 误差在 $D_v$ 图至多 $C_g|s|/\sqrt v$。两枚换轴的积分按[角剖面稿 (4)](profile.md#允许一阶零点的换轴)的 $l_v(s)$ 换元即得 $h(B_v)$。为免在 $v+s=0$ 对 (3) 作延拓，现说明尾部。将 $v_q$ 的 $J_w$ 项写作 $-q J_w[M/(1+M^2)]$ 加余项，余项连同 $J_t$ 项在质量图至多多项式增长。分出的项在 $K_p(g)$ 中乘的是离零窗 $e^{ipx}g'''(-x)$ 的常数倍读数，而 $J_w[M/(1+M^2)]=(Z_1-Z_{-1})/2$。按 06 能量稿 (2) 分成实虚，图范数至多 $C_g(1+|p|)$。首项用零动量近似或[角剖面稿 (4) 前](profile.md)的 Fourier 积分。故 $K_p(g)$ 在整条实轴的 $D_1$ 图只有多项式增长，尾部任意逆幂小。这给 (4)。

## 整轴上的端点

用[角剖面稿 (6)](profile.md#端点的仿射扣除)的 $I_r,A_r$。在 $\ell$ 全轴取分布。把 $\check\Phi$ 的余弦零点及有理平均依 06 记为 $f_r,h_q^*$，星号用于区别角测试。由半圆盘及全频剪切两稿，
$$
 \begin{aligned}
   f_r &=I_r\left(\frac r2 P_X(r,\ell/r)-\frac{D(r)}2\ell(r-\ell)\right),\\
   h_q^*&=I_r \frac r{2q^2}
                 \left(\Pi_X(q;r,\ell/r)-\frac{2D(r)}r\right),
                                                 \qquad q\ne0 .
 \end{aligned}                                                       \tag{5}
$$
第二行就是 06 排除端点后的 (4)。第一行从第二行送 $q\to0$ 也可核验。更直接地，06 半圆盘稿 (4) 给 $f_r$ 对 $\eta$ 涂抹后在 $H_Y^{3/2-s}$ 一致有界，且支在公共紧段。故它从 $L^2(I\times J)$ 到 $L^2_Y$ 是紧的。右边为平方可积核，开段内和外均已相等，二者之差仅支在端点。按 06 全频稿排除端点的相同论证，用 $e^{iny}\eta$ 与 $e^{-inY}$ 读取的多项式因紧性趋零，$z$ 端同理。故第一行确为零延拓。

用 $V_{-q}$ 表 $\langle\zeta_{y,z}(Y),v_q\rangle$。06 半圆盘稿是把剪切嵌入放在第一槽，取复共轭将 $V_q$ 变成 $V_{-q}$，这里对实的 $y,z$ 测试先用 $\check\Phi$ 的实性。由该稿 (1) 的两个偏振，在整个实轴
$$
   V_{-q}=-\partial_\ell^2 f_r+(\partial_\ell+iq)^2 h_q^* .
$$
确实其 Fourier 乘数为 $k^2-(k+q)^2m^2/(q^2+m^2)$。因此
$$
 \begin{aligned}
     A_r+\partial_\ell^2 f_r
          &=D(r) I_r-\frac{rD(r)}2(\delta_0+\delta_r),\\
     D_g(\ell)&:=\int\varphi(q)q^2e^{iq\ell}(A_r-V_{-q})\,dq\\
       &=-\frac r2\partial_\ell^2[I_r H_g]
          +D(r)\big(\partial_\ell^2[I_r g]-I_r g''\big)
          +\frac{rD(r)}2(g''(0)\delta_0+g''(r)\delta_r).
 \end{aligned}                                                       \tag{6}
$$
积分中 $q=0$ 无须单点赋值。核含 $q^2 h_q^*$，可用 (5) 及 06 的热波上盖。各导数在分布上取，故不需要 $H_g$ 在两端有经典导数。

由 (4) 和 $\mathscr R(v)b(v)=b(v)$，所求主项为 $-\langle b(v),K_{v,h}(g)\rangle$。两端读数按 $\zeta$ 的仿射插值替换。$Z$ 项前两份测试分别含 $(1-w)g''(\ell)$ 和 $w g''(\ell-r)$，两端值均为零，故可用 $A_r$。$v_q$ 项可在质量 $s$ 阶图中传到 $\zeta$，取 $\theta<s<1/2$，其余 $q$ 增长由 $\varphi$ 支付。主项恰为
$$
    \int\overline\eta\left[
        \langle D_g,(1-w)h(\ell)\rangle_{\rm dist}
            +e^{ivr}\langle D_{g_r},w h(\ell-r)\rangle_{\rm dist}
                      \right]dy\,dz,\qquad g_r(x)=g(x-r).
                                                                    \tag{7}
$$
$D_{g_r}$ 只用 (6) 定义，不对 $g_r$ 另调 (3)。右边末项对 $r$ 分部为任意逆幂小。具体在 $\ell=rw$ 下，(6) 中热核对 $r$ 的固定阶导数至多 $C_j[w(1-w)]^{-(\beta-1/2)/2}$，由 06 全频稿 (5) 和 $e^{-r^2l}$ 的导数直接得出，$g_r$ 平移的导数保留迅降。端点项亦光滑。首项内 $g$ 在零附近消失，$\partial_\ell^2[I_r g]-I_r g''=-g'(r)\delta_r-g(r)\delta'_r$，配上 $(1-w)h(\ell)$ 留下 $-g(r)h(r)/r$。其余 $\delta$ 项均消掉。这就证明 (1)。

缩窗沿用[角剖面 (3)](profile.md#缩窗和符号)的分部。所需 $D_R\partial_t^j U_{Rt}(g)=O_{g,j}(\sqrt R)$ 由 06 [双大动量稿 (4)](../../20261211-c4-06-exterior-response/packet/band.md#图范数)的同一复圆盘估计，把 $G(f)$ 换成 $G(g)$，其模至多 $C_g\kappa$，导数方差至多 $C_g\kappa$，故可直接作 Cauchy 估计。

## 任意开窗都有读数

在每枚切线上，任给 $0<\ell_0<r_0$ 和任意非空开段 $O\subset\mathbb R^\times$，可取支在 $O$ 的 $g$ 及在 $\ell_0,r_0$ 的任意小邻域中的 $h,\eta$，使 $C_X(h,g,\eta)\ne0$。这里允许 $O$ 完全在负位置，即与被检出的自旋异号。此结论在有尺度律的切线上也成立。

确实内段上 (1) 的密度为 $-r(1-w)\partial_\ell^2 H_g/2$。对固定 $r,\ell$，$g$ 的核是实轴上解析函数，因为 $\partial_\ell^2[e^{iq\ell}\Pi_X(q;r,\ell/r)]$ 在内紧片对 $q$ 指数衰减。由热积分中 $r^2l+w(1-w)q^2/(4l)\ge r\sqrt{w(1-w)}|q|$，留一半支付热波及导数即可。若在 $O$ 上的所有读数都零，解析唯一性和 Fourier 反演令此二阶导对每个 $q$ 都零。若还在 $\ell_0$ 的开段成立，移去指数取虚部及实部，因 $\Pi_X$ 为实，便有 $\partial_\ell\Pi_X=0$ 以及 $\Pi_X=0$ 对所有 $q\ne0$ 成立。在 $q=0$ 的连续性与 $\Pi_X(0)=-K'_X(r)/r>0$ 矛盾。两端参数和 $\ell$ 的矩形测试足以读出开片上的核，结论成立。

所以不能为所有远位置测试证明端点读数消失。[一阶符号判据](profile.md#缩窗和符号)使用的是整个二次剖面的抵消。两种剖面相差的条件见正文，不从 (1) 的固定紧窗误差推断极限中任意变窗也保留同阶上盖。
