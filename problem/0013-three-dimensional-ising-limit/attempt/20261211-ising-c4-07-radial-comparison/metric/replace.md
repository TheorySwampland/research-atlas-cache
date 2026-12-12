# 中间时间上正负两支的交叉配对

接[中间尺度因子化 (1)–(2)](product.md)。仍取 $q=r=0$，且两个横频窗的逆变换具有严格分离的紧支撑，如[角尾稿](angular.md)。$J^\eta\le T,S\le J^{2-\eta}$。$A_\pm,B_\pm$ 分别取正、负时间的光滑窗，尺度依次为 $T,S$，归一时间支撑在不含零的固定紧段上。角方向仍分别为正、负 $x$ 轴。以下仅取伸缩不变概率，另用实际切线的迹谱[线性上盖](../orbit/fiber.md)。

## 结论

固定 $\sigma>0$，设
$$
               TS\le J^2(\log J)^{2-\sigma}\qquad(J\ge3).
$$
则每个 $N$ 均有
$$
 \boxed{\begin{aligned}
     &\langle A_+ B_+\Omega,A_- B_-\Omega\rangle\\
     &\quad=\int\langle A_{+,X}\Omega_X,A_{-,X}\Omega_X\rangle
                   \langle B_{+,X}\Omega_X,B_{-,X}\Omega_X\rangle\,d\pi(X)\\
     &\qquad\qquad+O_{N,\eta,\sigma}\big(\delta^2(TS)^{-1/2}
                                                   (\log J)^{-N}\big).
 \end{aligned}}                                                     \tag{1}
$$
$\delta=1/J$。不同符号的两支间，原本未必能把四枚算子通过类空交换配成同一方向的两对。思路是先在每个符号内将两枚时间窗移到较小的同号区间，只控制其真空波，使用已证的同号估计来传递乘积误差。操作在两枚原时间之一有界时没有上述结论。

## 半轴 Fourier 逼近

以 $\widehat f(\xi)=\int f(t)e^{it\xi}dt$。给定 $f\in C_c^\infty(\mathbb R)$，$\operatorname{supp}f\subset[-C,C]$，且 $0<l\le1/4$。设 $I=(l,2l)$ 或 $(-2l,-l)$。对固定正整数 $n,m$，$m\ge4$，$0<h<l/20$，可取 $g\in C_c^\infty(I)$，使
$$
 \begin{split}
    \sup_{\xi\ge0}(1+\xi)^m|\widehat f(\xi)-\widehat g(\xi)|
                                       &\le C_{n,m,f} h^n,\\
               \|g\|_{C^m}&\le
                C_{n,m,f}\exp\big(C_{n,m,f}\log(1/h)/(hl)\big).
 \end{split}                                                        \tag{2}
$$
下面给出证明。采用 $C_0([0,\infty))$ 的上确界范数，考虑测试的像 $W f=(1+\xi)^m\widehat f$。取任意全变差至多一的对偶测度 $\alpha$，写
$$
            F(z)=\int_0^\infty (1+\xi)^m e^{iz\xi}d\alpha(\xi),
                 \qquad\Im z>0.
$$
边界按分布读取。令 $\lambda$ 为在 $\|g\|_{C^m}\le1$、$g\in C_c^\infty(I)$ 上 $\big|\int g F\big|$ 的上确界。取光滑紧支于 $(-1,1)$ 的核 $b$，质量一、一次至 $n+1$ 次矩全为零，可用有限阶导数组合实现。将 $F$ 水平卷积 $h^{-1} b(\cdot/h)$ 得 $F_h$。它在闭上半平面全局至多 $C h^{-m}$，在 $I$ 中央一半的实轴边界至多 $C h^{-m-1}\lambda$。若 $\lambda\le1$，对 $|t|\le C$、$1\le a\le n+1$，两常数定理给
$$
                      |F_h(t+i a h)|\le C' h^{-m-1}\lambda^{c h l}.
$$
因为上述实段的调和测度至少是 $c h l$。$\lambda>1$ 时最后一步用平凡界。

取系数 $c_a$，使 $\sum_{a=1}^{n+1}c_a=1,\ \sum c_a a^j=0$ 于 $1\le j\le n$。则 $\int f F$ 与
$\sum c_a\int f(t) F_h(t+i a h)dt$ 相差 $O_{n,m,f}(h^n)$，直接比较乘子
$\widehat b(\pm h\xi)\sum c_a e^{-a h\xi}$
与一，再用 $W f$ 的迅降即可。于是
$$
     |\alpha(W f)|\le C h^n+C h^{-m-1}\lambda^{c h l}.
