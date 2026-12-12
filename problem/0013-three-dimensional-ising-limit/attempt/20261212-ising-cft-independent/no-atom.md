# 指数精度的大圆周逼近排除色散测度的原子

在[前向正表示 (1)](dispersion.md)中，实际上
$$
                     \boxed{\qquad
                     b=0,\qquad \gamma(\{t\})=0
                                       \quad(0\le t<\infty).
                     \qquad}
 \tag{1}
$$
因此可去掉可能的二次多项式，并且
$$
                  \mathscr M(i y)=o(y^2)\qquad(y\to+\infty).
 \tag{2}
$$
这里排除的是**前向解析函数的正测度**的原子，不能据此排除与双粒子完全不耦合的其它质量壳，也未判定整个半轴上不存在奇异连续测度。

## 一个圆周测度引理

取有限正测度 $\lambda_L$，在圆周角概率测度下密度至多 $C L$。设另一有限正测度 $\lambda$ 满足
$$
        \sup_{|j|\le c L}|\widehat\lambda_L(j)-
                         \widehat\lambda(j)|\longrightarrow0
                          \qquad(L\to\infty)
 \tag{3}
$$
对某个固定 $c>0$。则 $\lambda$ 无原子。先由各固定矩收敛得弱收敛。若零角有原子 $a>0$，取 $n=\lfloor cL\rfloor$ 及
$$
         K_n(\theta)=\frac1{n^2}
                   \left|\sum_{j=0}^{n-1} e^{ij\theta}\right|^2.
$$
系数非负且和为一。$0\le K_n\le1$，离零任意固定正距时一致趋零。故按 (3) 有
$\int K_n\,d\lambda_L\to a$。对任意固定 $s>0$，在 $s/n\le|\theta|\le\pi$ 上有 $K_n\le1-\eta_s$，$\eta_s>0$ 与大 $n$ 无关。具体先在 $|\theta|\ge A/n$ 用 $C/A^2$，其余在 $n\theta$ 的固定紧段上用 sinc 平方极限。取小 $s$ 使 $\lambda_L(|\theta|<s/n)\le a/2$，由密度上盖可行。任意固定小闭弧的质量上极限至多为 $\lambda$ 在该弧的质量。先用这份上盖，再收小闭弧，得
$$
                \limsup_L\int K_n\,d\lambda_L
                        \le (1-\eta_s)a+\eta_s a/2<a .
$$
矛盾。平移角度得全部结论。仅有弱收敛和线性的密度上盖不足以这样做，(3) 的线性频带是关键。

## 使用真实的一维弹性收缩

用固定的 $w=m(1+\zeta)/(1-\zeta)$ 映单位盘到右半面。置
$$
        h_L(\zeta)=H_L(w),\qquad h(\zeta)=H(w)
$$
其中 $H_L,H$ 用[正表示稿](dispersion.md#取大圆周极限)的定义。$\operatorname{Re}h_L$ 的 Poisson 边界为密度至多 $8m_L L$ 的正测度 $\lambda_L$，由[一维弹性收缩 (2)](dispersion.md)在整个开半面的一致上盖，先做半径趋一的弱极限即可。令 $\lambda$ 为 $\operatorname{Re}h$ 的 Poisson 测度。由[大圆周指数恢复 (2)](unroll.md)，有固定 $r>0$ 使
$$
                \sup_{|\zeta|\le r}|h_L(\zeta)-h(\zeta)|
                                  \le C e^{-c_0 L}.
$$
这里 $\nu_L^2=m_L^2-w^2$ 而 $\nu^2=m^2-w^2$，两振幅在相应中央小域均为偶，$|m_L-m|$ 也是指数小。用 Cauchy 界，实部边界测度的第 $j$ 枚系数差至多 $C r^{-|j|}e^{-c_0L}$。取充分小的固定 $c$，便有 (3)。

故 $\lambda$ 整圈无原子。无穷远的原子本对应 $b$，其余点只经光滑换元及正权合并给 $\gamma$。得 (1)。由加权有限性和支配收敛，将[色散式 (1)](dispersion.md)在 $\nu=i y$ 除以 $m^2+y^2$ 即得 (2)。在远离两条割线的固定闭角内同样有 $o(|\nu|^2)$。
