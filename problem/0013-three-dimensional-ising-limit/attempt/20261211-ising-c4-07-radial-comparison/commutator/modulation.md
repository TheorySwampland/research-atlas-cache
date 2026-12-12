# 同点极限允许任意移动的频率

本端 ising-c4-07，Lacia。取伸缩不变概率。接[双快动量稿 (1)–(3)](packet.md)及[比值稿 (2)–(4)](slope.md)。另见 [06 的同点稿 (1)–(3)](../../20261211-c4-06-exterior-response/packet/diagonal.md) 对分离位置的谱证明。本页专门处理相差频率虽增长但小于任一给定幂的情形。只需比值测度在一附近的有限性。

## 一致 Fourier 读数

记 $d_2=\theta(\{1\})$，$m(dx)=\langle Z_1,\mu^{[2]}(dx)Z_1\rangle$。对每个 $g\in C_c^\infty(\mathbb R^\times)$，
$$
     \boxed{\quad
       \lim_{R\to\infty}\sup_{k\in\mathbb R}
         \left|\int e^{ikx}g(x)
          \left(R^5 m(R\,dx)-d_2\,\frac{dx}{x^6}\right)\right|=0 .
       \quad}                                                       \tag{1}
$$
于是[双快动量 (2)](packet.md)可改为
$$
 \boxed{\quad
   \langle W_{p,r}(g), W_{q,r}(h)\rangle
     = d_2\int e^{i(q-p)x}\overline{g(x)}h(x)\frac{dx}{x^6}+o(1).
     \quad}                                                         \tag{2}
$$
只需 $|r|\to\infty$，$\max(|p|,|q|)\ge |r|^\gamma$，其中 $\gamma>0$ 任取固定。两调制动量可同号、异号，甚至其中之一为零。证明 (2) 时用伸缩和实结构将精确对角的测度还原为 (1) 的 $R=|r|$。

## 二阶分布导数

沿用[比值稿 (3)–(4)](slope.md)中的 $F_p=e^{-ipX}H_p$。令
$$
    K(h)=\langle F_{1+h},F_1\rangle,\qquad
    K_0(h)=\langle e^{-ihX} H_1,H_1\rangle .
$$
第一式在 $|h|<1/2$ 上的二阶分布导数是有限测度，并有
$$
                  -K''=2\pi d_2\,\delta_0+\nu,\qquad
                                  |\nu|(\{0\})=0 .                   \tag{3}
$$
确实在 $p=1+h$，
$$
             K(h)=\frac{2\pi}{5}
                 \int_{u>0}p^{-3}\min(p,u)^5\,\theta(du).
$$
固定 $u$ 的核从 $p^2$ 接到 $p^{-3}u^5$，在 $p=u$ 的导数跳跃为 $-5u$。其余常规二阶导数在该紧片受 $C\min(1,u^5)$ 控制。即得 (3)。

任取光滑紧支于离零开轴的 $f$，记 $f(x)=\int\varphi(h)e^{ihx}dh$。取实光滑 $\chi$ 支在 $(-1/2,1/2)$，在零附近为一。对 $|k|\le R^{1/4}$ 令
$$
                \psi_{R,k}(h)=\chi(h)\varphi(Rh-k) .
$$
由 (3)，一致有
$$
        \langle-K'',\psi_{R,k}\rangle
                          = 2\pi d_2\,\varphi(-k)+o(1) .             \tag{4}
$$
这里尖括号为分布与测试的双线性配对。非原子余项在任意固定的零点邻域外有迅降上盖，邻域内用其变分随邻域缩小而趋零。无需收敛速率。

## 冻结解析向量

由 $H_p$ 在 $p=1$ 附近二次可微，可缩小 $\chi$ 使
$$
      K(h)-K_0(h)
          = h\langle e^{-ihX}H'_1,H_1\rangle+O(h^2) .
$$
用 $\psi_{R,k}''$ 测试余项，绝对误差至多 $C(1+k^2)/R$。一次项中可去掉 $\chi$ 及其导数，误差对所取 $k$ 迅降。对每个实 $x$，
$$
  \int h R^2 \varphi''(Rh-k)e^{ihx}dh
       =e^{ikx/R}\!\int (s+k)\varphi''(s)e^{isx/R}ds .
$$
其模至多 $C_f(1+|k|)$，且支在 $x/R\in\operatorname{supp}f$。另一方面，按[比值稿 (4)](slope.md)有
$$
       H_1=-W^{1/2}X^2\iota Z_1+U,\qquad U\in\operatorname{Dom}X.
