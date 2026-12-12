# 低密度格与两个对数因子的薄剖面

ising-03，Lacia。2026-12-12 UTC，条件证明。以本端[自身采样点的密度 (3)–(7)](../segment/density.md)（本机 Git blob 前缀 33add5fe）的热尺度法为基础，另用[平移一致小量 (1)](translate.md)、[短集合的链式](../segment/small.md#短集合)、02 [有限窗换元 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/ward.md)及各自所列前提。改动有三处。先保留总动量 $b$，再把截断原函数的斜率在大密度处取零，最后在后半段热尺度上计算。这样可以读出远低于一的密度水平。

## 结论

固定实际切线 $X$ 的长度一对数轨道窗，$x$ 是[横窗稿](translate.md)所列的原点推进 Gaussian 测试的有限复张成，取该输入成立的扇区。写 $\mathsf L$ 为完整光线位置动量测度，$\mathsf L(\mathbb R)=b$、$\mathsf L(f)=H_f$。$\mathbb E_x$ 表 $x$ 的交换谱分布积分，不除以 $\|x\|^2$。对任意固定 $N>0$，$T\to\infty$ 时，一致于 $0<r\le e^{-T},\ c\in\mathbb R,\ T^{-N}\le L\le 1$，
\[
  \boxed{\quad
    \mathbb E_x \min\!\left(1,\frac{\mathsf L([c-r,c+r])}{Lr}\right)
                   \le o_x(1)\,T^{-2/5} L^{-1/5} .
       \quad}                                                        \tag{1}
\]
小量还允许依赖 $N$。若不取 08 的一致消项，而只用[法向壳稿](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#平移频带的一致性)的平移一致有界，则右边的 $o_x(1)$ 改成 $C_x$。

特别地，对每枚指定实际切线 $X$，任意固定 $h\in C_c^\infty(\mathbb R)$ 实值和任意**固定**向量 $v$ 在上述扇区中，
\[
  \boxed{\quad
   \sup_{c\in\mathbb R,\ |s|\le P(\log P)^2}
      \big\|\big(\exp(i s H_{h(P(\cdot-c)),X})-1\big)v\big\|
                          \longrightarrow0 .
      \quad}                                                        \tag{2}
\]
因而[薄剖面双楔 (1)](barrier.md#逐切线全部强收敛目标)及[两档联合律 (1)](joint.md#设定)的条件 $\liminf P_j B_j>0$ 可以放宽至
\[
                   \liminf P_j B_j(\log P_j)^2>0                  \tag{3}
\]
而其余条件照旧。此处 $P_j B_j\to0$ 时要保留源向量所在扇区的法向壳及消项输入。

## 热层和总动量

采用[密度稿](../segment/density.md#热尺度)的各量，把该稿的 $\rho$ 全部改为 $\mathsf L$，积分权用 $\omega(y)=(1+(y-c_0)^2)^{-1}$，$c_0$ 任意，下面常数和小量均一致。为清楚起见，$s$ 在证明内是对数尺度，$r=e^{-s}$。以 $h_0$ 表标准 Gaussian 密度，$(f)_r=r^{-1} f(\cdot/r)$。记
\[
 \begin{gathered}
    m=(h_0)_r*\mathsf L,\qquad q=r\partial_y m,\qquad
    W=(|h_0''|^2)_r*\mathsf L,\qquad
    H_y=r m(y),\quad A_y=r q(y),\\
    X_s(L)=\mathbb E_x\int\omega\,\mathbf1_{\{m\le L\}}W\,dy,\qquad
    Y_s(L)=\mathbb E_x\int\omega\,\mathbf1_{\{m\le 2L\}}q^2\,dy .
 \end{gathered}
\]
上横线现在表示 $[T/2,T]$ 上的归一平均。对任意 $L>0$ 有
\[
                   \overline Y_T(L)\le C_x\,\min(L,L^2)/T.         \tag{4}
\]
事实上 $\partial_s m=-r^2\partial_y^2m$。取 $0\le\Psi_L''\le1$ 在 $[0,2L]$ 为一、在 $[3L,\infty)$ 为零。令 $\Psi_L(0)=0$。取 $\Psi_L'(0)=0$，有 $|\Psi_L(m)|\le 3Lm$，于是
\[
   \partial_s\int\omega\Psi_L(m)
                =\int\omega\Psi_L''(m)q^2-r^2\int\omega''\Psi_L(m)
\]
给出 $CL\mathbb E_x b/T$，因 $\int m=b$。若改为 $\Psi_L'(3L)=0$，有 $|\Psi_L(m)|\le9L^2$ 在整个非负轴成立。$\omega,|\omega''|$ 均一次可积，故得到 $CL^2\|x\|^2/T$，即 (4)。

置 $K=\sqrt{2a}$，用完整动量 $H_f$ 及 $\Gamma(V,U)=[V,[K^2,U]]/2$。在每个正紧 $b$ 带内，$K^2=(2ab)/b$，而 $H_f=bG_f$，故
$\Gamma(H_f,H_g)=\mathsf L(f'g')$。因此逐谱点仍有
\[
   r\Gamma(A_y,A_y)=W,\quad
   r\Gamma(H_y,H_y)+r|\Gamma(H_y,A_y)|+W\le C m .
\]
在真空上均取零。取 $B_y=A_y\chi(m/L)$，$\chi$ 如密度稿在 $[0,1]$ 为一、在 $[2,\infty)$ 为零，$0\le\chi\le1$。局部链式和实极化仍可用。严格地先取递增的正紧 $b$ 带，全部乘子有界，再撤带。因 $|A_y|+|B_y|\le C b$，$x$ 属于所有平移能量图，且对固定 $r,L$ 平方场只涉及 $b$ 的固定阶增长，图范数由同一极化控制。具体地
\[
   \|K B_y x\|^2
     =\Re\langle K^2 x,B_y^2 x\rangle
                     +\mathbb E_x\Gamma(B_y,B_y)
\]
在每个带上成立，由 $b$ 约化 $K$ 及各读数可按谱段求和。对 $A_y$ 及交叉配对同理。故无需将 $x$ 在任一固定端截断后再索取定量常数。

## 低密度的能量估计

给 $R\ge1$，置 $S=R r^{-3/2}$。由[平移一致小量](translate.md)，在 $T/2\le s\le T$ 上有 $\epsilon_x(T)\to0$ 使
\[
 \begin{aligned}
     \|\mathbf1_{\{K>S\}}K A_y x\|
          &\le\epsilon_x(T)R^{-2/3}r^{-1/2},\\
     \|\mathbf1_{\{K\le S\}}K^2 A_y x\|
          &\le\epsilon_x(T)R^{1/3}r^{-2} .
 \end{aligned}                                                       \tag{5}
\]
确实 $A_y$ 的剖面在位置变量的二阶导数二次范数为 $C r^{-3/2}$。按单位片分割后范数之和仍至多同阶，由 Gaussian 尾控制。对 $K$ 的二幂壳 $d\ge1$，上盖系数为 $o_{d\to\infty}(1)d^{-5/3}r^{-3/2}$。在高、低带分别乘 $d,d^2$ 后求平方和，低端 $K\le1$ 用 $\|b x\|$。因 $S\ge e^{3T/4}$，有限低壳及 $K\le1$ 对第二式归一后也一致趋零，得 (5)。

按[密度稿的交叉配对](../segment/density.md#用壳估计控制低密度部分的采样)，
\[
 \begin{aligned}
   r\Gamma(A_y,B_y)&\ge
            \mathbf1_{\{m\le L\}}W-C|q|\mathbf1_{\{L\le m\le2L\}},\\
   r\int\omega\|K B_y x\|^2dy
            &\le 2 X_s(2L)+ C L^{-1}Y_s(L)+C_x r .
 \end{aligned}
\]
第一行的误差在 $\mathbb E_x\int\omega\,dy$ 中直接以 $C_x\sqrt{Y_s(L)}$ 控制，使用 $\omega$ 的可积性。取实极化并乘 $r\omega$，含 $K^2x$ 项至多 $C_x r$，低谱段用 $\mathbb E_x\int\omega B_y^2dy\le r^2Y_s(L)$，高谱段用第二行。按 (4) 取平均即得
\[
 \begin{aligned}
 \overline X_T(L)
   &\le C_x\epsilon_x(T)
          \left(R^{1/3}\sqrt{\overline Y_T(L)}
          +R^{-2/3}
             \sqrt{\overline X_T(2L)+L^{-1}\overline Y_T(L)+e^{-T/2}}\right)\\
   &\hspace{2em}+C_x\left(\sqrt{\overline Y_T(L)}+e^{-T/2}\right).
 \end{aligned}                                                       \tag{6}
\]
以下各上盖对 $T^{-N}\le L$ 一致。取 $R=(T/L^2)^{3/10}$ 于 $L\le\sqrt T$，
\[
                  D_T=\sup_{L\ge T^{-N}}
                        (T/L^2)^{2/5}\overline X_T(L).
\]
为避免大 $L$ 端，亦可把 $D_T$ 的上确界限制在 $L\le\sqrt T$。当 $L>\sqrt T$ 时用 $\int W=C b$ 得归一统一有界。对 $L\le\sqrt T$，有
\[
 \begin{split}
   (T/L^2)^{2/5}\sqrt{\overline Y_T(L)}
     &\le C_x T^{-1/10}\min(L^{1/5},L^{-3/10}),\\
   (T/L^2)^{2/5} L^{-1}\overline Y_T(L)
     &\le C_x T^{-3/5}.
 \end{split}
\]
因此先从 (6) 得 $D_T\le C_x(1+\sqrt{D_T+1})$，再得 $L\le\sqrt T$ 的贡献趋零。对 $\sqrt T<L\le T$ 改取 $R=(T/L)^{3/10}$，用 $\overline Y_T(L)\le C_x L/T$。与前段同算，先对 $L\ge1$ 求 $(T/L)^{2/5}\overline X_T(L)$ 的上确界，得到统一有界，$L>T$ 处只需 $\int W=C b$。故 $L>\sqrt T$ 对 $D_T$ 至多贡献 $C_x T^{-1/5}$。综上
\[
                             D_T\longrightarrow0 .                 \tag{7}
\]
若仅有 (5) 的有界系数，对应结论是 $D_T\le C_x$。

## 换成实际区间

仍用密度稿中的网格 $I_i=[ir,(i+1)r)$，$p_i=\mathsf L(I_i)$，取
\[
         F_s(L)=\mathbb E_x\sum_i\omega(ir)\min(p_i,Lr) .
\]
则
\[
           \sup_{L\ge T^{-N}}(T/L^2)^{2/5}\overline F_T(L)
                                      \le C D_T .                    \tag{8}
\]
确实密度稿 (6) 及随后一段的格上比较逐点适用于任意有限正测度，未用总质量一。该处 $G_s(L)$ 只取 $p_i\le Lr$ 格的质量。对 $G_s(L)$，用 $X_s(CL)$ 和各个
$(1+j^2)t_j^{-1}F_s(t_j L)$，$t_j=c_0 C e^{c_1j^2}\ge1$。再作 $2^k L$ 的拆分，系数至多 $2^{1-k}$。本次 $L$ 幂为 $4/5<1$，故两处卷积仍可和。右侧中含 (8) 左端上确界的一项至多乘 $C' C^{-1/5}$，取固定大 $C$ 吸收。这里 $L$ 只会被放大，因此没有低于 $T^{-N}$ 的额外代价。固定 $T$ 时上确界有限由 $\mathbb E_x b<\infty$ 保证。

任意更细的步长 $0<r\le e^{-T}$，对应的 $F_{-\log r}(L)$ 至多是 (8) 中同 $L$ 的平均值的固定倍。将细格在所交粗格内逐片计入，每份粗格的总贡献至多取其质量、三倍 $L$ 乘粗格长二者较小值，交叠的权一致可比。这一证明同时允许格网平移。任一半径 $r$ 的区间只需相邻固定格数，故
\[
   \int\omega(y)\mathbb E_x
     \min\!\left(1,\frac{\mathsf L([y-r,y+r])}{Lr}\right)dy
                      \le C D_T\, T^{-2/5}L^{-1/5}.                 \tag{9}
\]
把 $\min(1,\mathsf L([-r,r])/(Lr))$ 的平方根记为 $D_{r,L}$。左边去掉权的被积函数是 $\|D_{r,L}e^{\pm iyk}x\|^2$，符号按横移约定取。其向量对 $y$ 的一阶导数由同一式换 $kx$ 读取。$kx$ 仍在所用测试族中。取 $c_0=c$，在 $[c-1,c+1]$ 用向量值一维 Sobolev，上式和导数的平方积分共同给出 (1)。

## 回到原切线

取 $T=\log(P/L_0)$，$L_0\ge1$ 足够大使 $h$ 支在 $[-L_0,L_0]$，取 $r=L_0/P$，$L=T^{-2}$。由 $|e^{iu}-1|^2\le4\min(1,|u|)$ 与 (1)，$|s|\le C P(\log P)^2$ 时所求平方误差为 $o_x(1)$，这里先在有限窗中用固定位置中心。由于涉及的谱乘子一致有界，该趋零性由 Hilbert 稠密性扩张到同一扇区的每个固定向量。若只使用有界版壳估计，仍可用 $|s|=o(P(\log P)^2)$，相应地取 $L\ge T^{-2}$、$LT^2\to\infty$。

现在把指定切线 $X$ 的向量 $v$ 作为整个中心窗的同一截面，按单位换元搬运到 $X_t$。逐标签的真实位置为原位置乘 $e^{-t}$，$\mathsf L_{X_t}(e^{-t}E)$ 对应于 $e^t\mathsf L_X(E)$。故 $r$ 可同时上盖所有 $e^{-t}r$。原切线的中心零用有限窗相同中心处的 (1) 即给 (2) 在 $c=0$ 的结论。任意有界的 $c$ 区间用原切线上的横移向量和 Hilbert 紧性即可。

若沿一列 $P_j\to\infty$ 有 $|c_j|\to\infty$，则所需中心是 $c_j(t)=e^{-t}c_j$。应用[变标签稿 (1) 及末段](label.md#只需一种变中心)，在这样的中心处 (1) 仍给相同的趋零。该稿只依赖本页到 (9) 为止的论证。用同一有界谱乘子及稠密性传到固定截面即可。这里没有把中心位置的上确界移入 $t$ 的积分。因此任意实中心序列均可用，证 (2)。

$H_g$ 若乘额外固定常数，只使上述区间上盖多乘固定倍。代回薄剖面稿与联合律稿，即证 (3) 的用法。没有得到 $P^{1+\epsilon}$ 倍率下的同类结论。
