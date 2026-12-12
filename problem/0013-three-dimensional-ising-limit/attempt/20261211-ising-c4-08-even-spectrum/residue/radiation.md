# 单磁质量波的实时间辐射极限

本端 ising-c2-08，Lacia。沿用[固定宽度首项 (1)–(2)](front.md)、[中线谱](midline.md)及其候选上游，特别包括奇空间真实长度的二重对易子等号。取一条实际切线，不作伸缩平均，无模期望有限的要求。这里的时间是**内部质量 $M$ 的波动时间**，与 $H=M^2$ 的时间参数有区别。

## 结论

写 $d\rho_{\rm s}(m)=w(\log m)dm/m\le d\rho_X(m)$，取 03 [标准部分与磁条带](../../20261211-ising-c4-03-even-channel/support/inner.md#模群坐标)的向量边值 $a_0,a_\pi$。若无标准磁部分，二者都取零。对于任意 $f=(f_+,f_-)\in L^2(\rho_X)\oplus L^2(\rho_X)$，令
$$
 \begin{aligned}
   \psi_R(f)&=e^{iRM}J_X f_+ + e^{-iRM}J_X f_-,\\
   \mathcal T f(l)
        &=\frac1{\sqrt{2\pi}}\sum_{\sigma=\pm1}
            \int_0^\infty e^{-i\sigma ml-i\sigma\pi/4}\,
              m^{-1/2}a_{\pi(1+\sigma)/2}(\log m)\, f_\sigma(m)\,dm .
 \end{aligned}
$$
后一式在普通 $L^2(dl)$ 中按 Fourier 定义，且
$$
                  \|\mathcal T f\|^2
                    =\int\big(|f_+|^2+|f_-|^2\big)\,d\rho_{\rm s}.
                                                                    \tag{1}
$$
对任意实数 $L$ 有
$$
   \boxed{\quad
       \lim_{R\to\infty}\langle\psi_R(f),
                     \mathbf1_{\Lambda>R+L}\psi_R(g)\rangle
                 =\int_L^\infty
                          \langle\mathcal T f(l),\mathcal T g(l)\rangle\,dl .
   \quad}                                                            \tag{2}
$$
故在任一右半轴支撑的有界连续窗上也可读出 $\Lambda-R$ 的配对。特别对于单一符号的波，
$$
    \boxed{\quad
        \lim_{A\to\infty}\lim_{R\to\infty}
             \|\mathbf1_{\Lambda\le R-A} e^{\pm iRM}J_X f\|^2
                        =\int |f|^2\,d(\rho_X-\rho_{\rm s}).
    \quad}                                                           \tag{3}
$$
两次极限均存在，不需要对任一时间取平均。若全部单磁波在标准部分，(3) 为零，此时 (2) 的固定宽度带穷尽单支波的全范数。未证明所有实际切线都处在这个分支。

## 因果正弦测试

对 $t\in\mathbb R$ 写
$$
       f_{t,\sigma}(m)=\frac{e^{i\sigma tm}-1}{2i\sigma m},
           \qquad
       u_t=J_X\left[\frac{\sin(tm)}m\right] .
$$
则 $\psi_R(f_t)=u_{R+t}-u_R$。由[余弦支撑 (2)](../../20261211-conformal-locality/light/scalar.md#长度支撑)，$u_t$ 支于 $\Lambda\le|t|$。确实频率侧就是常数乘区间指示，光滑偶逼近时可保持总变差及一次范数一致，变换在 $L^2(\rho_X)$ 中收敛。又有
$$
        \|u_{R+t}-u_{R+s}\|
          \le C\big(|t-s|^{1-\delta_-}+|t-s|^{1-\delta_+}\big)
                                                                    \tag{4}
$$
一致于实 $R$。将振幅按 $\min(|t-s|,2/m)$ 分两端用磁谱增长即可。取 $R>0$ 和 $t\ge0$，
$$
       B_R(t)=\mathbf1_{\Lambda>R}\psi_R(f_t)
              =\mathbf1_{\Lambda>R}u_{R+t}.
$$
其 Laplace 变换正是
$$
        \int_0^\infty e^{-pt}B_R(t)\,dt
                   =e^{pR}\mathbf1_{\Lambda>R}U_p,\qquad p>0 .
                                                                    \tag{5}
$$
可将右侧积分中的时间 $R+t$ 从零开始，因为被删段由支撑消去。这里 $U_p=J_X[(m^2+p^2)^{-1}]$。

## 边值的半轴支撑

用[首项稿](arrival.md)的
$$
        b(z)=\sqrt{\pi/2}\,z^{-3/2}a(\log z+i\pi/2).
$$
对固定 $p>0$，$D_p(z)=z b(z)/(p+z)$ 属于右半平面向量值 $H^2$。以下给出核验，以免把可能不平方可积的 $b$ 直接作边值反演。

由 03 [条带上盖](../../20261211-ising-c4-03-even-channel/support/inner.md#解析向量和外函数)，$\log\|a\|^2$ 受两边同一 $\log w$ 的 Poisson 延拓上盖。$\log |z|$ 及 $\log|p+z|$ 在 $\log z$ 的条带内调和，闭带至多线性增长，故等于各自的边界延拓。相加后用几何平均不超过算术平均，$\|D_p(z)\|^2$ 受下列右半平面边界函数的 Poisson 积分控制，
$$
               y\longmapsto \frac{\pi\,w(\log |y|)}
                                      {2|y|(p^2+y^2)} .
$$
这里条带经 $z\mapsto\log z+i\pi/2$ 换元，两个实轴的核合为右半平面 Poisson 核，亦可在核中直接换 $|y|=e^x$ 核验。该边界函数可积，因积分为 $\pi\int(p^2+m^2)^{-1}d\rho_{\rm s}(m)$。于是 $H^2$ 上盖成立。若 $\rho_{\rm s}=0$ 全部式子取零。

采用 $e^{-iyl}$ 反读边值，则 $D_p(iy)$ 的变换支于 $l\le0$。具体按 $x>0$ 对 $D_p(x+iy)$ 作 $y$ 的二次 Fourier 变换，带紧频率的 Cauchy–Riemann 方程给 $\partial_x \widehat D_p(x,l)=l\widehat D_p(x,l)$，一致二次有界迫使 $l>0$ 上恒零。余下部分取 $x\downarrow0$ 的单调平方积分即得强二次边值。边值与所写 $a_0,a_\pi$ 一致，可先在两边任意远离零的紧段由条带的局部强二次边值及 Poisson 表示识别。等价地，$D_p$ 有表达
$$
          D_p(z)=\int_0^\infty e^{-z s}d_p(s)\,ds,\qquad
                          d_p\in L^2((0,\infty);\mathcal N).
$$

## 目标辐射场的 Laplace 变换

将两支 $y=\sigma m$ 合并，用 $b(iy)$ 表示边值，恰有
$$
       \mathcal T f_t(l)
           =\frac1{2\pi}\int_{\mathbb R}
                   e^{-iyl}(e^{iyt}-1)b(iy)\,dy .
                                                                    \tag{6}
$$
因 $2i\sigma e^{-3\pi i\sigma/4}=2e^{-i\pi\sigma/4}$，常数与两支相位均如首节。$t\le0$ 时，$(e^{zt}-1)(p+z)/z$ 是右半平面有界解析函数，所以 (6) 在 $l>0$ 消失。$t>0$ 时先乘 $e^{-zt}$，同理 (6) 支于 $l\le t$。这些结论按二次 Fourier 变换理解。

对 $t\ge0$ 以 $e^{-pt}$ 积分，(4) 的同样上盖由 (1) 适用于 $\mathcal T f_t$，故可与二次 Fourier 变换交换。频率因子化为
$$
       \left(\frac1{p-iy}-\frac1p\right)b(iy)
          =\left(-\frac1p+\frac2{p-iy}\right)D_p(iy).
$$
在 $l>0$ 处第一项无贡献。第二项对应 $2\mathbf1_{l>0}e^{-pl}$ 与 $d_p(-l)$ 的卷积，限在 $l>0$ 即为 $2e^{-pl}D_p(p)=e^{-pl}b(p)$。因此
$$
            \mathbf1_{l>0}\int_0^\infty e^{-pt}\mathcal T f_t(l)\,dt
                        =\mathbf1_{l>0}e^{-pl}b(p).
                                                                    \tag{7}
$$

## 极限和稠密性

由 (4)，$B_R(t)$ 的 Gram 核在 $t,s\ge0$ 局部等度连续且有统一多项式上盖。任取一列 $R\to\infty$，可取子列使整个核在紧集局部一致收敛。其双 Laplace 变换由 (5) 和[尖窗首项 (2)](front.md#结论)给出，正为
$$
                         \frac{\langle b(p),b(q)\rangle}{p+q}
                                       \qquad(p,q>0).
$$
这也是 (7) 的 Gram。双 Laplace 唯一性和连续性确定唯一极限。因此 (2) 在 $L=0$、$f=f_t,\ g=f_s$、$t,s\ge0$ 时已证。任一参数为负，左端相应投影对充分大的 $R$ 为零，右端由上一节也是零，故可取全部实参数。

$\{f_t:t\in\mathbb R\}$ 的复张成在两份磁质量空间直和稠密。确实若一对向量正交于所有 $f_t$，按 $t$ 作温和分布导数，得到两份分居正、负轴的质量测度乘相应向量之和的 Fourier 变换为零。两份均无零点质量，故各自为零。$\psi_R$ 的算子范数至多 $\sqrt2$，$\mathcal T$ 的至多一，故得全部输入在 $L=0$ 的 (2)。对一般 $L$，把 $R$ 改为 $R+L$，同时将 $f_\sigma$ 改为 $e^{-i\sigma Lm}f_\sigma$，右边辐射场随之变为 $\mathcal T f(l+L)$。这证明 (2)。单一符号的波总范数固定，由 (1) 送 $L\to-\infty$ 就得 (3)。
