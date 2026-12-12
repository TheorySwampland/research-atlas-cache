# 周期格柱主磁能级对截面尺寸的解析控制

把两边长为 $b,c$ 的周期横截面沿无限纵向传递。对称传递矩阵 $W_{b,c}$ 使用未归一自旋和，最大本征值为 $\Lambda_1$，第二本征值为 $\Lambda_2$。记单位 Perron 向量为 $u$，第二单位向量为 $v$。由[单调响应谱隙](gap.md)，第二本征值单独分离，$v$ 翻号奇且平移不变，可选符号使 $v/u$ 递增。令 $S_x$ 为层位点 $x$ 的自旋乘法，$p_\infty$ 为每站对数配分。规定 $0<a_0<a_1<\infty$，在 $a_0 n\le b,c\le a_1 n$ 定义三个无量纲量
$$
 \begin{aligned}
 L_n(b,c)&=n(\log \Lambda_1-bc p_\infty),\\
 E_n(b,c)&=n\log(\Lambda_1/\Lambda_2),\\
 A_n(b,c)&=|\langle u,S_x v\rangle|^2/q(n).
 \end{aligned}                                                       \tag{1}
$$
最后一个量与 $x$ 无关。采用[传递谱](transfer.md)、[能级分离](gap.md)及[周期过剩压 (1)](../entropy/torus.md)的输入。

**结论。** $L_n$ 一致有界，$E_n,A_n$ 一致有正的上下界。对 (1) 中任一函数 $F_n$，任意固定整数 $c$ 及中心 $b_0$（均在上述范围），存在统一 $\rho,\delta>0$ 和 $C<\infty$，以及在 $|z-b_0/n|<\rho$ 上有界解析的 $f_n(z)$，使
$$
      \sup |f_n|\le C,\qquad
      |F_n(b,c)-f_n(b/n)|\le Ce^{-\delta n}
                             \quad(|b-b_0|<\rho n/2).               \tag{2}
$$
交换两边同样成立。因此对任意固定 $k\ge1$ 有 $|\Delta_b^k F_n|+|\Delta_c^k F_n|\le C_k n^{-k}$，紧长宽比范围内的所有伸缩子列极限关于两条正实边长联合实解析。这里 $n$ 只是规范，估计中的差分保持 $n$ 不变。这些结论还没有使所有伸缩子列相同。

## 比例常数与两个配分

$L_n$ 的上界由[周期过剩压](../entropy/torus.md)先把纵向拉长再除以长度得到，亦有非负性。$E_n$ 的界即[谱隙 (2)](gap.md)。记 $\phi=v/u$ 并取 $g_n=\sqrt{q(n)}$，$\pi=u^2$ 逐项取值。若横截面长宽比在固定范围，可先用最短边作为[谱隙稿](gap.md)的尺度，以下为方便直接把该稿的传递步数常数及截面比例常数作固定调整，使用同一 $n$。设 $M=\sum_x\sigma_x/(bc g_n)$，则 $\|M\|_{L^2(\pi)}\le C$ 由[横向片二矩](transfer.md)及固定数目覆盖得出。按该稿的 $B$ 泛函，
$$
 B(\phi)=(\Lambda_2/\Lambda_1)^{3n}
              \langle \phi,M\rangle_\pi
         =(\Lambda_2/\Lambda_1)^{3n}\langle u,S_x v\rangle/g_n.
$$
它至多为常数。由[平滑上界 (8)](gap.md)，$\|P^{2n}\phi\|_\infty\le C B(\phi)$，左边至少为 $(\Lambda_2/\Lambda_1)^{2n}\|\phi\|_2\ge c$。得到 $A_n\asymp1$。

对整数 $t\ge1$，令 $Z_t$ 为 $b\times c\times tn$ 周期配分乘 $e^{-bctn p_\infty}$，$Z_t^-$ 为在纵向一张接缝上反转所有跨缝键的相应值，$Y_t=(Z_t-Z_t^-)/2$。若 $\mathcal F$ 是层全体自旋翻号，则 $Z_t^-$ 使用 $\operatorname{Tr}(W_{b,c}^{tn}\mathcal F)$，所以 $Y_t$ 恰好取奇子空间的迹。由[热迹上界](transfer.md)和[谱隙](gap.md)，一致地有
$$
         Z_t=e^{tL_n}(1+O(e^{-\gamma t})),\qquad
         Y_t=e^{t(L_n-E_n)}(1+O(e^{-\gamma t}))                    \tag{3}
