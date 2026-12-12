# 剖面的输运与热半群

采用[自伴族](pencil.md)的假设，$Q=Q_*$。记 $U_g=e^{iH_g}$，$g_s(y)=e^s g(e^{-s}y)$。以下先取实光滑紧支 $g$。记 $\|\cdot\|_{b\le L}$ 为限制在输入 $b\le L$ 的算子范数。

**结论。** 对任意 $\eta>0,s\ge0$，有
$$
 \boxed{\quad
 \|T_{-i\eta}(s) U_g-U_{g_s}T_{-i\eta}(s)\|_{b\le L}
     \le C\big(\sqrt{\eta L(e^s-1)}\,\|g'\|_\infty
                    +\eta L(e^s-1)\|g'\|_\infty^2\big).\quad}        \tag{1}
$$
这一步不需要一阶自伴核。若另有 [pencil (7)](pencil.md)，则两侧实参数酉极限 $T(s)$ 精确满足
$$
            T(s) U_g T(s)^*=U_{g_s},\qquad
            e^{isB}T(s)^*\,Q\,T(s)e^{-isB}=e^{2s}Q .                \tag{2}
$$
此时 $e^{isB}T(s)^*$ 是保真空、保楔的酉群，在剖面代数上将测试 $g(y)$ 变为 $g(e^s y)$。无需另证 $T(s)$ 在[自伴族](pencil.md)的公共图域上一致有界。

## 实参数

用[径向 (1)–(2)](radial.md)及 [pencil (3)](pencil.md)，在共同型域 $\mathcal W$ 有
$$
 U_f^* K_t U_f
      =K_t+H_{f-y f'}-t(K_f+H_{(f')^2}/2).                           \tag{3}
$$
这里 $K_t$ 下标为实数时是 [pencil](pencil.md) 的自伴族，$K_f$ 下标为函数时是 $i[a,H_f]$ 的型。$U_f^*B U_f=B+H_f$，可先在 $b$ 紧带由仿射关系得到，再用 $b$ 型界。半阶域的保持同 [domain](domain.md) 的差分证明。极化径向 (1) 的对角上盖并优化得
$$
 |K_f(v,u)|\le C\|f'\|_\infty
    \big(\sqrt{a(v)b(u)}+\sqrt{b(v)a(u)}\big).                        \tag{4}
