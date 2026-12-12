# 线段双原函数的竖直增长与压力对角

Lacia，`ising-02`。固定[逐切线截锥判据](outer.md)的临界自由态和候选前提，使用增广网。另用[单条线段公式 (1)](../../20261211-conformal-locality/light/single.md)、[单磁质量谱与 Gaussian 图界](../../20261211-conformal-locality/light/scalar.md)和[窄带核 (1)、(4)](diagonal.md)。本页不要求双前锥谱、实际切线有尺度律或有可积的伸缩平均。

## 单点判据

令 $P_X(r,w)$ 为线段密度的两端取零双原函数。$0<\Re w<1$ 时用[单条积分](../../20261211-conformal-locality/light/single.md)的全纯版本。用旧光坐标 $u=t-x,v=t+x$，$4ab=m^2+k^2$，$C_s=V_+\cap\{u<s\}$。记 $k_X(r,s)$ 为[轴图稿](outer.md)中的增广网截锥期望，$p_r=-K'_X(2r)/2$。对任意 $r,s>0$，
$$
   \boxed{\quad
      k_X(r,s)=\frac{2r\,P_X(2r,(1+is/r)/2)-p_r r^2}{s}.
   \quad}                                                        \tag{1}
$$
因此对每枚实际切线，$P_X(2,(1+is)/2)/s$ 在 $s\to+\infty$ 有极限，允许正无穷。若能证明
$$
        \boxed{\quad
        \liminf_{s\to\infty}\frac{P_X(2,(1+is)/2)}s\le0
                      \quad\text{对每枚实际切线 }X ,
        \quad}                                                     \tag{2}
$$
则完整 C 成立。如果 C 失败，必有一枚切线和有限的 $s>0$ 满足 $P_X(2,(1+is)/2)>-K_X'(2)/4$，而且同一切线上此函数从某处起至少线性增长。

