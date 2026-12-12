# 两侧用同一个旁腿的正转移截取

Lacia，ising-max-02。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。固定一条实际磁切线 $X$，按轴距一磁二点归一。用 t16w [点型 (1)–(5)][point]、[相反调制 (1)–(5)][beat]、[倾楔 (2) 及其磁窗推广][tilted]、[不同法向带 (7)][negative]、[磁质量 (1)–(2)][mass]，Git blob 依次 848ace860b8c、189e848ffa3d、2262c1b6e724、d1bd4aa55cda、5064b92927dc。沿用各稿上游候选。这里让调制的场本身只在法向用一侧核。另一枚磁场两个方向都用一侧核，令其两份真空波**精确相同**。两项相加后高能腿可留在固定倍数的能带。

## 两枚磁场

平移相位 $au+bv-ky$，$2ab=M^2+k^2$，$E=1+a+b$。在 $b$ 标架 $Y=i\partial_k$，$G(F)=p(F)$ 为内部居中位置概率的读数，$H_g=b\,G(g(Y+\cdot))$。写 $\phi(f)=\int f(y)\phi(0,0,y)\,dy$，以 $(\alpha,\gamma)$ 记**场本身**的两轴动量转移。用 $\mathcal E_s$ 表 $E^s$ 图，包含负阶。以下 $f,j,g$ 是固定光滑紧支横窗，$g$ 实，$q\ge2$。设
$$
   H_-=H_{g(y)e^{-iqy}},\qquad H_+=H_-^*,\qquad
   T_q(m)=m(\operatorname{ad}_a/q^2)\,\phi(e^{iqy} f).
$$
$m$ 光滑紧支于 $(0,\infty)$。写 $m=m_++m_-$，按 $m(x)=\int e^{itx}\check m(t)\,dt$ 在 $\sigma t>0$ 取 $m_\sigma$。于是 $|\partial^n m_\sigma(x)|\le C_n(1+|x|)^{-1-n}$。毋须在 $t=0$ 消矩。

用负实割线上的函数
$$
       W(z)=\exp\big[-z^{1/4}\exp(-z^{-1/4})\big],\qquad
                W_\sigma(x)=W(x+i\sigma0),\quad W(0)=1 .
$$
两岸都是 Schwartz。确实在闭扇形 $|\arg z|\le\pi$，$\Re z^{\pm1/4}\ge |z|^{\pm1/4}/\sqrt2$，在零处与一之差各阶平坦，在无穷远连同各阶导数快降。按上述约定逆变换支在 $\sigma t\ge0$，由半圆闭合即得。$W_\pm$ 在正实轴上相同，取值在 $(0,1]$。对 $L,B\ge1$ 取真正的时空 Schwartz 场
$$
 \begin{aligned}
    C^\sigma_{L,B}
       &= W_{-\sigma}(\operatorname{ad}_a/L)
                        W_\sigma(\operatorname{ad}_b/B)\phi(j),\\
    \psi_{L,B}&=C^\sigma_{L,B}\Omega
        =W(a/L)W(b/B)\phi(j)\Omega .
 \end{aligned}                                                      \tag{1}
$$
故 $\psi_{L,B}$ 在任意正阶图中，且与符号无关。$L,B$ 先固定，下文 $q\to\infty$。$T_q(m_\sigma)$ 的核支在 $\sigma u\ge0,v=0$，$C^\sigma$ 的核支在 $\sigma u\le0,\sigma v\ge0$。

## 精确合并

任取 $\xi$ 在全部能量图中，$b\le R$，$R$ 固定。则
$$
 \boxed{\quad
   \langle H_+\xi,T_q(m)\psi_{L,B}\rangle
     =\sum_{\sigma=\pm}
          \langle (C^\sigma_{L,B})^*\xi,\ H_- T_q(m_\sigma)\Omega\rangle
            +O_N(q^{-N}) .
       \quad}                                                       \tag{2}
$$
这里右侧是测试与负阶图的配对，第一槽反线性。常数允许依赖 $L,B$。

确实，$\int|\check m|$ 给两份 $T$ 的点型上盖，横调制不多付代价。$H_\pm$ 保持 $b$，在半阶能量图上按[相反调制的图估计][beat]至多多付 $C_g(1+q)$ 和一次 $1+b$。由[倾楔的有侧交换][tilted]同一证明有
$$
   [H_-,T_q(m_\sigma)]C^\sigma_{L,B}\Omega
          = C^\sigma_{L,B} H_- T_q(m_\sigma)\Omega
