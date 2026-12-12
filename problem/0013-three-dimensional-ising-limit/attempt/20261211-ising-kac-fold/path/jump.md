# 分离端点在薄片中的一次跳跃

接[任意时刻的桥](bridge.md)。用一个在指定紧片之间的有界换站核从半群中拆出恰一次跳跃，再由已知两端质量证明余量消失。只对有限时刻取律。这里的“恰一次”指拆出的核，未禁止其它更小的跳。

## 结论

取非负非零光滑紧支面窗 $f,g$，支撑互隔。用 07 [薄片 (2)][point]的记号
$$
 \begin{aligned}
        d\Lambda &=\pi(d\xi) f(x)g(z) k_\xi(x,z)Q_\xi(dx)Q_\xi(dz),\\
                   Z &=\int d\Lambda>0,\qquad
       \mathbb P_* = Z^{-1}\Lambda,\qquad
             m_T(f,g)/(2T)\longrightarrow Z .
 \end{aligned}
$$
$k$ 是联合闭型的换站核。令 $U$ 在 $(0,1)$ 上均匀，与 $(\xi,x,z)\sim\mathbb P_*$ 独立，置
$$
                  Z_s^*=
               \begin{cases}
                    (\xi,x),&s<U,\\
                    (\xi,z),&s\ge U .
               \end{cases}
$$
$Z_s^*$ 只记有限时刻。对任意固定个数的时刻 $0=s_0\le s_1\le\dots\le s_n=1$，有
$$
 \boxed{\qquad
   \mathbb E_T^{f,g}\prod_i H_i(Z_{s_iT})
     - \mathbb E_{*,U}\prod_i H_i(Z_{s_i}^*)
                               \longrightarrow0 .
 \qquad}                                                           \tag{1}
$$
端点 $H_0,H_n$ 可为任意固定有界 Borel 函数。在内点，$H_i$ 可取 07 [联合型][form]的有界测试代数及常数，或有界的有限个该类测试的连续函数。收敛对时刻一致，允许几枚内点相合或在端点。后者按各自代数值与迹相合来解释。内点的测试不可任取 Borel 函数，因为 $\mu$ 与 $q$ 互奇异。

还有一个保留**完整中间记录条件化**的强结论。对有界 Borel 端点函数 $a$，设
$$
  R_t=\mathbb E_T^{f,g}[a(Z_0)\mid Z_t],\qquad
  p_a(\xi,z)=
     \frac{\int f(x)a(\xi,x)k_\xi(x,z)Q_\xi(dx)}
          {\int f(x)k_\xi(x,z)Q_\xi(dx)} .
$$
$p_a$ 是 $\mathbb P_*$ 下给 $(\xi,z)$ 后的条件平均。对值域上连续的任意实函数 $\Phi$，有
$$
 \boxed{\quad
    \mathbb E_T^{f,g}\Phi(R_{sT})
       =(1-s)\mathbb E_* \Phi(a(\xi,x))
             +s\mathbb E_* \Phi(p_a(\xi,z))+o(1)
                \quad(0\le s\le1) .
 \quad}                                                            \tag{2}
$$
这里要求 $\Phi$ 在端点值域的闭凸包上连续。误差仍对 $s$ 一致。对严格凸的 $\Phi$，两项系数中的前一个期望严格大于后一个，当且仅当 $\mathbb P_*$ 下 $a(\xi,x)$ 不能写为 $(\xi,z)$ 的函数。给定 $\xi$，两端的条件联合律与 $fQ\otimes gQ$ 等价，故取等条件还等价于对相应几乎处处的 $\xi$，$a(\xi,x)$ 在 $fQ_\xi$ 下为常数。这里没有要求该常数对不同记录也相同。

公式 (2) 将 07 [单次跨越 (3)][point]中只读位置的端点标签推广至读整张面的标签。推导要防止 $Z_{sT}$ 的任意细记录隐藏额外端点信息，只用 (1) 的有限测试收敛不能得到这一点。

