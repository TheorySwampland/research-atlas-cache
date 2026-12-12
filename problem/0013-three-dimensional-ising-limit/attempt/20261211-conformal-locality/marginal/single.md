# 零质量单簇的纵标记降频

Lacia。采用[纵标签截面 (1)–(3)](section.md)、[磁点共轭 (1)](../shellflux/point.md)及其中的候选输入。这里单簇的位置在内部质心。无需零旋转控制输入 $w$，也无须对近同点事件选择具有对数衰减的子列。

## 结论

令 $X_j$ 为实际切线列。$w_j$ 在一份共同物理能带中，纵向 $b\in[b_0,B]$，$b_0>0$，范数至多一。写 $\mu$ 为内部位置概率，$Y=i\partial_k$ 用适配 $b$ 的标架。对于每个 $r>0$ 假设
$$
 \|\mathbf1_{\{M>r\}}w_j\|\to0,\qquad
                \|\mu(\mathbf1_{\{|x|>r\}})w_j\|\to0 .             \tag{1}
$$
外变量与内部可以纠缠。第二式由 $\Lambda$ 集中在零推出，因为 $\Lambda^2=\mu(x^2)$。

对[截面稿](section.md)的严格降 $b$ 测试 $T_y=\int\ell(v)\Phi(0,v,y)\,dv$，取一份固定紧段内的 $y$。令 $\eta_j(s)$ 及 $N\eta_j(s)$ 在共同有界物理能带，$b\ge c>0$，且两份 $L^2_s$ 范数之和至多一。则任意 $\epsilon_j>0$ 和固定 Schwartz 核 $\rho$ 满足
$$
 \boxed{\qquad
       \int\langle\eta_j(s),T_y\rho_{\epsilon_j}(s-b)w_j\rangle\,ds
                    \longrightarrow0 .
       \qquad}                                                      \tag{2}
$$
对 $y$ 一致，对 $\ell$ 只用固定的转移带及一次带权积分上盖。法向测试另乘固定有界平移时由两槽同移得到，须在平移后的 $w_j$ 上仍有 (1)。在 (1) 的质量零情形此项自动成立。确实物理法向平移在第二槽与 $\exp(iu k^2/(2b))$ 的差趋零，后一乘子与内部 $\mu$ 强对易。

## 移到第二槽的窄窗

先同时平移横坐标，取 $y=0$。两槽中只有 $\eta_j$ 的 $N$ 图多付 $|y|a$，仍有共同上盖。取 $0\le\chi\le1$ 光滑紧支，原点邻域为一。令 $\chi_d(z)=\chi(z/d)$，$0<d\le1$，$H_d=b\mu(\chi_d(Y+x))$。在输入纵带上取实光滑紧支 $\zeta$，于 $[\gamma,B]$ 为一，在 $(-\infty,\gamma/2]$ 为零，$\gamma$ 是严格降频间隔。由磁点共轭，(2) 的积分中可在 $w_j$ 前**精确**插入 $\zeta(H_d)$。理由是 $H_d$ 转移与 $b$ 转移相同，输出的 $H_d$ 非负。两槽先用平滑间隔谱窗，按 $e^{itH_d}$ 的半阶图界及 Fourier 积分换槽即可。$\rho_{\epsilon_j}(s-b)$ 与上述乘子强对易。

写
$$
       \bar w_j=\mathbf1_{\{M\le1\}}w_j,\qquad
       f_d(b,Y)=\zeta(b\chi_d(Y)).
$$
对固定的 $d$，有
$$
   \big\|(1+a)^t\big(\zeta(H_d)w_j-f_d(b,Y)\bar w_j\big)\big\|\to0
                                \qquad(0\le t<1/2).                \tag{3}
$$
在普通范数，$w_j-\bar w_j\to0$。又对任意 $r>0$，有乘子上盖
$$
 |\zeta(H_d)-f_d(b,Y)|
       \le C_B\big(r/d+\mu(\mathbf1_{\{|x|>r\}})\big).
$$
先送 $j$ 再送 $r$ 证明所需收敛。$\zeta(H_d)$ 在 $\sqrt{1+a}$ 图上的共同有界性由剖面共轭保图与 Fourier 反演给出，常数允许依赖 $d$。$f_d(b,Y)$ 与 $M$ 交换，和 $k$ 的交换子有界，$b$ 离零。因此两个序列的半阶图均有共同上盖，插值即得 (3)。

