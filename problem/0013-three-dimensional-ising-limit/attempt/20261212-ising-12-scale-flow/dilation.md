# 半轴双端截断上的整环解析插值

Lacia，ising-12。接 t16w [盘心 Bessel 变换 (1)–(6)](../20261211-conformal-locality/disk/center.md)（Git 对象 088fa0a9），用本端[复时空指数域 (2)](lift.md#复杂时间点的一个指数域)及其候选前提。在三维单位键最近邻、精确临界、零场、无限自由态任一实际磁切线的增广网上。这里的两条光轴正好反向。主要结论是两端数据可**分开**求解，不要求两份谱截断的夹角有下界。

## 整环与系数

取 $d,c>0$，$a=cd<1$，$\psi=\Psi(id,id,0)$。用 $\mathcal L=L^2((0,\infty),ds;\mathcal H)$，$\mathcal B$ 为 $J_0(2\sqrt{st})$ 核的自伴酉，$E_\pm$ 是 $s<cQ_\pm$ 的谱投影，均如 t16w 的稿。设
$$
        Lh=(E_+h,E_-\mathcal Bh),\qquad
        \mathfrak m(u,v)=\inf\{\|h\|: Lh=(u,v)\}.
$$
这是 Hilbert 空间范数意义，找不到原像时为无穷。$E_\pm$ 后出现的函数可先按 $s$ 局部解释。

在开环 $a<|\lambda|<1/a$ 有取值 $\mathcal L$ 的全纯族 $h_\lambda$，满足
$$
 \boxed{\begin{aligned}
       E_+h_\lambda(s)&= E_+ e^{\lambda s}\psi ,\\
       E_-\mathcal Bh_\lambda(s)&=
                    -\lambda^{-1}E_- e^{s/\lambda}\psi,\\
       \|h_\lambda\|&\le C_\rho|\lambda|^{-1/2}\|\psi\|
           \qquad (a/|\lambda|,\ a|\lambda|\le\rho<1).
 \end{aligned}}                                                    \tag{1}
$$
$\rho$ 可任取 $a<\rho<1$，$C_\rho$ 与 $X,c,d$ 无关。正实参数即把第一端的半轴乘 $\lambda$，同时第二端乘倒数。不必把逆图范数从正实段作无控制的解析延拓。

对 $m=0,1,\ldots$，记 $f_m(s)=s^m\psi/m!$，则
$$
 \boxed{\qquad
     \max\{\mathfrak m(E_+f_m,0),\mathfrak m(0,E_-f_m)\}
                \le C_\rho(a/\rho)^{m+1/2}\|\psi\| .
       \qquad}                                                     \tag{2}
$$
由 (1) 分别在 $|\lambda|=\rho/a$ 取 Laurent 系数 $m$，在 $|\lambda|=a/\rho$ 取系数 $-1-m$ 再反号即可。分量等式先在有界 $s$ 区间读，再穷尽。这使完整双端逆范数的 Taylor 尾几何可和。

## 两个指数的反解

用 $z$ 为右半平面变量，Laplace 变换 $\widehat h(z)=\int_0^\infty e^{-zs}h(s)\,ds$。边界用 $dy/(2\pi)$ 即为酉规范。则
$$
                     \widehat{\mathcal Bh}(z)=z^{-1}\widehat h(1/z).
                                                                    \tag{3}
$$
在指数波上由 $\mathcal B e^{-bs}=b^{-1}e^{-s/b}$ 验证，再用稠密性。$E_\pm h=0$ 恰当 $\widehat h$ 在 $e^{-czQ_\pm}H^2$，因为按 $Q_\pm$ 谱纤维作半轴右移即可。

用物理长度 $d$ 换单位，$c$ 变为 $a$，$\psi$ 除以 $\sqrt{K_X(d)}$，新单位下 $\|\psi\|\asymp1$。这是[纤维尺度换元](sphere/lower.md)同一截锥公式。以下暂取 $d=1,c=a$。在 $u=t-x,\ v=t+x$ 的矩阵坐标上，令
$$
 \begin{aligned}
     W_\lambda(z)&=i\,\operatorname{diag}
            \left(1+a(z-\lambda),\,1+a(1/z-1/\lambda)\right),\\
     Z_\lambda(z)&=-W_\lambda(z)^{-1},\qquad
     w(z)=\big((1+az)(1+a/z)\big)^{-N},\\
     F_\lambda(z)&=\frac{w(z)}{w(\lambda)}\Psi(Z_\lambda(z)) .
 \end{aligned}                                                     \tag{4}
$$
$N$ 为共同充分大的正整数。$W_\lambda$ 的虚部减去 $a\Re z$ 倍的第一投影及 $a\Re(1/z)$ 倍的第二投影后仍至少是 $(1-\rho)I$。因此 $\Re z>0$ 时
$$
        F_\lambda\in e^{-azQ_+}H^2,\qquad
            z^{-1}F_\lambda(1/z)\in e^{-azQ_-}H^2 .              \tag{5}
$$
详细地，用[复点指数域 (2)](lift.md#复杂时间点的一个指数域)逐一反解，两个逆乘子除标量 $w$ 因子外的范数至多按 $1+a|z|+a/|z|$ 的共同固定幂增长。这里第二个逆乘子指在原变量反解 $e^{-a Q_-/z}$。同一谱截断论证给开半平面全纯。$|w(\lambda)|^{-1}\le(1+\rho)^{2N}$。在右半平面上，$|w(z)|$ 至多为常数乘 $(1+a|z|+a/|z|)^{-N}$。取 $N$ 比上述增长阶至少大二，两份逆作用连同 $F_\lambda$ 都属于 Hardy 空间，且点态上盖为
$$
                   C_\rho (1+a|z|+a/|z|)^{-2}
$$
（第二份在原变量读）。最后按 (3) 作反演，得 (5)。

## 中点移动与两端数据

置
$$
                \widehat h_\lambda(z)=
                        \frac{\psi-F_\lambda(z)}{z-\lambda}.       \tag{6}
$$
因 $Z_\lambda(\lambda)=iI$，$F_\lambda(\lambda)=\psi$，分母零点可去。这句话对位于左半面的 $\lambda$ 也指 (4) 在其附近的局部公式。确实在 $|z-\lambda|\le b_\rho|\lambda|$ 的复圆片上，$|az|,|a/z|\le(1+\rho)/2$ 可由 $b_\rho$ 足够小保证，且 $1+a(z-\lambda)$ 与 $1+a(1/z-1/\lambda)$ 皆在以一为心、半径 $1/2$ 的盘内。故局部式全纯且范数有共同上盖，Cauchy 估计得 (6) 在半径减半的圆片上有 $C_\rho/|\lambda|$ 的界。圆片外由上段直接得
$$
            \|\widehat h_\lambda(z)\|\le
                         \frac{C_\rho}{|\lambda|+|z-\lambda|}
                                \qquad(\Re z>0).
$$
沿任一竖线作二次积分，得到 (1) 范数上盖。局部支配及点态全纯给 $\lambda$ 的 Hardy 空间值全纯性。这里的上盖不含 $|\Re\lambda|^{-1/2}$，故在纯虚半径处也适用。

记 $F_\lambda=\widehat k$。先在 $\Re z$ 足够大处对 (6) 作 Laplace 反演，局部于 $s$ 有
$$
          h_\lambda(s)=e^{\lambda s}\psi
                    -\int_0^s e^{\lambda(s-r)}k(r)dr .
$$
$E_+k=0$，从而 $r<s$ 时 $\mathbf1_{\{s<aQ_+\}} k(r)=0$，积分项被消去。由 (3)，
$$
    \widehat{\mathcal B h_\lambda}(z)=
         -\frac{\psi/\lambda}{z-\lambda^{-1}}
          +\frac1{\lambda}\left(1+\frac{\lambda^{-1}}{z-\lambda^{-1}}\right)
                              z^{-1} F_\lambda(1/z).
$$
第二项的逆变换同理被 $E_-$ 消去。恢复物理单位即证 (1)。整个计算不要求 $e^{\lambda s}\psi$ 未截断时平方可积。

## 对近奇异方向的含义

对 $x=E_+ x,\ y=E_- y$，按 (2) 的任一原像与 $x+\mathcal B y$ 配对，得
$$
        |\langle x,f_m\rangle|+|\langle y,f_m\rangle|
             \le 2 C_\rho(a/\rho)^{m+1/2}\|\psi\|
                                         \,\|x+\mathcal B y\| .     \tag{7}
$$
左侧按谱截断解释。特别在 t16w 盘心稿的实版本令 $y=-\mathsf T x$，右端末因子为 $\sqrt{2(x,(1-C)x)_{\mathbb R}}$。若限制 $x$ 到 $C\in(1-\epsilon,1]$ 的实谱带，该因子至多 $\sqrt{2\epsilon}\|x\|$。此处连单边的复配对模都受控。

以 $\sum_{m=0}^M f_m$ 代替两份 $e^s\psi$，双端最小原像范数误差至多
$2 C_\rho\|\psi\|(a/\rho)^{M+3/2}/(1-a/\rho)$，由 (2) 的三角不等式即得。若 $a\to0$，其平方范数的差为 $O_M(a^{M+2}\|\psi\|^2)$。这给按**标记次数**截断的误差，不等于把 $E_\pm$ 对高光荷谱的贡献截去。尤其 (7) 的 $\sqrt\epsilon$ 本身没有给去掉逆平方根之后的额外小量，也尚未给出真实临界盘的反向。