## 拆出一枚有界跳核

取两个非负光滑紧支函数 $\eta,\zeta$，支撑互隔、分别在 $f,g$ 支撑上为一，且至多一。取含两个支撑的紧片 $D_0$。记
$$
 \begin{aligned}
     c_N(\xi)&={\bf1}_{\{M(D_0)\le N\}},\\
 j_N(\xi,y,w)&=2c_N(\xi)
        [\eta(y)\zeta(w)+\zeta(y)\eta(w)]k_\xi(y,w),\\
     Jv(\xi,y)&=\int j_N(\xi,y,w)v(\xi,w)\,M_\xi(dw).
 \end{aligned}                                                       \tag{3}
$$
先固定 $N$。在这两个互隔紧片上 $k$ 有确定的上盖和 Hölder 模，故 $J$ 是有界保正自伴算子。写 $S_t^\circ=e^{-t(K+J)}$。将 $\mathfrak h(v,v)+\langle v,Jv\rangle$ 展开，得到减去 $\tfrac12 E\iint j_N|v_y-v_w|^2\,dM\,dM$ 的原型，再加非负乘子 $J1$。所减不超过原有跳项，故保留 Markov 型加有界势的结构。于是 $S_t^\circ$ 保正，且
$$
   0\le S_t^\circ\le S_t,\qquad
      S_t=S_t^\circ+\int_0^t S_u^\circ J S_{t-u}^\circ du
                             +\text{其余保正项} .                  \tag{4}
$$
这里的序指作用于非负函数的序，展开用有界扰动的迭代。$\mathscr V$ 作为型域不变，加充分大的常数后两型范数等价。$S_t^\circ$ 从齐次能量对偶作用到 $\mathscr H$ 用通常的 $\mathscr V^*$ 对偶解释，$t>0$；在 $\mathscr V$ 上强连续至零。由保正迹，(4) 的下盖可配两端 $a q,b q$，$a,b\ge0$ 有界且位置紧支。严格地，可先对每份端点以 $S_\epsilon$ 平滑。$\epsilon\to0$ 时在 $\mathscr V^*$ 收敛，固定正时间的核及每个内点夹的有界乘子给标量收敛。保留的非负积分只用 Fatou。

在[时间表 (1)](bridge.md)的每一段使用 (4)，保留全段合起来恰一次 $J$，其它小段都用 $S^\circ$。把唯一的 $J$ 安排在 $u\in(0,T)$ 即得一份非负测度 $d\mathcal C_{N,T}$，含有 $u$ 以及跳前后同记录的两个位置。无论是否把 $u$ 和这两个位置记下，去掉附加坐标后该测度被 $\mathcal B_T^{f,g}$ 支配。核构造同[桥稿](bridge.md)，$S^\circ$ 的 $\mathscr V$ 连续性足够。带 $u$ 的积分可先用矩形上的有界读数定义，正时间的谱演算给可测性。下盖先对矩形成立，继而对不交矩形的有限和及所生成的资料成立。重复时刻合并。没有先假定存在连续时间样本路径。

## 单端位置积分的强逼近

以下 $\alpha(\xi,y)$ 是任意固定的有界端点系数，允许有号。写
$$
                  v_\ell^{\alpha,f}=S_\ell^\circ(\alpha f q),
             \qquad   v_\ell^{1,f}=v_\ell^f .
$$
对 $D_0$ 上任一确定连续函数 $b$，
$$
 \boxed{\quad
    \int_{D_0} b(y)v_\ell^{\alpha,f}(\xi,y)M_\xi(dy)
           \longrightarrow
       \int_{D_0} b(y)\alpha(\xi,y)f(y)Q_\xi(dy)
                              \quad\text{于 } L^2(\pi).
 \quad}                                                            \tag{5}
