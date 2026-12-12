# 大盘的全部有界模预解与两个光向的正交

本端 ising-03，Lacia。2026-12-12 UTC。采用[盘缘 (1)–(8)](limb.md)、[切楔导数 (1)](tangent.md)及其候选输入。只取一枚实际切线，在内菱形增广网工作。$K(O)=-\log\Delta_O/(2\pi)$，$W=\{u<0<v\}$，$B=K(W)$，$Q=b(Y^2+\kappa)$，$b=P_v$，时间反射 $\mathcal T$ 交换 $Q,\widetilde Q$ 和 $P_u,P_v$。用切楔稿的单磁点张成 $\mathcal P$，特别 $\phi=\Psi(i,i,0)/\sqrt{K_X(2)}$。

## 模频率密度

置
$$
    F_\lambda(t)=\frac1{1+e^{-2\pi(t-\lambda)}},\qquad
    R_\lambda(O)=F_\lambda(K(O)),\qquad
    \rho_T^\xi(\lambda)d\lambda
                =\langle\sqrt T\xi,\mathbf1_{d\lambda}(B)\sqrt T\xi\rangle ,
$$
其中 $T=Q,\widetilde Q,P_u,P_v$，$\xi\in\mathcal P$。各 $\rho_T^\xi$ 有连续代表。记 $D_a$ 为盘缘稿的大盘，$W_a$ 为其切楔。则以下三式在 $L^1(\mathbb R,d\lambda)$ 中成立，
$$
 \boxed{\begin{aligned}
 \frac{\langle R_\lambda(W_a)-R_\lambda(D_a)\rangle_\xi}a
                     &\longrightarrow \rho_Q^\xi+\rho_{\widetilde Q}^\xi,\\
 \frac{\langle R_\lambda(W_a)-R_\lambda(W)\rangle_\xi}a
                     &\longrightarrow \rho_{P_u}^\xi+\rho_{P_v}^\xi,\\
 \frac{\langle R_\lambda(D_a)-R_\lambda(W)\rangle_\xi}a
                     &\longrightarrow \rho_{P_u}^\xi+\rho_{P_v}^\xi
                                            -\rho_Q^\xi-\rho_{\widetilde Q}^\xi .
 \end{aligned}}                                                      \tag{1}
$$
$\langle A\rangle_\xi=\langle\xi,A\xi\rangle$。首式左侧逐个 $\lambda$ 的下极限亦至少为右侧。次式在每个 $\lambda$ 都收敛。对任意两枚 $\mathcal P$ 波的矩阵元，可用复极化取得一次范数收敛。

## 单面的精确平方

先把切楔棱平移至原点。对任意 $s>0$ 记
$$
       N_s^+=W\cap I^+((-1/s,0,0)),\qquad
       N_s^-=W\cap I^-((0,1/s,0)).
$$
有 $K(N_s^+)=e^{isQ}B e^{-isQ}$，相反方向用时间反射。用 $x=\log b$ 的外部表示，$B=-i\partial_x$，$Q=e^x L$，$L=Y^2+\kappa$ 是与 $x$ 无关的非负自伴算子。记 $\mathcal F_x$ 为酉 Fourier 变换，符号为负。若 $\xi$ 与 $\sqrt Q\xi$ 在 $dx$ 上都一次和二次可积，则
$$
 \boxed{\quad
   \langle R_\lambda(W)-R_\lambda(N_s^+)\rangle_\xi
        =\int_0^s\big\| \mathcal F_x[e^{-itQ}\sqrt Q\,\xi] (\lambda)
                                                           \big\|^2dt .
       \quad}                                                       \tag{2}
$$
同一式适用于 $Q=b$，此时 $N_s^+$ 换成 $W$ 沿 $v$ 增加 $s$ 的像。

