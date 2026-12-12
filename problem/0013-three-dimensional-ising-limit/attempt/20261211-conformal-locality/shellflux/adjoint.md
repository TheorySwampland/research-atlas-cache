# 有侧磁场涂抹的伴随边界值

采用[法向稿 (1)–(7)](normal.md)的定义和单切线候选输入。$A_\epsilon^{\sigma *}$ 表作为 $\mathcal D\to\mathcal D^*$ 有界型的伴随。记
$$
       R(u)=V_g e^{-u a}\Xi-e^{-u a}\Xi_g,\qquad
       D=t\partial_t,\qquad K_\sigma(t)=(t-1-i\sigma 0)^{-4}.
$$
$K_\sigma$ 是在实轴上取边界值的分布，限制到 $t>0$。对照 $K_0(t)=(1+t)^{-4}$。这一页的 $\sigma$ 只取 $\pm1$。

## 公式

在 $\mathcal D^*$ 成立
$$
 \boxed{\begin{aligned}
       A_\epsilon^{\sigma *}\Omega
           &=-\frac{6i}{\epsilon}
                        \int_0^\infty K_\sigma(t) R(\epsilon t)\,dt,\\
       (A_\epsilon^{+ *}-A_\epsilon^{- *})\Omega
           &=\left.\frac{2\pi}{\epsilon}
                       \partial_t^3 R(\epsilon t)\right|_{t=1} .
 \end{aligned}}                                                      \tag{1}
$$
设 $B_r$ 如法向稿，并记
$$
             \mathcal B_r^\sigma=
                       6\int_0^\infty t K_\sigma(t) B_{tr}\,dt .
$$
则同样有[法向稿 (2)](normal.md)的展开，只须将 $\mathcal B_r$ 换成 $\mathcal B_r^\sigma$。特别地，当 $g$ 在 $\operatorname{supp} f$ 附近恒定时，
$$
          \|A_\epsilon^{\sigma *}\Omega\|_{\mathcal D^*}
              +\|A_\epsilon^\sigma\Omega\|_{\mathcal D^*}
                                  \le C_\eta\epsilon^\eta ,
                    \qquad 0<\eta<(3-4\beta)/10 .                 \tag{2}
$$
因此该情形下在[法向稿 (6)–(7)](normal.md)两种槽次序均有这个上盖。

## 转动时保留极点

对标量 $a_0\ge0$ 把 $x>0$ 的积分
$$
       \int_0^\infty \frac{-6}{(x-i\sigma)^4}
                                    e^{i\sigma\epsilon x a_0}\,dx
$$
移至 $x=(\lambda+i\sigma)t,\ t>0,\ \lambda>0$，未越过极点。分母括号为 $i\sigma(t-1-i\sigma\lambda t)$。送 $\lambda\downarrow0$，由一维 Cauchy 边界值，结果为
$$
                     -6i\sigma\int_0^\infty
                                   K_\sigma(t)e^{-\epsilon t a_0}\,dt .
$$
具体地，可在 $t=1$ 附近把括号写作 $(1-i\sigma\lambda)(t-(1-i\sigma\lambda)^{-1})$，用一次极点取三阶导数。测试在该邻域的一致四阶界足够，$t^j(\epsilon a_0)^j e^{-\epsilon t a_0}$ 一致有界。在余下区间用 $(1+t)^{-4}$ 一致支配。故可以按谱在 $\mathcal D^*$ 逐项取极限，因 $R(\epsilon t)$ 在 $t>0$ 可按同一谱估计任意次微分。内积的第二槽线性，伴随只将 $p_\sigma$ 换成复共轭。于是得 (1) 首行。

