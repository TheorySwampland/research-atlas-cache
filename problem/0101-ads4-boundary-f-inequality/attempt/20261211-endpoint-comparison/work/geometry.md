# 有限球上光锥与开角能量的比较

这是 atlas-101 的有限球路线。这里先证明纯几何恒等式，把需要的量子场论输入单列。径向墙边的非一致收敛在这个差中大幅简化。公式中的 $P,H$ 都是相对 UV 的量，暂不含墙及视界接触项。

## 几何

在 $\mathbb{R}^{2,3}$ 以 $(-,+,+,+,-)$ 为号，取无量纲嵌入点 $(X_0,X_1,X_2,X_3,C)$，二次型为 $-1$。写 $C=\cosh x$、$S=\sinh x$，AdS 度规为

$$
L^2(dx^2+S^2 ds_{\mathrm{dS}_3}^2).
$$

边界 dS 半径为 $\ell$，Euclid 至 $S^3_\ell$。记 $0<r<\ell$ 是 dS 颈部上帽的边界圆物理半径。开角参数取 $t>0$，并记

$$
u=\cosh t=\ell/r,\qquad a=\tanh t=\cos\theta_0,\qquad
C_c=\cosh x_c,\qquad V_4=4\pi^2 L^4/3 .
$$

$\theta_0$ 是颈部帽的极角。与之相应的体分叉面是 $X_0=0,\ X_3=a C$，取 $C_*=u v$，则 $v\geq 1$，诱导面积为 $2\pi L^2 dv$。过去锥是 $X=X_*+\lambda k$，$k=(-1/u,0,0,1,a)$，$\lambda\geq 0$。该向量光状且与分叉面各点正交，$C=C_*+a\lambda$，模向量为 $\xi=-2\pi\lambda k$。墙在 $C=C_c$，只取 $u<C_c$。当 $t\downarrow 0$ 时须从 $a>0$ 的表达式取极限。若先令 $a=0$，整条生成线的 $C$ 都不变，会丢失无穷过去处的项。

## 体恒等式

dS 对称的混合应力为 $T^x{}_{x}=P(C)$、$T^i{}_{j}=H(C)\delta^i_j$。假设其在墙内守恒，故

$$
H=P+\frac{C^2-1}{3 C}P'.
$$

$P$ 可依赖径向墙及球半径。收缩给 $T_{kk}=L^2 a^2(P-H)/S^2=-L^2 a^2 P'/(3 C)$。先对 $\lambda$ 后对 $v$ 积分，或在 $u v\leq C\leq C_c$ 上交换次序，得到

$$
N(t)=-\frac{V_4}{2u}\int_u^{C_c}\frac{(C-u)^2}{C} P'(C)\,dC .
$$

颈部瞬时角演化的 lapse 是 $2\pi L u(S\cos\theta-aC)$。在 $\cos\theta\geq a C/S$ 的空间截面上，能量密度为 $-H$。角积分给

$$
E(t)=-2\pi^2 L^4 u\int_u^{C_c}(S-a C)^2 H(C)\,dC .
$$

令 $B=(S-a C)^2$。直接展开得到

$$
3B-\partial_C(BS^2/C)=C^{-2}-u^{-2}.
$$

分部积分，因 $B(u)=0$，下限不贡献。$N$ 和 $E$ 两者包含完全相同的积分 $V_4/(2u)\int_u^{C_c}(1-u^2/C^2)P(C)\,dC$。因而

$$
N(t)-E(t)
=\frac{V_4}{2}\left[u(S-a C)^2\frac{S^2}{C}-\frac{(C-u)^2}{u C}\right]_{C_c} P(C_c).
$$

这在任意 $t>0$ 都成立。以 $\Pi q=q(0^+)+q''(0^+)$ 表示投影，便有

$$
\Pi(N-E)=V_4(2 C_c^3-3C_c+1)P(C_c).
$$

没有先以无墙不变态的常数应力代换径向剖面。即使厚度随墙位置变化，任何紧支在两端之间的剖面都精确相消。以 t16p 的 `wall.tex` 为参照，其中检验逐点极限的 $C_c^{-1}\psi(C/C_c)$ 在本差中给零。

## 边界几何

在边界 dS 共形时间 $T$ 中取

$$
h=\ell^2\sec^2 T\,(-dT^2+d\theta^2+\sin^2\theta\,d\varphi^2).
$$

与上述模向量对应的共形 Killing 场为

$$
\xi=2\pi u[(\cos\theta\cos T-a)\partial_T-\sin\theta\sin T\partial_\theta],
\qquad
\psi=\nabla_i\xi^i/3=-2\pi u a\tan T.
$$

在 $-\theta_0\leq T\leq 0,\ 0\leq\theta\leq \theta_0+T$ 的楔形域 $\mathcal{C}$ 内，光状侧面上 $\xi$ 相切，顶面通量为

$$
\int_{\mathcal C} 3\psi\,d\operatorname{vol}_h=2\pi^2\ell^3 j(t),
\qquad
j(t)=u(1-a)^2=e^{-2t}\operatorname{sech} t .
$$

因此 $j(0)=1$、$j'(0)=-2$、$j''(0)=3$。如果未归一化开角运动与 null UV 演化的相对 Ward 响应完全由边界尺度响应 $\langle\Theta\rangle=\partial_{\log\ell}W/(2\pi^2\ell^3)$ 给出，且其余项为周长，则对应的全差是 $-j(t)\partial_{\log\ell}W/3$ 加周长项。该量的 $\Pi$ 投影是 $-4\partial_{\log\ell}W/3$。这里 $W=-\log|Z_\gamma/Z_{\mathrm{UV}}|$。

## 适用边界

体恒等式需要的是两次比较中同一局域体应力与相同剖面。它不能单独识别开放角核、null 边界通量、共同的熵算符、急剧源变化的接触项或缝合测度。边界几何只计算了光滑 Weyl 插入的系数。把物理响应约化到该插入仍需论证。完整墙上各项的进一步处理见本目录的独立墙面核算。