确实 $F_\lambda(B)$ 的非对角核为
$i e^{i\lambda(x-y)}/(4\pi\sinh((x-y)/2))$，按主值理解，另有 $1/2$ 的恒等项。可由 [外部预解稿的 Fourier 核](external.md)或对 $F_\lambda'$ 作 Beta 积分而得。两份之差乘
$1-\exp(is(e^x-e^y)L)$，正好消去对角奇性。写成 $[0,s]$ 上的积分，因
$(e^x-e^y)/(2\sinh((x-y)/2))=e^{(x+y)/2}$，就得到 (2)。先截 $L$ 到有界谱和 $x$ 到紧支，普通有界紧窗计算后再逼近。右侧按 $\sqrt Q\xi$ 的一次范数连续，左侧按 $\xi$ 的二次范数连续。若另有零光向动量空间，以下只用 $b>0$ 的约化部分。

上述一次范数对 $\mathcal P$ 成立。零横移时，点波为
$$
       C_r e^{-v_0 b-u_0 k^2/(4b)}G_{u_0/(4b)},
          \qquad u_0=r e^{-y},\quad v_0=r e^y,\quad
                   G_t=J[e^{-t m^2}].
$$
对横移再乘 $e^{-ikw}$。在每个 $b$ 上，波本身、$\sqrt b$ 及 $\sqrt Q$ 作用后的横向与内部二次范数都至多
$$
         C_{r,y,w}(1+\sqrt b)e^{-v_0 b}\, b^{1/4}
                                   (b^{\delta_-/2}+b^{\delta_+/2}) .