$$
允许 $b$ 为确定有界 Borel 函数，使用 07 [强入口 (1)][entry]对确定 Borel 权的一致估计。以下只需连续权和 $D_0$ 内的网格。

先看 $\alpha=1$。有 $0\le v_\ell^f\le B_\ell[f]$。二者的 $\mu$ 一次均值差趋零，因为
$$
 \int (B_\ell[f]-v_\ell^f)d\mu
     =\langle f q,(S_\ell-S_\ell^\circ)1\rangle\longrightarrow0
$$
由两半群在 $\mathscr V$ 强连续及常数一在型域得到。依 07 [强入口 (1)][entry]，$\int_{D_0} B_\ell[f]dM$ 的平方一致可积，因而位置积分后的差在二次空间也趋零。这给 (5) 的首种情形。

再取 $\alpha$ 为有界测试代数元素。用 $f q$ 作左端，$S_\ell^\circ$ 到时刻 $\ell$ 后不加右端权，即以 $\mu$ 积分。其两端的 $\alpha$ 之差平方的积分为
$$
 \int f\left(\alpha^2\mathcal T S_\ell^\circ1
           -2\alpha\mathcal T S_\ell^\circ\alpha
           +\mathcal T S_\ell^\circ(\alpha^2)\right)dq=o(1) .
$$
这里从左向右某一时刻的函数取到 $q$ 上时总用迹。由 Cauchy，
$\int |v_\ell^{\alpha,f}-\alpha v_\ell^f|d\mu=o(1)$；有界性及同一平方一致可积上盖给位置积分后二次误差。$\alpha$ 是位置光滑函数与有界记录乘子的有限和，故 (5) 对它成立。一般有界 $\alpha$ 可在 $L^1(f q)$ 中用统一有界的测试代数逼近，因其生成位置和记录资料。逼近的一次费用至多 $e^{\ell\|V\|_\infty}$ 倍，按同一平方一致可积上盖升级即得 (5)。代数中的统一上界可由有限项一阶光滑截断再作多项式逼近取得。

还有两点后续用到。第一，(5) 对有确定一致上界和确定共同连续模的随机位置权也成立，甚至对一族这样的权可将误差上确界放进 $L^2(\pi)$。取有限网格，对系数用确定界，对网格误差用总质量的二次界即可。第二，在这份单端测度下，任意固定个数的时刻 $\tau_i\in[0,\ell]$ 上的有界测试代数读数都可以用同一端点的值替换，总的一次误差一致趋零。这由刚才的差平方应用到 $\tau_i$，并利用余下时段 $S_{\ell-\tau_i}^\circ1$ 一致有界。若围绕终点位置再按 $M$ 积分，替换的绝对误差在 $L^2(\pi)$ 仍趋零，仍由 $\int_{D_0}B_\ell[f]dM$ 的平方一致可积。插入有限个有界乘子时，取各乘子的绝对上界即可。

## 一次跳跃耗尽质量

对固定跳时 $u$，将 $\mathcal C_{N,T}$ 在该时刻的质量密度写为
$$
 E_\pi\iint j_N(\xi,y,w)\,v_u^f(\xi,y)v_{T-u}^g(\xi,w)
                                      M_\xi(dy)M_\xi(dw).
$$
由 (5) 及两份二次强收敛，它在 $0<u<T$ 一致趋于 $2\int c_N\,d\Lambda$。这里的一致性指 $T\downarrow0$，因为两侧正时间都至多为 $T$。对随机核可用有限网格作一致逼近。$j_N$ 中只有第一种方向在极限上有贡献。特别地
$$
    \lim_{T\downarrow0}\frac{\mathcal B_T^{f,g}[1]
               -\mathcal C_{N,T}[1]}{2T}=\int(1-c_N)\,d\Lambda
                      \longrightarrow0\qquad(N\to\infty).           \tag{6}