$$
其中 $\gamma>0$ 与 $b,c,n$ 无关。例如奇迹中先取 $n$ 步用于有界迹，剩余步数以 $\Lambda_3/\Lambda_2$ 的幂支付，$\Lambda_3$ 是第三本征值。

固定 $n,c,t$，把 $b$ 作为传递长度。即使有纵向反接缝，此时负键都在同一层内，对称矩阵仍由正对角矩阵两侧夹住正定的跨层张量积，仍严格正定。故两种配分均可按正本征值的 $n z$ 次幂作解析延拓，体积项也按 $b=nz$ 替换。对 $\operatorname{Re}z$ 在略大固定比例区间内，
$$
                         |Z_t(z)|+|Y_t(z)|\le e^{C t}.              \tag{4}
$$
确实，复幂的模至多为同一实部的正幂项。实部不是整数时，按相邻整数长度作对数凸插值。在整数网格点 $0<Z_t^-\le Z_t$，可直接用纵向迹中翻号算子模为一。再用[周期过剩压 (1)](../entropy/torus.md)，最短边至少为常数倍的 $n$。

## 把网格上的指数小量传到复邻域

以下一元插值只用一次，记录常数顺序。设 $H_t(z)$ 在以实点 $z_0$ 为心、半径 $R$ 的复圆盘中解析，模至多 $e^{C t}$。设 $z_0$ 附近固定实区间的全部 $1/n$ 网格点上 $|H_t|\le e^{-\gamma t}$。则存在 $\rho,\delta,\epsilon>0$，只依赖这些固定数据，使充分大 $t$ 及 $t\le\epsilon n$ 时
$$
                 \sup_{|z-z_0|\le\rho}|H_t(z)|\le e^{-\delta t}.    \tag{5}
$$
取 $j=\lfloor\alpha t\rfloor$，其中 $\alpha>0$ 稍后固定。在 $[z_0-\rho,z_0+\rho]$ 内取 $j+1$ 个近等距网格点，间距至少 $\rho/j$。这只须在 $\alpha,\rho$ 固定后取 $\epsilon$ 小。对 $|z-z_0|\le\rho$，Lagrange 插值系数绝对值之和至多为
$$
            \sum_{l=0}^j\frac{(2j)^j}{l!(j-l)!}\le (4e)^j .
$$
在半径 $R/2$ 的圆周上用 Cauchy 插值余项，误差至多 $C'e^{Ct}(C'\rho/R)^{j+1}$。先选 $\alpha$ 小以保留网格值的指数下降，再选 $\rho$ 小使余项也指数下降，最后取 $\epsilon$，得 (5)。

## 主指数的解析恢复

同时处理 $Z_t,Y_t$，记二者之一为 $H_t$，对应指数为 $\phi_n=L_n$ 或 $L_n-E_n$。固定 $b_0,c$，令 $z_0=b_0/n$、$\phi_0=\phi_n(b_0,c)$。由 (3)、(4)，$\phi_n$ 在此网格族上一致等度连续到任意预定的固定精度。具体地，先选足够大的固定 $t_0$，则 $(\log H_{t_0})/t_0$ 在整数点逼近 $\phi_n$，误差小于该精度的四分之一。$H_{t_0}$ 在实网格点的值一致离零，导数一致有界，故在足够近的两点上述对数相差至多该精度的一半。特别在固定实邻域内，可使 $|\phi_n-\phi_0|\le\gamma/10$。

置 $B_t(z)=H_t(z)e^{-t\phi_0}$。由 (3)，$B_{2t}-B_t^2$ 在这段实网格上至多为 $C e^{-4\gamma t/5}$。由 (4)、(5)，在固定复圆盘上，
$$
                   |B_{2t}-B_t^2|\le e^{-\delta t}
                         \qquad(t_*\le t\le\epsilon n).             \tag{6}
