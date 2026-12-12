# 半次幂以上的热窗及截锥极限

继续采用[双迹调和矩 (1)](moment.md)、[两预解核 (3)–(4)](../far/pair.md)、[热窗乘子 (3)–(4)](../far/window.md)、[截锥平方差 (1)](../far/cone.md)及各自候选上游。这里把原来 $w(r)=O(r^a)$、$a>1$ 的要求放宽到 $a>1/2$，仍要归一短距尺度固定点 $Q$。可降低 $a$ 使之小于一。对快速反向支包含全部 $d<5/2$。

## 结论

记 $\delta=\Delta-1/2$，$\tau=7/2-\delta$，$c=\Delta\mathcal B_X/(8C_{T,Q})$，$B=\pi\mathcal B_X/6$，$C=4B h_Q(1)$。其中 $c=B H_Q(1)$ 按[两预解稿 (2)](../far/pair.md#对角导数的弱极限)校准。以[截断乘子稿](../far/window.md)的 $D_P^+$ 表乘 $P^{3-2\delta}/A^2$、热参数除以 $P^2$ 的真实热窗内积，含参考谱修正。则
$$
 \boxed{\begin{aligned}
   D_P^+(u,v)&\longrightarrow
       \frac{C}{\mathrm B(5/2,5/2)\Gamma(\tau)}
                       \frac{(uv)^{3/2}}{(u+v)^{3/2+\delta}},\\
     \frac{\mathcal P_\Delta(r,v)}{rK(r)}
                      &\longrightarrow c\,\beta_{5/2}(v),\\
       \sqrt S\, Z_X(S,T)
                      &\longrightarrow c_{\rm cone}(1+T^2)^{3/2}.
 \end{aligned}}                                                     \tag{1}
$$
第一式在 $P\to\infty$ 时于两份右半面局部全纯收敛。第二式在 $r\downarrow0$ 时于闭角段一致，在开段可逐次微分，也可对比值取任意固定次对数半径导数，正阶极限为零。$\mathcal P_\Delta=P_X+\mathcal E_\Delta$，一般不能只保留 $P_X$。第三式用 12 [有限复热窗 (1)](../../../20261212-ising-12-scale-flow/cone/shift.md#在任意实点取边导数)，$S\to\infty$，$T$ 在实紧段上，$c_{\rm cone}$ 为[截锥稿 (3)](../far/cone.md#截锥主项)。故
$$
      \sqrt S\,R_X(S)\longrightarrow c_{\rm cone},\qquad
             D_X(d)/d\longrightarrow 8c\,\beta_{5/2}(1/2)
                                                  \quad(d\downarrow0).
                                                                    \tag{2}
$$
$R_X$ 与 $D_X$ 是 12 [逐光动量压力 (1)](../../../20261212-ising-12-scale-flow/cone/fiber.md#结论)的两个量。

## 直接恢复修正后的预解核

用 $\lambda(v)=v(1-v)$，令
$$
      \mathcal M_n(r)=\int_0^1\lambda(v)^n\mathcal P_\Delta(r,v)dv,
      \qquad
      \beta_n=\int_0^1\lambda(v)^n\beta_{5/2}(v)dv .
$$
由[双迹调和矩](moment.md)知 $\mathcal M_n(r)/(A^2r^{-2\delta})\to c\beta_n$。在[两预解稿 (3)](../far/pair.md#对角导数的弱极限)的七维变换中，用[过去修正 (4)](../far/point.md#任意切线上的显式修正)代换热核。令
$$
       V_P(z)=\int_0^\infty e^{-zu} W_P(u,\cdot)\,du,\qquad z>0 .
$$
$W_P$ 是[乘子稿](../far/window.md)的换单位热窗。则
$$
     \|V_P^{(n)}(z)\|^2
         =\partial_z^{2n}\left[
            \frac{P^{2\tau}}{32\pi^4 A^2}
                         \mathcal F_7\mathcal M_n(P\sqrt z)\right]
          \longrightarrow C\beta_n(\tau)_{2n}z^{-\tau-2n}
                     \quad\text{于 }\mathcal D'(0,\infty).          \tag{3}
$$
换序及伸缩由[两槽参考项 (3)](../length/average.md#正型的平均)的热窗幂上盖支付，大半径的 $\mathcal M_n$ 由 $C r^{-1-2\delta_-}$ 控制。小半径直接用刚证的 $O_X(r^{-2\delta})$。此处从开始就变换**含修正**的核，因此没有使用旧稿中要求 $a>1$ 的参考谱误差。

按[两预解稿 (4) 后](../far/pair.md#正型控制全部导数)，(3) 的正型使 $V_P$ 在正内紧段的各阶导数一致有界，其 Gram 局部光滑收敛到
$$
            C\int_0^1(w z+(1-w)y)^{-\tau}\beta_{5/2}(w)\,dw .
$$
具体地，一维 Sobolev 估计只需各阶导数平方的局部积分上盖，极限的全部混合偏导由对角等阶导数及对称性决定，$\beta_n\le4^{-n}$ 保证极限核实解析。特别 $V_P(1)$ 有界，恰好是[乘子稿 (3)–(4)](../far/window.md#同一长度上的乘子)中的 $W_P^*$。该稿后两节逐步适用，即得 (1) 第一行及共同扇形上盖。由[逐点线段稿最后一节](../far/point.md#快速短距端的逐点极限)的同一径向积分得第二行，此处保留 $\mathcal E_\Delta$。对分母的对数导数用[二点速率 (3)](ward.md#双迹式)及单位环带插值。

## 用长度差控制真实磁热谱

要从幂参考转到外函数参考，需要
$$
       g(S)=A^2 S^\delta[g_Q(1)+o_X(S^{-1/4})]
                                                \qquad(S\to\infty)  \tag{4}
$$
及括号内各阶 Euler 导数同一小量。粗糙的实轴解析插值在 $a\le1$ 不足以给出 (4)。我们改用长度差反对称配对。

沿[交叉能量稿](../far/energy.md)记 $\rho_P,J_P,\kappa_P$，为避免与热尺度 $S$ 混淆，以 $\mathsf S=-\partial_m^2-(2\delta-1)m^{-1}\partial_m$ 表参考长度平方。对 $f_u=e^{-u m^2}$、$u>0$，有
$$
        Y_P(u)=\sqrt P\,(J_P\mathsf S f_u-\kappa_P J_P f_u)
                         =\int_0^\infty W_P(u,T)dT .
$$
同交叉能量稿 (5) 的最后一式，$\int G_{u,T}dT=\mathsf S f_u$ 可直接在热剖面中用 $\mathsf S f_u=4u(\delta+u\partial_u)f_u$ 计算。由[乘子稿 (3)](../far/window.md#同一长度上的乘子)，若 $h=\varphi_u/\varphi_*$，
$$
     \|Y_P(u)\|
       \le\big(\|h\|_{L^2(dT)}+\|T h'(T)\|_{L^2(dT)}\big)
                                                     \|V_P(1)\| .
$$
因大端指数小、零端 $|h'|\le C_u T^{-\delta}$，这给出局部一致上盖，任意固定阶 $u$ 导数也成立。

令 $H_P(t)=\int e^{-t m^2}d\rho_P(m)$，$H_Q$ 为相应参考量。对 $t=u+v$，
$$
   4(v-u)\sqrt P\,(\delta+t\partial_t)H_P(t)
        =\langle J_P f_u,Y_P(v)\rangle
                         -\langle Y_P(u),J_P f_v\rangle .           \tag{5}
$$
因为真实 $\kappa_P$ 的两项精确抵消。$J_P f_u$ 的局部范数及各阶导数由磁质量 Laplace 上盖和[二点速率 (3)](ward.md#双迹式)控制。取 $u=t/3,v=2t/3$，得到 $\sqrt P(\delta+t\partial_t)H_P$ 的各阶局部上盖。

由 $H_P(t)=A^{-2}P^{-2\delta}g(P^2/(2t))$，在 $t=1/2$ 上取 (5)，即有 $g(S)/S^\delta$ 的对数导数为 $O_X(S^{-1/4})$。因此该比值有极限，且与极限的差为 $O_X(S^{-1/4})$。极限为 $A^2 g_Q(1)$，可用 $\rho_P$ 的质量 Laplace 变换在各正参数收敛到 $\rho_Q$，再去掉热测试的高端截断。这一步只需 $K_X(r)\sim A^2 r^{-2\Delta}$。

置 $h_P(t)=\sqrt P(H_P(t)-H_Q(t))$。刚证的上盖配合 $g(S)=O_X(1)$ 在 $S\le1$ 给
$$
               |h_P(t)|\le C_X t^{1/4-\delta}
                               \qquad(P\ge1,\ t>0).
$$
在 $P^2/(2t)\le1$ 时这里用 $1/4-\delta>0$。再由 (5) 得局部光滑紧性。每个极限 $h(t)$ 都满足
$$
      \int_0^\infty t^{-3/2}e^{-x^2/(4t)} h(t)\,dt=0
                              \qquad(x>0) .
$$
确实对 $h_P$ 的积分乘 $x/(2\sqrt\pi)$，等于 $\sqrt P\int e^{-xm}d(\rho_P-\rho_Q)(m)$，由[二点速率 (3)](ward.md#双迹式)为 $O_x(P^{1/2-a})$。上盖可积，故能经过极限。再换成 $1/t$ 上的 Laplace 变换即得 $h=0$，证明 (4) 及其导数版。

## 两份压力

用 (4) 代替[截锥稿 (2)](../far/cone.md#实热谱的余量)，该稿 (1) 的非负积分项在 $T$ 紧段为 $o_X(S^{-1/2})$。实际使用的是
$$
       |G_s(t)/G_s(T)-1|
                      \le o_X(S^{-1/4})\min(1,|t-T|).
$$
故由 (1) 第一行立刻得到第三行，特别得到 (2) 首式。

最后在 $v=1/2$，[中点上盖 (1)](../length/upper.md#标量结论)的修正与 $\mathcal E_\Delta$ 相同，因为都是同一热窗变换扣去 $P_X$。令 $x=\log(2d)$，$f(x)=\log F(x)$，$k$ 如[全角修正](../far/point.md#任意切线上的显式修正)。用 12 [压力定义](../../../20261212-ising-12-scale-flow/pressure.md#结论)换元，
$$
 \begin{aligned}
      I(d)-2L(d)&=f'(x)-\frac1\pi\int_0^\infty k(l) f'(x-l)dl,\\
    \frac{4\mathcal E_\Delta(2d,1/2)}{K(2d)}
         &=f'(x)-\frac1\pi\int_0^\infty k(l)
                                  \frac{F(x-l)}{F(x)} f'(x-l)dl .
 \end{aligned}
$$
两式之差为 $O_X(d^{2a})=o(d)$，由[二点速率 (3)](ward.md#双迹式)。因此 $D_X(d)=4\mathcal P_\Delta(2d,1/2)/K(2d)+o(d)$，给 (2) 末式。压力系数和 $B$ 同号，非固定支仍未由此排除。