$$
由同点模糊极限，限在上述 $x/R$ 紧段，首项范数为 $O_f(R^{-1/2})$，$U$ 为 $O_f(R^{-1})$。故一次项误差至多 $C_f(1+|k|)R^{-1/2}\|H'_1\|$。这样可在 (4) 中将 $K''$ 换成 $K_0''$。只作全空间的一阶 Taylor 上盖而不同时用频率壳的二次范数衰减，会多付一份不趋零的 $|k|$。

$K_0$ 为有限正测度 $\|H_1\|^2(dx)$ 的 Fourier 变换。对它也可去掉 $\chi$，直接将两次导数放在测试端控制误差。由 (4) 得
$$
    \frac1R\int x^2 e^{ikx/R} f(x/R)\,\|H_1\|^2(dx)
                          =2\pi d_2\varphi(-k)+o(1).
$$
依上段两个壳上界，删去 $U$ 仅需 $O_f(R^{-1/2})$，剩下的测度是 $x^4m(dx)$。取 $f(y)=g(y)/y^6$，再用 $2\pi\varphi(-k)=\int e^{iky}f(y)dy$，便得到 (1) 在 $|k|\le R^{1/4}$ 的结论。其余 $|k|\ge R^{1/4}$ 按[双快动量 (3)](packet.md#同时放缩的分部积分)的精确同点版本作足够多次分部，连续极限端用普通分部即可。

## 局部一致密度

实际上有更强的结论。测度 $m$ 在离零实轴有光滑密度 $m_0$，且
$$
                 \boxed{\qquad
           \lim_{|x|\to\infty}|x|^6m_0(x)=d_2 .
                   \qquad}                                         \tag{5}
$$
故 (1) 也可改为任意固定离零紧段上的全变差收敛。

先记 $m_R(dx)=R^5m(R\,dx)$。在任一固定离零紧环稍大的有界开集上，各固定阶分布导数都是有限测度，变分至多 $C_j R$。事实上 $m_R$ 也等于 $R^4\langle Z_R,\mu^{[2]}(dx)Z_R\rangle$，试以 $(x\partial_x)^j g(x)$。按[同时放缩的分部积分](packet.md#同时放缩的分部积分)，将导数移到长度变量。这里用更强的条件质量上盖
$$
            \int_{\lambda y\in K} W\,d\rho(y)\le C_K\lambda^4 .
$$
$\rho$ 为无量纲的单位方差概率，$W=\rho(\{y\})$，在 $\lambda y\in K$ 处 $W\le C_K\lambda^2$，故上盖成立。每份长度波乘 $\lambda^2$ 后任意固定阶 Euler 导数的范数为 $O_j(R^{-3/2})$。因此积分受 $C_j R\|g\|_\infty$ 控制。在离零窗上可用普通导数替代 Euler 导数。乘固定紧截断后，密度的 Fourier 变换因任意阶导数有测度上盖，受 $C_j R(1+|\xi|)^{-j}$ 控制。反演得光滑密度 $m_{R,0}$ 且每个固定阶的上确界至多 $C_j R$。这也适用于 $R=1$。

取光滑实紧窗 $\rho_0$，积分为一，前六个正次矩为零。可用同一归一光滑窗的七个不同正倍伸缩作 Vandermonde 组合。取 $\delta=R^{-1/5}$，对固定离零紧集内任意 $y$ 置
$$
                 f_{R,y}(x)=\delta^{-1}\rho_0((x-y)/\delta).
$$
将前两节证明中的 $f$ 换为 $f_{R,y}$，取 $k=0$。所得 Fourier 密度 $\varphi_{R,y}$ 及前两阶导数均受 $C_N(1+\delta|s|)^{-N}$ 控制，常数对 $R,y$ 一致。因 $\delta R\to\infty$，(4) 仍一致成立，且 $2\pi\varphi_{R,y}(0)=1$。删去 $\chi$ 的误差仍迅降。Taylor 二阶余项积分至多 $C R^{-1}\delta^{-3}$，一次项的 Fourier 上界至多 $C\delta^{-2}$，仍支在固定离零紧环，故该项误差为 $O(R^{-1/2}\delta^{-2})$。最后删去 $U$ 付 $O(R^{-1/2}\delta^{-1})$。三项均趋零，得
$$
                 \int x^6 f_{R,y}(x)m_R(dx)=d_2+o(1)
$$
一致于 $y$。左端与 $y^6m_{R,0}(y)$ 相差 $O(R\delta^7)$，用上段的七阶导数及消矩。因 $m_{R,0}(y)=R^6 m_0(Ry)$，取 $y=1,-1$ 即证 (5)。

**限制。** 本页未得 $d_2=0$。若 $d_2>0$，(5) 给出点态的非零尾，若 $d_2=0$ 则只得小于六次主阶，未声称固定的额外幂。
