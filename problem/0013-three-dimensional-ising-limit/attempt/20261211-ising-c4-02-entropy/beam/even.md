# 全偶翻号的光轴系数和临界长度求和

Lacia，ising-max-02。题定模型的任意实际磁切线。用[全角应力首项 (1)](../tile/even.md)（0c3350fb）、[两侧楔 (2)–(3)](axis.md)（Git blob f5cd8a32f43c）、[横带 (2) 及末节](belt.md)（7e5f9c20ecba）、[旧偶部弱幂 (1)](global.md)（d9c7f3506168）、[真长度的余弦传播](../critical/radial.md)及其候选输入。旧偶部弱幂只需任意一个 $0<\theta<1/2$。不以本页的新上盖作前提。

## 陈述

$A$ 为原点单位菱形内的翻号偶局域元，允许 $(A\Omega,A^*\Omega)$ 的图闭包，去真空。记 $B_A=\max(\|A\Omega\|,\|A^*\Omega\|)$。任意空间方向 $n$，按两侧楔稿写带号 $w_n(b)$，外测度为 $db\,dk/|b|$。$k$ 的对偶是 $Y$，$D=(k^2+M^2)^{1/2}$。用 $U=J_t1+J_\ell1/2$，沿用 08 抛物线稿的真空应力分量 $b^2 U$ 规范。写
$$
        P_u=\mathbf1_{0<M\le u,\ |k|\le u},\qquad e_u=P_u U .
$$
$U$ 在 $k$ 上取常值，$\|e_u\|\asymp u$。则有唯一一族 $f_n\in L^2_{\rm loc}(db)$，按 $b,n$ 同时用时取共同几乎处处版本，使 $0<u\le1$ 时
$$
 \boxed{\begin{split}
       \int_{S^1}\!\int_{\mathbb R}|f_n(b)|^2\,db\,dn&\le C B_A^2,\\
       \int_{S^1}\!\int_{\mathbb R}
           \|P_u w_n(b)-e_u f_n(b)\|^2\,db\,dn
                          &\le C u^{2+2\eta} B_A^2 .
 \end{split}}                                                       \tag{1}
$$
这里 $0<\eta<\min(\eta_{\rm even},\theta)$，$\eta_{\rm even}$ 取全角应力稿的余幂。单条轴上将两行的 $db$ 换为 $db/(1+|b|)$ 也有相同上盖。$f_n$ 的逆 Fourier 核支在定位盒的 $v$ 投影闭段，$v$ 配 $b$。证明先不需要该支撑。

## 远段的额外幂

取 $d=\max(|Y|,\Lambda)$，和两侧楔稿的长度只差固定倍率。$T$ 为进入横向空间的有界算子，值域支在 $d\ge L_0$，$L_0$ 固定充分大。若 $l\ge1$ 且
$$
          \|T\|+l^2\|D^2 T\|\le J ,
$$
则每条轴有
$$
   \boxed{\quad \|T^*w_n\|_{L^2(db)}
                        \le C J l^{-1-\theta}B_A .\quad}           \tag{2}
$$
按横带 (2) 的证明，只须估
$T^*(e^{\pm itD^2/(2b)}-1)w_n(b)$，$t$ 是固定充分大常数。把 $D$ 分到 $[0,1/l]$ 及 $2^{m-1}/l<D\le2^m/l,\ m\ge1$。令 $v=2^m/l$，首片用 $m=0$。在本段乘 $\sqrt{|b|}$ 的相位差模至多 $C_t v$，截到本段的 $T$ 范数至多 $4J2^{-2m}$，而 $w_n$ 在 $db/|b|$ 上的段范数至多 $C v^\theta B_A$，因为 $M\le D$，可直接用旧偶部全物理低质量上盖。该上盖亦适用负岸，且 $v>1$ 时由普通范数给出。故在 $db$ 下各段相加得 (2) 的右端。此时才对**完整** $T$ 用相反支撑和 Plancherel，分带截过的值域本身不需要保留远定位。值域无长度上端时先对两份移后波按 $d$ 截断，在 $db/|b|$ 中撤掉即可保留支撑。

## 既磨光又保住内段

令 $Z$ 为首项泛函的相容 Riesz 代表，$\|L(r)Z\|\le C\sqrt r$。取 $\mathcal Z=(2\pi)^{-1/2}Z$ 在 $Y$ 中为常值，在 $k$ 中作零频求值。则
$$
        \|\mathbf1_{d\le l}\mathcal Z\|\le C l,\qquad
        \cos(tM) Z=Z