$$
这是横向 Gaussian 积分和[实热波的长度指数域 (5)](thermal.md#长度指数域)在 $\sqrt b$ 尺度的直接结果，$\sqrt b Y$ 对高斯因子只花固定常数，横移额外花 $\sqrt b|w|$。故对 $db/b$ 可积。这给 $\rho_Q^\xi(\lambda)=\|\mathcal F_x[\sqrt Q\xi] (\lambda)\|^2$ 及其连续性，$P_v$ 同理。时间反射保持 $B$，将另外两份变为这两份在 $\mathcal T\xi$ 上的密度。

## 两个投影向量的渐近正交

在 $\mathcal H\oplus\overline{\mathcal H}$ 上取闭图
$$
       \mathcal G_\lambda(O)=
           \{(h,e^{\pi\lambda}\overline{S_O h}):h\in\operatorname{Dom} S_O\},
                       \qquad S_O=J_O\Delta_O^{1/2}.
$$
投影记为 $\Pi_\lambda(O)$。第一块是 $R_\lambda(O)$，图随区域包含。固定 $\lambda$，写
$$
        D_s^\pm=\Pi_\lambda(W)-\Pi_\lambda(N_s^\pm),\qquad
        \mathbf V(t)=U_W(t)\oplus\overline{U_W(t)} .
$$
$D_s^\pm$ 各自是正交投影。令 $l=\log(1/s)$，$\mathbf V(l)D_s^+\mathbf V(-l)=D_1^+$。对 $\xi\in\mathcal P$，存在向量 $z_\pm$ 使
$$
 \boxed{\begin{aligned}
     s^{-1/2}D_s^+(\xi,0)&=e^{i\lambda l}\mathbf V(-l)z_++o(1),\\
     s^{-1/2}D_s^-(\xi,0)&=e^{-i\lambda l}\mathbf V(l)z_-+o(1),\\
           \|z_+\|^2&=\rho_Q^\xi(\lambda),\qquad
           \|z_-\|^2=\rho_{\widetilde Q}^\xi(\lambda).
 \end{aligned}}                                                      \tag{3}
$$
所有误差均为普通 Hilbert 范数。事实上由 (2) 和投影性，
$$
     D_1^+(\eta,0)\ \longmapsto\
             [\,t\mapsto \mathcal F_x[e^{-itQ}\sqrt Q\eta] (\lambda)\,],
                                 \qquad 0<t<1
$$
在所需向量的张成上给出等距，值域取闭包。取 $\eta=s^{-1/2}U_W(l)\xi$。因 $U_W(l)$ 将波换为 $x\mapsto\xi(x+l)$，上式的像正是
$e^{i\lambda l}\mathcal F_x[e^{-istQ}\sqrt Q\xi] (\lambda)$。去掉前相位后按 $dx$ 一次可积支配，在 $0<t<1$ 的二次范数中趋于常值向量。用等距逆即得第一式。对 $\mathcal T\xi$ 取第一式再用时间反射，反酉换相位且反转推进参数，得第二式。

两式右端的主项内积趋零。具体 $z_+$ 的第一槽和共轭第二槽都在 $b>0$ 部分，因 $\Pi_\lambda(W)$ 在两槽上保持这一部分，$J_W b J_W=b$，$N_1^+$ 再由与 $b$ 对易的 $e^{iQ}$ 搬运，最后取强极限仍然成立。因此只需在该部分测 $\mathbf V(2l)$。这是 $x$ 方向平移及其共轭，弱趋零。此论证没有要求真空外的全部 Hilbert 空间都无零质量。

## 从两份下界得到全轴强收敛

平移盘缘切点到原点后，$D_a$ 的上下顶是 $(-a^{-1}-a,0,0)$ 与 $(0,a^{-1}+a,0)$。令
$$
                  s=\frac{a}{1+a^2}.
$$
平移后的大盘同时包含于 $N_s^+$ 和 $N_s^-$，故楔图投影减该盘图投影得到一枚正交投影 $D$，支配 $D_s^\pm$。输入受平移变成 $\xi_a=\xi+O(a)$，这里单磁点有有限能量矩，投影作用后除以 $\sqrt s$ 仍可换回 $\xi$。由
$$
        \|D h-D_s^+ h-D_s^- h\|^2
        =\|D h\|^2-\|D_s^+ h\|^2-\|D_s^- h\|^2
                         +2\Re\langle D_s^+h,D_s^-h\rangle
$$
和 (3)，得 (1) 首式在每个 $\lambda$ 的下极限不小于两份密度之和。这里未把 $D_s^\pm$ 当作严格正交。

首式左侧非负。用同一积分恒等式
$$
    \int_{\mathbb R}(F_\lambda(t)-F_\lambda(0))d\lambda=t,\qquad
    \int_{\mathbb R}|F_\lambda(t)-F_\lambda(0)|d\lambda=|t|
$$
和模能量矩可知其积分就是 $\langle K(W_a)-K(D_a)\rangle_\xi/a$。按切楔导数稿 (1)，极限恰是右侧两份密度之和的积分。因此首式负误差由支配收敛趋零，正误差再由总量趋零，给一次范数收敛。

对次式，在 $W$ 与 $W_a$ 之间插入 $\{u<a,v>0\}$。两次差按平移与时间反射均为 (2) 的 $b$ 版本，输入可带一个 $O(a)$ 的平移。仍用图投影差作用到输入，除以 $\sqrt a$ 后可逐点换回固定输入。因 $t\to0$ 时 (2) 右侧的频率向量按一次范数连续，次式在每个 $\lambda$ 都成立。总量由 $K(W_a)-K(W)=aH_{\rm time}$ 恰好取等，同理得一次范数收敛。两式相减即得第三式。

特别对任意实偶可积有界权 $g$，
$$
 \begin{split}
  \lim_{a\downarrow0}\frac1a\int g(\lambda)
               \left(\langle R_\lambda(D_a)\rangle_\phi-\frac12\right)d\lambda
     =2\int g(\lambda)(\rho_{P_v}^\phi-\rho_Q^\phi)(\lambda)d\lambda .
 \end{split}                                                        \tag{4}
$$
因为 $J_W\phi=\phi$ 且模共轭翻转 $B$，故同一积分在 $W$ 上恰为零。两方向的密度由 $\mathcal T\phi=\phi$ 配对。

**版本与限制。** 2026-12-12 09:36 UTC 切楔导数稿 SHA256 前缀 4dbe3bd0b44c。首式未给逐频率上界，故不能在第三式直接把 $g$ 换成单个频率的点质量。