选 $\beta/2<t<1/2$，由[截面稿 (2)](section.md#截面估计)可把 (2) 内的输入直接换为
$$
                          v_j=f_d(b,Y)\bar w_j
$$
而在固定 $d$ 后支付 $o(1)$。这里关键是误差上盖对 $\epsilon_j$ 一致。新输入有 $M\le1$，且对任一固定整数 $m\ge0$，
$$
           \|v_j\|\le C\sqrt d,\qquad
           \|\mathbf1_{\{K\le |k|\le2K\}}v_j\|
                     \le C_m\sqrt d\,(1+dK)^{-m}.                  \tag{4}
$$
确实 $\bar w_j$ 的 $k$ 频带固定，转换到 $Y$ 后的各固定阶导数都有 $L^\infty_Y$ 上盖，值取在其余变量的二次空间中。$f_d$ 支于 $|Y|\le C d$，第 $m$ 阶导数至多 $C_m d^{-m}$。用 Plancherel 即证。

## 高横频的严格类空转移

在第二槽取任意 $v$，$M\le1$，$b\in[b_0,B]$，$K\le |k|\le2K$。对充分大的 $K$，有
$$
   \boxed{\quad
       \left|\int\langle\eta_j(s),T_0\rho_{\epsilon_j}(s-b)v\rangle ds\right|
                     \le C K^{\beta-1/2}\|v\| .
         \quad}                                                     \tag{5}
$$
若只在两个能带间用磁点范数，会多付 $K^{1/2}$。

用 $p=(a,b,k)$ 标第二槽动量，$p'=(a',b',k')$ 标第一槽。$a$ 可限在 $[c_1K^2,C_1K^2]$，其中 $c_1,C_1$ 固定。稍放宽 $k$ 段、纵带和第一槽能带，保持 $b'\ge c/2$，则
$$
     (p-p')^2
       = M^2+(p')^2-2ab'-2ba'+2kk'
                         \le -c_2 K^2 .
$$
故在单位 $(a/K^2,b,k/K)$ 下两个方向的转移均在共同紧类空集。对 $T_0^*$ 使用 02 [单槽磁探测器 (3)](../../20261211-ising-c4-02-entropy/infinite/section.md#适用于磁腿的单槽探测器)，在该集取恒一的固定 Gevrey 转移窗，$\ell$ 另作纵平移叠加。此时算子输入是 $\eta_j$，其空间动量片面积至多 $C/K$。于是以 $\Pi$ 表第二槽略放宽的上述截断，有
$$
   \|\Pi T_0^*\eta_j\|+K\|\Pi\partial_k(T_0^*\eta_j)\|
                                \le C K^{\beta-1/2}                 \tag{6}
$$
在含 $s$ 的二次范数中。导数按适配 $a$ 的标架，在投影前求。$N$ 代价来自 $N\eta_j$ 和 $v\partial_y$，后者在此式将 $v$ 理解为纵坐标。横动量差至多 $C K$，而 $K/a\le C/K$，故同一估算有效。无需给第二槽的内部质量取密度。

对每个 $a,M$ 及重数标签，在任一指定 $b$ 截面，正负两支 $k$ 上的 Jacobian 至多 $C K$。用宽度 $c_3 K$ 的一维 Sobolev 估计点值，其平方代价为 $C/K$ 乘以函数平方积分及 $K^2$ 倍的导数平方积分。取 $c_3>0$ 足够小，邻域包含在 $\Pi$ 中。按[截面稿 (3)](section.md#窗宽的选择)对 $b=s-\epsilon_j z$ 积分，两系数相消，由 (6) 和 Cauchy 得 (5)。

对 (4) 的 $v_j$，有界横频的部分也在共同有界物理能带，用截面稿 (2) 即花费 $C\sqrt d$。大横频用 (5)，全部上盖为
$$
      C\sqrt d\left(1+
        \sum_{K\ge K_0\ {\rm 二幂}} K^{\beta-1/2}(1+dK)^{-2}\right)
                               \le C d^{1-\beta}.
$$
先送 $j\to\infty$，再送 $d\downarrow0$，证 (2)。

**边界。** 只需 $w_j$ 在 $\sqrt{1+a}$ 图一致有界，且由共同带的截断在略低于半阶的图中逼近。具体先截 $a$，可按 $M$ 及 $k$ 分开实施，截断 $M$ 用 (1)，截断 $k$ 与内部概率对易，再用截面稿 (2) 恢复。若只知单簇但质量不趋零，则 (3) 的 $\bar w_j$ 要另作质量穷尽。若质心漂在簇外，不能按原式写 $f_d(b,Y)$。此稿也不含 $b'=0$ 的耗尽端，尚未证明带标签的响应进入普通角共同旁观扇区。
