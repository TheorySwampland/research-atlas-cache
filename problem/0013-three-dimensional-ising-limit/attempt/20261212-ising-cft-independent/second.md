# 三个真实热迹消去所有单次奇粒子贡献

采用[实际薄膜 (1)–(3)](hot-film.md)、[柱谱 (1)–(6)](screen.md)及全部前提。$L\to\infty,\ W=\lceil L^3\rceil$，横向每边取 $W\lfloor R\rfloor$ 格。固定 $L$ 后才取原格列，$\ell_R/R\to L$。下文有限柱误差一律指格距上极限有该上盖，各实际时间按对应格步算。定义
$$
 \begin{split}
      \mathcal D_t(L)&=p_t^+(2L)-p_t^+(L)-p_t^-(L),\\
      E_{W,R}(L)&=\operatorname{Tr}_{\rm ev,\mathbf1^\perp}
                                         P_{W,R}^{\ell_R},\\
       a_W(L)&=\sum_{p\in(2\pi/W)\mathbb Z^2}
                                  \chi(p)^2 e^{-L\omega(p)},
                   \qquad \omega(p)=\sqrt{m^2+|p|^2} .
 \end{split}
$$
$\chi$ 为偶实光滑窗，在零附近为一，紧支在足够小的动量球中。则存在 $\delta>0$，
$$
 \boxed{\quad
      \mathcal D_t(L)
       =-\frac2{W^2}\left[E_{W,R}(L)
                     -\frac{a_W(L)^2+a_W(2L)}{2}\right]
               +O(e^{-(2m+\delta)L}).
                     \quad}
 \tag{1}
$$
这一式右侧可以保留真实有限格柱，等号按上面的误差约定解释。括号中减的是自由对称双粒子热迹，包含交换项。无需忽略奇扇区中 $m$ 和 $2m$ 之间可能出现的其它粒子。

令 $A_{W,R}(L)$ 为奇扇区热迹，省略下标。按[柱谱 (4)–(6)](screen.md)，$A(L)=a_W(L)+O(e^{-(m+\delta_0)L})$，$\delta_0>0$。窗的过渡带与原点有正距，改变那里只改指数余项。每个低动量格模的能量误差至多 $C e^{-cW}$，全部其它态留一小段时间控制重数。偶扇区去真空后，实际柱能量至少为 $2m_{\rm cyl}$。由[同稿 (3)、(5)](screen.md)，对足够大、固定的 $C_0$，$s_0=C_0\log L$，有
$$
    \operatorname{Tr}P_{W,R}^{[s_0R]}\le 2,\qquad
    E(v)\le C e^{-2m(v-s_0)},\quad s_0\le v\le 2L .
 \tag{2}
$$
因 $m_{\rm cyl}=m+O(e^{-cW})$，只有指数小的率误差，整数取整误差在格距极限消失。特别 $E(L)$ 至多为 $e^{-2mL}$ 乘固定次多项式。

普通及负号迹为 $1+E(L)\pm A(L)$。取对数并相加得
$$
   \log\big((1+E(L))^2-A(L)^2\big)
                       =2E(L)-a_W(L)^2+O(e^{-(2m+\delta)L}).
$$
在双倍长的普通迹中只需 $a_W(2L)$。用[横截面误差 (2)](hot-film.md)即得 (1)。因每个大 $L$ 都先单独取格距上极限，可以让双周恰用 $2\ell_R$。

同样计算量级最大的一项得
$$
             p_t^\eta(L)=\eta\,
                     \frac{e^{-mL}}{2\pi}
                           \left(\frac mL+\frac1{L^2}\right)
                                      +O(e^{-(m+\delta')L})
                       \qquad(\delta'>0).
 \tag{3}
$$
确实在 $a_W$ 只保留零附近的固定正方形，其余代价有严格指数余量。用[余切核移线](luscher.md#离散横向和至积分)得每单位面积的动量积分，再延至整个平面并作 $\omega$ 换元。未把 (3) 的余量直接用于两粒子阶。