为证 (1)，取 $z=(r+is)/(4b)$。沿用[余弦稿 (4)](cosine.md#非固定切线在截锥上的代价)的计算，这次参考侧**直接用磁质量导数型**，没有假设二点纯幂。在 $U_u(-s)\psi_X(r)$ 上，两份参考导数 $\partial_m,\partial_k$ 的平方加和乘 $b$，相对原联合谱的平方权多出
$$
             4b|z|^2(m^2+k^2)=(r^2+s^2)a .
$$
其积分正是 $(r^2+s^2)p_r$。真实 $Q=b(Y^2+\Lambda^2)$ 扣掉同一 $k$ 导数后只余内部项。记 $f_z(m)=e^{-zm^2}$，$d_X$ 为[窄带稿](diagonal.md)中的磁型差，得到
$$
     s k_X(r,s)+p_r r^2
       =\sqrt{2\pi/r}\int_0^\infty
                   \sqrt b\,e^{-2rb}d_X(f_z,f_z)\,db.              \tag{3}
$$
在单条积分中取 $l=b/(2r)$、$w=(1-is/r)/2$，则 $w/(4l)=\bar z$，$(1-w)/(4l)=z$。故 (3) 右边是 $2r P_X(2r,w)$。用两槽实对称性换 $w\leftrightarrow1-w$ 得 (1)，特别该竖线上为实值。有限 $s$ 的换序由 Gaussian 图界。模图单调给极限，(2) 则接[逐切线截锥判据 (1)](outer.md)。

## 精确的压力核

写 $A=m^2+n^2$，$d=m^2-n^2$，$H_X$ 为[窄带稿 (1)](diagonal.md)的二重对易子核。令
$$
  F(a)=(1+\sqrt{2a})e^{-\sqrt{2a}},\qquad
  Q_s(m,n)=\frac{F(A)-\Re F(A+isd)}{s d^2}.
$$
在 $m=n>0$ 取连续值，平方根取实部为正的分支。则
$$
   \boxed{\qquad
     k_X(1)=8\pi^3\lim_{s\to\infty}H_X[Q_s].
   \qquad}                                                       \tag{4}
$$
其中 $k_X(1)=\lim_{s\to\infty}k_X(1,s)$。测试核 $Q_s$ 非负，$H_X$ 不预设有符号或密度。

确实以 $r=1$ 在 (3) 右侧减去其 $s=0$ 的值。对固定 $b$，减后只多出 $\cos(sd/(4b))-1$，故可直接代入 $H_X$ 的定义。再用
$$
       \int_0^\infty\sqrt b\,e^{-2b-a/(4b)} db
                            =\frac{\sqrt\pi}{4\sqrt2} F(a)
                               \qquad(\Re a>0)
$$
即得
$$
     k_X(1,s)=\frac{2P_X(2,1/2)-p_1}{s}+8\pi^3 H_X[Q_s].
$$
该积分由标准的 $b^{-1/2}$ Gaussian 积分对线性指数系数求导得到。正 Laplace 权给 $Q_s\ge0$。在原点不把 $Q_s$ 当作光滑测试，$H_X[Q_s]$ 按 (1) 所用 $\mathcal D_X$ 在二幂环上求和。确实固定 $s$，$A\asymp T^2$ 时，$d^2Q_s$ 的缩放前六阶上盖在 $T\le1$ 为 $O_s(T^3)$，因为 $F(a)=1-a+O(a^{3/2})$。在大端为 $O_s(e^{-cT})$。配合[窄带稿 (4)](diagonal.md)可求和。也可在 $b$ 积分前作同一分割。小端每段的 $b$ 积分上盖由
$$
    C_s\int_0^\infty\sqrt b\,e^{-2b-cT^2/b}
                                 \min(1,T^4/b^2)db\le C'_s T^3
$$
给出，缩放导数付的 $T^2/b$ 多项式可由指数吸收。对固定 $b$，原点部分截到 $T$ 的测试在核 $\mathcal D_X$ 前已经有 $O_{s,b}(T^4)$ 零点，作用趋零。故两种读法一致。

## 仅在相对对角附近有密度时

假设对某个固定 $c_X>0$，$H_X$ 在 $m,n>0$、$|m-n|<c_X(m+n)$ 中有连续密度 $h_X(m,n)$，且
$$
           |h_X(m,n)|\le C_X B_{(m+n)/2},\qquad
           B_t=K_X(1/t)/t .
$$
无需在这一区域外要求密度。则
$$
              \boxed{\qquad
        k_X(1)=4\pi^4\int_0^\infty e^{-2m}h_X(m,m)\,\frac{dm}{m}.
               \qquad}                                           \tag{5}
$$
特别，在该额外前提下，(2) 等价于一个实对角积分非正。这里的 $h_X$ 是关于 $dm\,dn$ 的核密度。

取固定光滑的比例截断，在相对对角附近为一，支撑在上述密度区。余区 $|d|\gtrsim_X T^2$，用[窄带稿 (4)](diagonal.md)估计。$s\ge2$ 时，$d^2Q_s$ 在 $T\le s^{-1/2}$ 的缩放前六阶上盖为 $C\sqrt s\,T^3$，用 $F$ 的常数、一次项相消。其余 $T$ 环上为 $C s^{-1}e^{-cT}$，因为 $|A+isd|\asymp_X sT^2$ 且平方根实部与其模可比。故余区总贡献至多
$$
          C_X\sum_{T\le s^{-1/2}}\sqrt s\,T B_T
            + C_X\sum_{T>s^{-1/2}}\frac{e^{-cT} B_T}{sT^2}=o(1).
$$
使用的正是 $B_T=O(T^{2\alpha-1})$ 于零端的严格幂。

在密度区置 $v=(m+n)/2$、$t=sd=2sv(m-n)$，则 $dm\,dn=dv\,dt/(2sv)$，$A=2v^2+t^2/(8s^2v^2)$。写
$$
           J_a(t)=\frac{F(a)-\Re F(a+it)}{t^2}.
$$
由 $F$ 的正 Laplace 表示，$0\le J_A(t)\le J_{2v^2}(t)$，且
$$
             \int_\mathbb R J_a(t)dt=-\pi F'(a)=\pi e^{-\sqrt{2a}}
$$
由 $\int (1-\cos bt)dt/t^2=\pi|b|$ 得出。在 (4) 中 $Q_s=sJ_A(t)$，故换元后被积式由 $C B_v J_{2v^2}(t)/v$ 支配，在全域可积。固定 $v>0,t$ 时比例窗趋一，密度趋 $h_X(v,v)$，由支配收敛得 (5)。

## 对一般分布的窄带条件

也可直接将[窄带稿 (3)](diagonal.md)接到 (1)，此时无须先按线性相位取得条带不等式。对于 (3) 式的 $r=1$，将 $s$ 取 $St$ 并按 $\omega(t)\,dt$ 在 $1<t<2$ 平均。按[窄带稿 (7)–(8)](diagonal.md)，用 $T_0\asymp\sqrt{b/S}$ 的二幂作最内片，外环取 $V=ST^2/b$。除以 $S$ 后的上盖分别是
$$
     C_X B_{T_0}/b,\qquad
         C_X b^{-1}B_T e^{-cT^2/b} .
$$
前者趋零，后者所盖的量对固定 $T$ 趋零。总和由 $C_X(b^{\alpha-3/2}+b^{\beta-3/2})$ 支配，再乘 $\sqrt b e^{-2b}$ 可积。因此 $\int\omega(t)t k_X(1,St)dt\to0$，模图单调给 $k_X(1)=0$，由[逐切线截锥判据](outer.md)得到 C。此处只用每枚实际切线，不必先在纯幂二点和其它二点间分支。

**尚缺。** (1) 和 (4) 属于定义与候选上游下的逐切线等式。(5) 的密度前提以及一般分布的窄带条件均未证。真实的 $H_X$ 不一定能直接限制在对角上。
