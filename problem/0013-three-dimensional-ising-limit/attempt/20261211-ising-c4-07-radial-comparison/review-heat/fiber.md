# 一张记录上的法向梯度张成全部位置函数

采用[局部质量](mass.md)的输入和记号。固定任意实际切线，$M=M^H$，$\mu(d\xi,dy)=\pi_X(d\xi)M_\xi(dy)$，这里 $\pi_X$ 为面记录概率，$E M(P)<\infty$。在 $L^2(\pi_X)$ 中把 $D u_F=b_F$ 闭合到 $\operatorname{Dom} A^{1/2}$，值域取在 $L^2(\mu)$。确实由[随机测度 (2)](../../20261211-ising-c4-05/energy/measure.md)及[单梯度 (1)](../../20261211-ising-c4-05/energy/rank.md)有 $\|D u_F\|^2=\|A^{1/2}u_F\|^2$。正时间有界连续紧支面柱的预测是型核，先在固定正时间后按二次范数逼近起点，再送时间降到零。

**结论。** 几乎每张面记录 $\xi$ 上，所有正有理二幂小尺度 $t=2^{-n}$、有理水平位置 $x$ 的固定形状磁窗 $A_t^x$ 的梯度 $b_{A_t^x}$，在 $L^2(M_\xi)$ 中线性张成稠密。因此

$$
     \boxed{\quad
     \operatorname{span}\{a(\xi)D u_F(y)\}
                      \text{ 在 } L^2(\mu)\text{ 中稠密}.\quad}    \tag{1}
$$

$a$ 和 $u_F$ 在此可都只取正时间后有界连续紧支面柱的预测。此处允许乘上面函数，未断言闭梯度本身满射。

## 单个正窗的核界

置 $w_t(x)=\Gamma_\xi(A_t^x,H)>0$。对 $x$ 在任意固定紧集，$t$ 充分小，固定 $p>1$ 为可用的严格壁臂幂。几乎必然，对上述可数窗及所有 $y$ 同时有

$$
 \begin{aligned}
      c&\le w_t(x)b_{A_t^x}(y) && (|y-x|\le 2t),\\
      0&\le w_t(x)b_{A_t^x}(y)
         \le C\left(\frac{t}{t+(|x-y|\wedge1)}\right)^{2p} &&
                                          (y\in P).                \tag{2}
 \end{aligned}
$$

用最大范数。先把 $b_{A_t^x}(y)$ 写为 $\Gamma_\xi(A_l^y,A_t^x)/w_l(y)$ 的 $l\downarrow0$ 极限，各个固定正尺度的比较在原格进行。若 $d=|x-y|\le K t$，$K$ 是足够大的固定数，用[强入口首档](../shell/entrance.md)的清洁 Harnack 和两段比较。具体取高度 $S$ 为小于 $H$ 最低高度的固定小倍，$U=b_y(l,c_0 t)$ 为 $y$ 端的两轴点归一协方差，$V=b_x(K't,S)$ 为共同外段，$c_0$ 小、$K'\gg K$ 固定。则

$$
      w_t(x)\asymp V,\qquad
      w_l(y)\asymp U V,\qquad
      \Gamma_\xi(A_l^y,A_t^x)\asymp U .
$$

最后一式由 $A_t^x$ 的各个正磁站在高度 $\asymp t$，可沿固定步数清洁链移到 $y$ 正上方得到。若 $K t<d\ll S$，按[两点核 (4)](../../20261211-ising-c4-05/energy/kernel.md)改取 $U=b_y(l,c_0d)$，$U'=b_x(t,c_0d)$，$V=b_x(K'd,S)$。此时上述三量分别与 $U'V,UV,UU'$ 可比。因此乘积至多 $C(U')^2\le C(t/d)^{2p}$。当 $d$ 在固定的正紧区间，同一证明用两个固定小半盒，外段 $V$ 改为一即可。

还须处理 $y$ 任意远。固定 $x$ 处的小半盒尺度 $s_0$，以 $x$ 为心另取尺度 $s=c d$ 的半盒和以 $y$ 为心的同尺度半盒，二者分离。按[两段比较 (7)–(10)](../../20261211-ising-c4-05/second.md)、[全记录相对影响 (1)](../../20261211-ising-c4-05/oscillation.md)和[全局比较](../shell/form.md)，记 $U=b_y(l,c_0s)$，$V=b_x(s_0,c_0s)$，有

$$
       w_l(y)\gtrsim UV,\qquad
       \Gamma_\xi(A_l^y,A_t^x)\lesssim U b_x(t,c_0 s)
                       \lesssim U\, b_x(t,s_0) V .
$$

第一式将 $H$ 的高度和位置按固定清洁链换至 $x$ 上方固定尺度，第二式将两端分别投到相离的侧顶面并用振幅上盖。$b_x(t,s_0)$ 与 $w_t(x)$ 都至多 $C t^p$。这给所需的远界。每处的中间轴点只用于原格估计，最终 (2) 已将它们消去。先传递可数位置和正尺度，再由各个 $b$ 的位置连续性得到对所有 $y$ 的版本。特别，未用面积零集代表随机测度零集。

## 适合微分的半径

固定满足 (2) 的面记录。若 $v\in L^2(M)$ 正交于全部上述梯度，取 $v$ 的一个 $M$ 微分点 $z$。以下条件对 $M$ 几乎处处的 $z$ 成立。对任一 $2<\beta<2p$，有

$$
           2^{n\beta}M(B_{2^{-n}}(z))\to\infty .
$$

例如在固定紧片覆盖半宽 $2^{-n}$ 球以更小网格。质量小于 $2^{-n(2+\beta)/2}$ 的网格总质量按 $n$ 可和。也可用随机测度稿 (3) 的更强维数界。因此存在趋零的二幂半径 $t$，使 $t^{-\beta}M(B_t(z))$ 为截至该项的最大值。这些半径满足

$$
        M(B_r(z))\le 2^\beta (r/t)^\beta M(B_t(z))
                                     \qquad(t\le r\le1).
$$

取距 $z$ 不超过 $t/4$ 的有理 $x$，写 $K_t(y)=w_t(x)b_{A_t^x}(y)$。由 (2)，$\int K_t\,dM\ge c M(B_t(z))$。给定 $\epsilon>0$，取 $\delta>0$ 充分小，使 $r\le 2\delta$ 时球上 $|v-v(z)|$ 的均值小于 $\epsilon$。对 $B_\delta(z)$ 内按 $t,2t,4t,\ldots$ 分环，由 (2) 得

$$
   \int_{B_\delta(z)} K_t|v-v(z)|\,dM
       \le C\epsilon M(B_t(z))\sum_{j\ge0} 2^{j(\beta-2p)} .
$$

其外积分至多 $C_\delta t^{2p}\int|v-v(z)|\,dM=o(M(B_t(z)))$。所以 $\int K_t v\,dM/\int K_t\,dM\to v(z)$。所有分子为零，故 $v=0$。这证明逐记录稠密性。

## 联合空间

若 $v\in L^2(\mu)$ 正交于 (1) 给出的乘积，则固定 $a$ 后，由型核稠密性，可把 $u_F$ 换成任一上述磁窗的预测。再用同上界的正时间面柱预测按概率逼近任意有界面函数。由于 $\int |v\, b_{A_t^x}|\,dM$ 在面概率下一次可积，故

$$
          \int v(\xi,y)b_{A_t^x}(y)\,M_\xi(dy)=0
                                     \quad\text{几乎必然}.
$$

在可数窗上同时成立，逐记录结果即给 $v=0$。证毕。