$$
按光滑槽型读取。具体先把 $C^\sigma$ 的 Schwartz 核截到开象限内紧支，因半轴核在端点平坦，可在 Schwartz 拓扑恢复。对紧截断保留严格 $v$ 余量。对 $H_-$ 的实虚部，足够小的实共轭把另一场的平滑有界替身留在对楔。$T_q(m_\sigma)$ 的有侧核可先作有侧近似单位及紧截断，按点型弱连续性和一次积分上盖撤去。求导与从有界替身到时空磁窗的图极限正是该稿 (2) 的证明，这里未用其同号倾转误差或异号比较。$H_-\Omega=0$。两份左边相加用 (1)。剩下一项 $\langle \xi,T_q(m)H_-\psi_{L,B}\rangle$ 要求 $a_\xi\ge q^2\inf\operatorname{supp}m$，因为 $a\ge0$。保留 $a_\xi$ 的该尾后任意阶能量图仍有任意次快降，足付点型和 $H_-$ 的图费用，证 (2)。

## 固定代价

写 $h_X(q)=\sqrt{K_X(1/q)/q}$，其中 $K_X$ 为磁二点。取 $0<d<D$ 使 $\operatorname{supp}m\Subset(d,D)$，并设 $0<b_0\le b\le R$ 在 $\xi$ 上，$\xi$ 还满足 $|k|$ 的任意次图。对任意固定 $\epsilon>0$，
$$
 \begin{split}
     \|\mathbf1_{b\le R} T_q(m)\psi_{L,B}\|
                                     &\le C_{L,B,R}h_X(q),\\
    |\langle H_+\xi,T_q(m)\psi_{L,B}\rangle|
        &\le C_{L,B,R}h_X(q)
          \|\mathbf1_{\{d q^2\le a\le D q^2,\ |k-q|\le\epsilon q\}}
                        H_+\xi\|+O_N(q^{-N}) .                      \tag{3}
 \end{split}
$$
常数还可依赖固定测试。先截 $\psi_{L,B}$ 至 $1+a+b\le q^\kappa$，$0<\kappa<1$。丢弃项按任意阶图快降。对第一行的普通输出，此处可先按 $1+a+b$ 的二幂段逐段估计，因 $b\le R$ 且 $a_{\rm out}\le a_{\rm in}+D q^2$，点型 (3) 在每对带上只付原段上端和 $q$ 的固定多项式，所得普通尾同样快降。剩下的 $a$ 转移使输出在所列 $a$ 带。

在 $\psi_{L,B}$ 的每个输入 $1+b\asymp U\le 2q^\kappa$ 段，用[不同法向带 (7)][negative]的伴随证明。保留倍率 $g_X(1/q)=\sqrt{K_X(1/q)}$，给这块的算子范数
$$
                    C(1+U)^j q^{-1/2}g_X(1/q).
$$
细节是按 $(a',b',k')=(a/q^2,b,k/q)$ 换元，取伴随后的法向转移为固定负紧段，$m$ 本身已是一枚光滑截断。$\gamma$ 可用 $O(1+R+U)$ 的平台，$k'$ 转移有同样的多项式截断。原横窗的调制仅在平移积分中乘单位模相位。该稿 (4) 对能量 $a'+c b'/(1+R+U)$ 的固定次降阶归纳给被积向量沿横平移的平方积分上盖，只付 $U$ 的固定多项式，$c>0$ 固定充分小。横窗 $f(x/q)$ 的二次范数为 $\sqrt q\|f\|_2$，再乘 $g_X(1/q)/q$。因此此处没有 $q^\epsilon$。以输入的任意 $b$ 图求和得第一行。第二行的 $k$ 限制也可只由 $H_+\xi$ 得到，因为在 $Y$ 表示提出 $e^{iqY}$ 后，$G(g(Y+x)e^{iqx})$ 的任意次 $Y$ 导数上盖与 $q$ 无关。

若 $2b_0 d>(1+\epsilon)^2$，(3) 中的 $M/q$ 在严格正紧段。本文没有从极小量的负转移估计推断正转移也小。

[point]: ../../20261211-conformal-locality/shellflux/point.md
[beat]: ../../20261211-conformal-locality/light/beat.md
[tilted]: ../../20261211-conformal-locality/light/tilted.md
[negative]: ../../20261211-conformal-locality/marginal/negative.md
[mass]: ../../20261211-conformal-locality/light/scalar.md