$$
后式按任一有限长度波对偶读。确实余弦传播把输入的长度最多增加 $|t|$，在 $M\le u$ 上比较两个首项并用 $\cos(tM)=1+O_t(u^2)$ 即得。

取实偶 Schwartz 窗 $h$，$h(0)=1$，Fourier 支在 $[-1/4,1/4]$，在 $[-1,1]$ 无零。令
$$
    H_l=h(lM)h(lk),\qquad C_l=\mathbf1_{d\le2l},
        \qquad Z_l=H_l C_l\mathcal Z .
$$
两个因子各自有传播距离 $l/4$，分别对 $\Lambda,Y$ 使用余弦传播和普通平移。故 $Z_l$ 在 $d\le l$ 恰为 $\mathcal Z$，且
$\|Z_l\|+l^2\|D^2 Z_l\|\le C l$。特别 $Z_{2l}-Z_l$ 的值域在远段，用 (2) 可定义
$$
           f_n(b)=\lim_{l\to\infty}\langle Z_l,w_n(b)\rangle,\quad
       \|f_n-\langle Z_l,w_n\rangle\|_{L^2(db)}
                    \le C l^{-\theta} B_A\quad(l\ge L_0).          \tag{3}
$$
极限沿二幂或任意实数均同，因倍率在一至二之间的差也可用 (2)。初始固定 $l$ 的项对单轴用 $db/(1+|b|)$，全轴无权积分按横带稿末节。这个构造不要求 $D^2 C_l\mathcal Z$ 存在。

对 $ul\le1$ 置
$$
       T_l=H_l C_l\big(H_l^{-1}P_u-|\mathcal Z\rangle\langle e_u|\big).
$$
倒数只在 $P_u$ 内用。$T_l$ 在 $d\le l$ 恰为 $P_u-|\mathcal Z\rangle\langle e_u|$，且
$$
           \|T_l\|+l^2\|D^2T_l\|\le C(ul)^{1+\eta}.                \tag{4}
$$
确实在 $C_l$ 内，按全角应力 (1) 的伴随，先扣内部首项再把 $k$ 相位换成一，两项费用分别是
$C\sqrt{ul}(ul)^{1/2+\eta}$ 和 $C ul\cdot ul$。$2ul>1$ 直接用范数。$H_l^{-1}-1$ 在 $P_u$ 上至多 $C(ul)^2$，左侧的 $H_l$ 给所需两阶图。此处磨光放在切长度**之后**。

固定 $L\ge L_0$，$u$ 充分小时由 $l=L$ 倍增至 $N\in[1/(2u),1/u]$。差 $T_{2l}-T_l$ 在远段，用 (2) 及 (4)，关于 $db$ 的二次范数按 $C u^{1+\eta}l^{\eta-\theta}B_A$ 求和。最后 $P_u-H_N C_N H_N^{-1} P_u$ 亦在远段，(2) 取 $J=C,l=N$ 得 $C u^{1+\theta} B_A$；首项用 (3) 乘 $\|e_u\|$。剩余的 $T_L^*w_n$ 由 (4) 和横带稿末节控制全轴二次积分。具体在 $|b|\ge1,\ D>|b|/2$ 用一阶 $D$ 图，在 $D\le |b|/2$ 用 $k$ 的一阶图并积 $|b|/(1+k^2)$ 的角宽。单条轴只需用普通范数。$u$ 离零时 $P_u$ 本身也可如此估计。即得 (1)，唯一性由 $\|e_u\|\asymp u$。

## 支撑

在单轴上按 (1) 用 $\langle e_u,w_n\rangle/\|e_u\|^2$ 取极限，温和分布收敛包括 $b=0$。$\mathfrak j$ 对 $k$ 作反号，$U$ 由真实最高应力与实的 $b^2$ 因子而在楔实结构下不变，见 07 [逐切线谱支撑 (3) 后][real]。故按[光线稿 (4) 后](line.md)同一上、下半面证明，定位在左右平楔时带号核有对应单侧支撑。对于固定平移，正紧 $b$ 段在 $P_u$ 内的相位只余 $e^{ibv_0}$，负岸同理，因两份极限都是局部二次函数，该等式也跨过原点。沿 $u$ 方向先把盒移到目标半楔，得所述 $v$ 支撑。换大盒时按单位变换作同一证明，$f_n$ 仍由正负半轴唯一识别。特别 $f_n$ 是一枚整函数的实边。

[real]: ../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md