$$
取大固定整数 $t_*$，必要时缩小圆盘，使 $|B_{t_*}-1|\le1/2$，因为中心点有 (3) 且固定 $t_*$ 的导数一致有界。只用 $t=2^j t_*$。从此处的对数分支开始，若 $f_t=\log B_t/t$ 且 $|f_t|\le\delta/4$，则 $|(B_{2t}-B_t^2)/B_t^2|\le e^{-\delta t/2}$，可以取
$$
 f_{2t}=f_t+\frac1{2t}\log\left(1+\frac{B_{2t}-B_t^2}{B_t^2}\right).
$$
上述限制由大 $t_*$ 和几何尾归纳保持。各实网格点上的对数就是实对数。取不超过 $\epsilon n$ 的最大上述 $t$，则 $\phi_0+f_t$ 在网格上与 $\phi_n$ 相差至多 $C e^{-\delta' n}$，由 (3)。这就证明 $L_n,E_n$ 的 (2)。

## 首磁振幅

取固定小 $\theta>0$，在 $b\times c\times 2tn$ 周期盒的两点插入自旋。纵向间距 $tn$，两条横向的位移均为 $\lfloor\theta n\rfloor$，两条边长均大于 $4\theta n$。令
$$
                J_t=Z_{2t}\,\frac{\langle\sigma_x\sigma_y\rangle_{\rm per}}
                                        {2q(n)}.
$$
横向的位移使得在任一横向转移时，插入间有正比例的无插入带。因而 (4) 同样适用于 $J_t$。为核对这一点，在 $b$ 方向转移，横截面为 $c\times 2tn$。用[夹层估计 (1)](analytic.md)于两枚插入，各自两侧取 $s=\lfloor\theta n/8\rfloor$ 步，支付 $C q(n)$。只须局部完整盒，允许截面长宽比随 $t$ 增大。在其余幂中再保留 $s$ 步取迹范数，由[任意截面热迹 (4a)](transfer.md)至多为 $\exp(Ct)$。实部仍有余量时，其它复幂按归一化压缩控制。Perron 因子与体积扣除项的积至多为 $\exp(Ct)$，由相同横截面和邻近整数实长度的周期过剩压上盖得到。这样在 $z_0$ 的固定复邻域内，$|J_t|\le e^{C t}$。

从纵向读插入时，$S_x,S_y$ 交换翻号奇偶。两种主项分别在两段之间传递 $u,v$ 与 $v,u$，由二者横向平移不变及 (1)，给
$$
              J_t=e^{t(2L_n-E_n)}
                        [A_n+O(e^{-\gamma' t})].                   \tag{7}
$$
误差也有 $q(n)$ 的归一。事实上用归一矩阵 $T=W_{b,c}/\Lambda_1$，先在两个 $S$ 两边各截 $s$ 步。余下两段各有 $tn-2s$ 步。若一个谱项未取本奇偶部门最大本征值，保留 $n$ 步的有界迹后，其余步数由[能级分离](gap.md)相对于主项再给 $C e^{-\gamma' t}$。两个夹层算子范数积至多为 $C q(n)$，被截去的 $O(n)$ 步对主指数只花固定常数。配合迹范数即可。

取前节得到的解析插值 $\widetilde L_n,\widetilde E_n$，令 $D_t(z)=J_t(z)e^{-t(2\widetilde L_n(z)-\widetilde E_n(z))}$。由 (7)，$t\le\epsilon' n$ 时实网格上 $D_t=A_n+O(e^{-\delta'' t})$，并且复邻域内 $|D_t|\le e^{C't}$。因此对 $D_{2t}-D_t$ 用 (5)，得更小固定复邻域中模至多为 $e^{-\delta''' t}$，对 $t\le\epsilon''n$。从大固定整数开始按二倍步数直接相加，无须再取对数。最后 $t\asymp n$ 给 $A_n$ 的 (2)。

各阶离散差分由 Cauchy 估计得到。以两个坐标分别应用 (2)，再作[联合实解析论证](analytic.md)，即得上述子列极限的性质。特别地，格宽每改变一格时，$n$ 倍谱隙和归一磁振幅的变化都是 $O(1/n)$。于全部尺度求和时该阶数仍无法排除对数尺度上的漂移。