$$
有任意固定的两端有界系数时仍可应用 (5)。有限个内点测试分属跳时之前和之后，按单端段落末尾替换成各自端点值。每份二次误差乘另一端的二次上盖为一次小量，故误差对所有时刻也一致。把 $u/T$ 积分到 $(0,1)$，得到 (1) 在 $\mathcal C_{N,T}$ 上的相应版本，极限右侧乘 $c_N$。由 (6) 即得 (1)。有限个有界代数读数的连续函数情形在紧值域上一致逼近即可。

## 跳后没有额外的端点信息

只证明 (1) 会漏掉小尺度记录可被精确观测这一困难。以下允许在 $Z_{sT}$ 乘任意依赖于 $T,s$ 的 Borel 函数 $H$，只要求 $|H|\le1$。设 $t=sT$。在 $\mathcal C_{N,T}$ 中，若 $u>t$，可由左端小时间比较将 $a(Z_0)$ 用有界代数近似 $a_0(Z_t)$ 替换。具体地，固定 $a_0$ 时 $a_0(Z_0)-a_0(Z_t)$ 的绝对均值除以 $2T$ 趋零；$a(Z_0)-a_0(Z_0)$ 的绝对均值除以 $2T$ 的上极限至多 $\int|a-a_0|(\xi,x)d\Lambda$。这两句都来自 (5) 及其最后说明，乘 $H$ 不增加费用。

若 $u<t$，先观察跳后的状态 $(\xi,w)$。对有界代数函数 $p_0$，把 $a(Z_0)$ 换成 $p_0(\xi,w)$，**保留符号后**与 $H(Z_t)$ 的配对绝对值在固定 $u$ 下至多
$$
 E_\pi\int v_{T-u}^g(\xi,w)
    \left|\int j_N(\xi,y,w)
       [v_u^{a,f}(\xi,y)-p_0(\xi,w)v_u^f(\xi,y)]M_\xi(dy)\right|
                                                        M_\xi(dw).
$$
这是在跳后调条件期望，$|H|\le1$。内层对 $w$ 一致的绝对值前误差按 (5) 在二次空间趋零。外层再用 (5)，因内层极限对 $w$ 有共同连续模乘 $Q(D_0)$，后者在二次空间，有限网格的误差仍可按 Cauchy 支付。所得上极限为
$$
                    2\int c_N|p_a-p_0|(\xi,z)\,d\Lambda .
$$
最后用右端小时间比较将 $p_0(\xi,w)$ 换为 $p_0(Z_t)$，此处取绝对差即可。所有上盖对 $s$ 和相应的 $u$ 一致。

取位置截断 $\eta$ 如 (3)，设 $h=\eta a_0+(1-\eta)p_0$。在 $u>t$ 一侧，$\eta(Z_t)$ 可换成一，另一侧可换成零，代价由 (1) 的一次跳跃证明给出。设 $\bar\Lambda=\Lambda/Z$。先由 (6) 撤去一次跳跃限制，$N\to\infty$，再对 $|H|\le1$ 取上确界，就得到
$$
 \limsup_{T\downarrow0}\ \sup_{0\le s\le1}
     \mathbb E_T^{f,g}|R_{sT}-h(Z_{sT})|
   \ \le\ \int |a-a_0|(\xi,x)d\bar\Lambda
                    +\int|p_a-p_0|(\xi,z)d\bar\Lambda .             \tag{7}
$$
在 $s=0,1$ 只用已有的一侧。相应两份边际对 $f q,g q$ 绝对连续，可分别选统一有界的代数逼近使右侧任意小。由 $\Phi$ 的一致连续性、(1) 对 $\Phi(h)$ 的极限及 (7) 即得 (2)。同法也给任意固定时刻表上 $R_{sT}$ 的联合律，在 (1) 的同一随机跳时前取 $a(\xi,x)$，其后取 $p_a(\xi,z)$。

[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[entry]: ../../20261211-ising-c4-07-radial-comparison/shell/entrance.md
[point]: ../../20261211-ising-c4-07-radial-comparison/shell/bridge.md