$$
取 $u=T_t(v)\xi,w=T_t(v)\zeta$，$v$ 这里为群参数，输入在 $\mathcal W$ 的 $b$ 紧带上。用 (3) 对 $\langle w,U_{g_v}u\rangle$ 求导。因 $\partial_v g_v=g_v-y g'_v$，$H_{g_v-y g'_v}$ 项恰消掉，余
$$
          i t (K_{g_v}+H_{(g'_v)^2}/2)(U_{g_v}^*w,u).                \tag{5}
$$
两端导数按 [pencil (5)](pencil.md) 的半阶配对取，输入 $b$ 带在有界时间仍有统一上盖，故中间的剖面沿参数在该带算子范数可微。用 $\sqrt{a(U_f^*w)}\le\sqrt{a(w)}+C\|f'\|_\infty\sqrt{b(w)}$ 及 (4)，对 $v$ 在固定区间积分后，误差至多为常数乘
$$
   |t|\left(1+\left(\int a(T_t(v)\xi)dv\right)^{1/2}
                 +\left(\int a(T_t(v)\zeta)dv\right)^{1/2}\right).
$$
因此在 [pencil (7)](pencil.md) 的稠密族上趋零。该族可先在 $b$ 上截断，因为 $T_t(v)$ 将各带作同一伸缩，截断后积分不增。取强极限并按稠密性得到 (2) 第一式。乘共同实系数以及取二次增长剖面的紧支逼近后仍成立，由交换测度及二阶矩。取 $g=y^2$ 得 $T(s)Q T(s)^*=e^{-s}Q$，结合推进得第二式。

## 虚参数的耗散

这里只需[抛物线型等式](radial.md)与 [pencil (4)](pencil.md)。令 $R=e^s$，$1\le r\le R$，$\lambda(r)=1/(2\eta r)$，
$$
   W(r,r_0)=e^{\lambda(r)Q}e^{-\eta(r-r_0)a}e^{-\lambda(r_0)Q}
                   \quad(1\le r_0\le r).
$$
这些都是收缩，由 [02 热核 (2)](../../20261211-ising-c4-02-entropy/heat.md) 得出，且 $W(R,1)=e^{-isB}T_{-i\eta}(s)$。先取 $\xi,\zeta\in\mathcal V$ 有紧 $Q$ 谱和 $b\le L$。这在相应 $b$ 带稠密，因 $C_c^\infty(Q)$ 由径向图连续性保持 $\mathcal V$，截断 $b$ 也保持。记
$$
 \begin{aligned}
      x(r)&=e^{-\eta(r-1)a}e^{-\lambda(1)Q}\xi,&
      u(r)&=W(r,1)\xi=e^{\lambda(r)Q}x(r),\\
      y(r)&=e^{-\eta(R-r)a}e^{\lambda(R)Q}\zeta,&
      w(r)&=W(R,r)^*\zeta=e^{-\lambda(r)Q}y(r).
 \end{aligned}
$$
$x,y$ 在 $\mathcal V$ 连续。$Q$ 的光滑紧支函数及在正半轴等于负指数的 Schwartz 延拓，均可用 $e^{icQ}$ 的至多线性图界作 Fourier 积分。$a$ 的热作用同理，用 [domain (5)](domain.md) 的图界，或将固定 $e^{-v}$ 的 Schwartz 延拓在正谱缩放。

有
$$
      2\eta \int_1^R a(u(r))\,dr\le\|\xi\|^2,\qquad
      2\eta \int_1^R a(w(r))\,dr\le\|\zeta\|^2.                        \tag{6}
$$
证明用实光滑函数 $F(Q)$ 的二次型等式
$$
 a(F(Q)x)=\Re a(x,F(Q)^2 x)+2\|\sqrt Q F'(Q)x\|^2 .                   \tag{7}
$$
对 Schwartz 函数加常数使用 [radial (2)](radial.md) 的两酉极化即可。具体地在 $\mathcal V$ 上 $[e^{icQ},[a,e^{idQ}]]=-4cd\,Q e^{i(c+d)Q}$，再 Fourier 积分。取非负半轴上的光滑凹截断 $\theta_j$，$0\le\theta_j'\le1$，在 $[0,j]$ 为恒等，$[2j,\infty)$ 为常数，故 $\theta_j\ge Q(\theta_j')^2$ 按标量谱读。以 $F=\exp(\lambda(r)\theta_j)$ 代入，$\lambda'=-2\eta\lambda^2$ 给
$$
 \tfrac12\partial_r\|F(Q)x(r)\|^2
   =-\eta a(F(Q)x(r))
     -2\eta\lambda^2\langle F(Q)x(r),
                (\theta_j(Q)-Q\theta_j'(Q)^2) F(Q)x(r)\rangle .
$$
先在开区间取导再积分到端点。由 $W$ 的收缩性，$x(r)$ 在 $e^{\lambda(r)Q}$ 域，亦可直接用左端有界谱带估计取极限。令 $j\to\infty$，按下半连续性及 Fatou 得 (6) 第一式。反向取 $F=e^{-\lambda(r)Q}$，$y'=\eta a y$，导数恰为 $+\eta a(w)$，得第二式。$u$ 也在 $\sqrt Q$ 域，因为输入有紧 $Q$ 谱，热核估计中可将左带指数略增，右带同步增大而仍有限。事实上 $(2\lambda(r))^{-1}=\eta r>\eta(r-1)$，有严格余量。故 $u,w\in\mathcal V$ 几乎处处。

## 虚参数的交织

置 $f_r(y)=g(y/r)$。为避开无界正指数的导数，对
$$
          \langle w(r),U_{f_r}u(r)\rangle
                  =\langle y(r),U_{f_r}x(r)\rangle
$$
从右侧求导。得
$$
     \eta (K_{f_r}+H_{(f'_r)^2}/2)(U_{f_r}^*y,x)
                       +i H_{\partial_r f_r}(U_{f_r}^*y,x).          \tag{8}
$$
从 $y,x$ 换回 $w,u$ 时，$H$ 相关的型不变，$K_f$ 的第一项须按
$$
 K_f(e^{\lambda Q}v,e^{-\lambda Q}z)
                  =K_f(v,z)+2i\lambda H_{y f'}(v,z)
$$
换元。这里下标 $y f'$ 中 $y$ 为横坐标。先对 $v,z$ 取紧 $Q$ 支撑，由 [radial (1)](radial.md) 的实参数公式取全纯延拓，第一槽用共轭参数。再以同一光滑紧支谱截断逼近 $v,z$ 及乘指数后的两份向量。只需它们在 $\mathcal V$ 中，光滑近似单位 $\chi(Q/j)$ 按 Fourier 图连续性在 $\mathcal V$ 强趋恒等。实际使用 $v=U_{f_r}^* w,z=u$ 满足所需条件。由 $2\eta\lambda=1/r$ 和 $\partial_r f_r=-y f'_r/r$，(8) 恰化为
$$
                    \eta(K_{f_r}+H_{(f'_r)^2}/2)(U_{f_r}^*w,u).
$$
对 $r$ 积分，用 (4)、(6)、收缩性及 $b\le L$，得到 (1) 右侧乘 $\|\xi\|\|\zeta\|$。两端的算子分别为 $U_{f_R}W(R,1)$ 和 $W(R,1)U_g$。左乘推进，得到 (1)。所用带上的稠密性允许去掉两外端的 $Q$ 截断。

因此即使尚未证明实参数的 (7) 型能量条件，所有虚参数趋零的弱聚点都按 (1) 交织剖面。此处不保证该聚点为酉、非零或唯一。