按 $\delta_1$ 表 $t=1$ 的单位质量，
$$
             K_+(t)-K_-(t)=-\frac{\pi i}{3}\,\delta_1'''(t) .
$$
与首行相乘得次行。另可直接在两条实半轴合并后计算全轴的四阶极点留数。对 $e^{i\epsilon x a_0}$ 的系数为 $-2\pi(\epsilon a_0)^3 e^{-\epsilon a_0}$，核对了负号。

## 余项的导数

[法向稿 (4)](normal.md)的 $\mathcal R_{\epsilon t}$ 满足
$$
      \sup_{1/2\le t\le2}
           \|D^m\mathcal R_{\epsilon t}\|_{\mathcal D^*}
                     \le C_{m,\eta}\epsilon^\eta
                             \qquad(m=0,1,\ldots).
                                                                    \tag{3}
$$
给出导数核验。$D$ 作用在 $j_\tau$ 时，只给出[热磁波增益](gain.md)中固定有限个 $j_\tau^{(l)}$ 的线性组合，故内部的 Taylor 余项及各次长度上盖同阶。作用在 $\tau$ 的显式幂上不改变阶数。横向热半群任一 $D^m$ 的核在 $L^1$ 有统一上盖，由 Gaussian 缩放直接得到。在 $\tau\le1$ 时其对一阶 Taylor 余项的作用仍为 $O(\tau^2)$，可对积分余项
$$
     \tau^2\int_0^1 (1-v)e^{v\tau\partial_Y^2}\partial_Y^4 f\,dv
$$
直接作 $D$ 微分。对零阶余项同理。当以 $J_X1$ 替换磁项时，所有 $x^l e^{-x},\ l\ge1$ 均由 $C_l(1-e^{-x})$ 上盖，故上一页末尾的质量积分仍然有效。$\tau>1$ 的区间同样在两个指数位置扣去恒等，每一项有界。这样先逐 $b$ 估计导数再积分，不对 $b$ 的截断求导。得到 (3)。

由于 $6\int_0^\infty t K_\sigma(t)dt=1$，(3) 和[法向稿 (4)](normal.md)在整个正轴的余项上盖就证明了所述展开。这个积分可由下节 (4) 代入 $z=0$，也可在一阶极点的连续分支上取有理原函数。$\mathcal B_r^\sigma$ 自身按 $t=1$ 附近的分布配对和其余普通积分定义，固定 $r>0$ 时内部范数有限。这证明 (2)。

## 对数尺度

在 $|\Re z|<2$，有
$$
 \boxed{\begin{aligned}
          6\int_0^\infty t^{1+z}K_0(t)\,dt
                &=m(z)=\Gamma(2+z)\Gamma(2-z),\\
          6\int_0^\infty t^{1+z}K_\sigma(t)\,dt
                &= e^{-i\sigma\pi z}m(z) .
          \end{aligned}}                                           \tag{4}
$$
第一式为 Beta 积分。把分母换成 $(t+c)^4$ 时，$c>0$ 直接给出 $c^{z-2}m(z)$，再在负实轴割开的平面解析延拓。取 $c\to-1-i\sigma 0$ 得第二式。因而当同一枚幂 $r^z$ 被两种操作读到时，伴随与正向的响应系数相差所示复因子。没有假定 $B_r$ 具有幂展开。

还可精确写成对数导数。置
$$
  L_\sigma(t)=-\frac{3}{(t-1-i\sigma0)^2}
               -\frac{2}{(t-1-i\sigma0)^3}
               +\frac{3}{(t+1)^2}-\frac{2}{(t+1)^3}.
$$
则 $L_\sigma'=6t(K_\sigma-K_0)$，在零端和无穷端分别为 $O(t^3)$ 和 $O(t^{-3})$。故
$$
          \mathcal B_r^\sigma-\mathcal B_r
          =-r\frac{d}{dr}\int_0^\infty
                                L_\sigma(t) B_{tr}\,\frac{dt}{t} .
                                                                    \tag{5}
$$
分部积分的两端由 $B_{tr}$ 及每个对数导数的内部范数上盖 $C[(tr)^{-\delta_+/2}+(tr)^{-\delta_-/2}]$ 支付。这说明对数尺度平均后伴随差只读两端。尚不能把该差直接判为零，因为原函数在小尺度仍可能有幂增长。