$$
当 $\lambda$ 小于 $\exp(-C_1\log(1/h)/(hl))$，第二项也为 $O(h^n)$，否则可用 $|\alpha(Wf)|\le\|Wf\|_\infty$。故有上盖 $C h^n+C\exp(C_1\log(1/h)/(hl))\lambda$。由 Hahn–Banach 分离，$Wf$ 在后一常数倍的 $Wg$ 单位球与 $C h^n$ 误差球的和之闭包内。取一枚误差再多 $h^n$ 的实际光滑测试即可。这一步也可任意提高 $m$ 一次，使所有最后需要的有限半范数都由同一代价支付。

本应用中希望 $hl$ 的倒数仅为 $\log J$ 的严格小于一次的幂。直接取 $h<l/20$ 在很小 $l$ 时会妨碍此点。可将 (2) 的水平卷积宽度改为 $h'=h l/40$，竖向高度仍为 $ah$。则所有因子 $h^{-m-1}$ 变成 $C(hl)^{-m-1}$，两常数处的指数仍为 $c h l$，水平卷积的误差不增。因此对独立的 $0<h<1/4$ 仍有 (2)，只需将第二行的 $\log(1/h)$ 换成 $\log(1/(hl))$。

## 转到真空波

取
$$
       l=c_1\min\!\left(1,\frac{J}{\sqrt{TS}}\right),\qquad
                h=(\log J)^{-a}
$$
其中 $c_1>0$ 充分小，$0<a<\min(\sigma/4,1/4)$。由乘积尺度假设，
$\log(1/(hl))/(hl)=o(\log J)$。故对任意固定 $N$，先取 $n$ 足够大，可将每个归一时间窗 $f$ 换成所需同号支撑的 $g$，固定有限阶光滑代价至多 $J^{o(1)}$，而正频误差为 $O((\log J)^{-N})$。需要时 $m$ 预取足够大支付下述各处有限阶半范数，$n$ 再取即可。小 $J$ 可用原式的有界性另行吸收。

对一枚 $A_T$ 真空波，$W$ 所见的频率为 $T(E_{m_0}-|\mathbf k|)\ge0$。故逐条切线有
$$
 \begin{aligned}
    \|(A_{T,X}-A'_{T,X})\Omega_X\|
            &\le C_N\delta^{1/2}T^{-1/4}(\log J)^{-N},\\
    \|A_{T,X}\Omega_X\|+\|A'_{T,X}\Omega_X\|
            &\le C\delta^{1/2}T^{-1/4}.                            \tag{3}
 \end{aligned}
$$
这里 $A'$ 为替换后测试。用[窄窗 (1)](narrow.md)的第一行积分，上盖 $d\rho_{\ell,X}([0,L])\le C L$，在 $\sqrt T m_0$ 的二幂环换元求和。大质量端只需 $m$ 足够大。第二束同理。特别 (3) 控制每枚真空向量，未给替换算子在有界能量带上的相同代价。

同号时间内，原来的两束和替换后的任意组合仍可类空交换。因各时间至少为 $c J^\eta l\ge J^{\eta/2}$ 于大 $J$，横向传播及纵向下界可用[角尾稿的位置估计](angular.md#位置上盖)，此时 $T,S\le J^{2-\eta}$。移到 $l$ 的时间窗涂抹只损失 $J^{o(1)}$，可预先选择用于任意固定幂误差的有限半范数。由[同号乘积 (1)–(2)](product.md)，对一枚原窗与替换窗的差及另一束的任一窗，范数平方等于逐切线真空范数平方乘积的积分加
$O(J^{-c_\eta+o(1)}\delta^2(TS)^{-1/2})$。结合 (3)，两束的乘积向量改变至多
$$
                      C_N \delta(TS)^{-1/4}(\log J)^{-N}.
$$
这是在真正向量上取得的误差。中间使用乘积稿 (1) 时，只用其正、负方向薄层及正、负时间的固定有限半范数，允许差窗在两个同号子区间同时有支撑。

两份替换完成后，正向一束的任意时间与反向一束的任意时间，包括异号，在实际时空中都类空分离到任意幂误差。确实两束的横位置支撑距离至少 $cJ$，两时绝对值乘积至多 $4 c_1^2 J^2$。按[角尾稿的低时间乘积](angular.md#低时间乘积)同样估计，只需 $c_1$ 足够小，而各自时间仍在 $J^{2-\eta}$ 以下。故可将四点重新排列，同向成对。用乘积稿 (1) 得逐切线真空内积乘积的积分，再用 (3) 换回原窗，由 Cauchy 得 (1)。

## 边界

(1) 仅给两个各由同号时间组成的乘积之间的配对，不给一枚本身含正时间、负时间两处的乘积向量在乱序时的上盖。其对数窗口也依赖 $T,S$ 同时处在中间尺度。不能由此把低端和极高端删除。
