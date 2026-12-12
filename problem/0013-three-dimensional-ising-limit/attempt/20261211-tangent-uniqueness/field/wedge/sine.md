# 一枚微观正弦与一枚固定高斯导数窗

采用[弱交换差 (1)–(6)](bracket.md)、[单环与局部乘子 (1)](annulus.md)及全部候选输入。本页把该稿的泛函范数条件缩为**两个固定形状**的配对。并未证明所需符号。

固定任意 $g(1)=1$ 的实际切线，保留 $D,K_i,V,\xi,\mathcal C_i$ 以及 $a=\eta-\eta_L$。沿用同一份固定小 $\tau>0$ 及其 $p_r,F_r$。写
$$
    \phi(x)=\frac{e^{-|x|^2/2}}{2\pi},\qquad
    h_i(y)=\int\phi(x)(y_i+x_i)\phi(y+x)\,d^2x
            =\frac{y_i}{8\pi}e^{-|y|^2/4}.
$$
取 $i=1$ 即可。下式所有极限都在单条实际切线内，不要求切线有尺度律。

## 配对极限

有
$$
 \boxed{\quad
     \lim_{r\downarrow0}\frac1{p_r}
          \mathcal C_i\big(\sin(\tau\xi(a_r)/g(r)),\xi(h_i)\big)
               =\mathcal C_i\big(\xi(\phi),\xi(x_i\phi)\big).
       \quad}                                                       \tag{1}
$$
因此完整 C 等价于在每条上述切线上满足
$$
        \liminf_{r\downarrow0}
             g(r)\,\mathcal C_i\big(\sin(\tau\xi(a_r)/g(r)),\xi(h_i)\big)
                        \le0 .                                     \tag{2}
$$
确实 $p_r g(r)$ 介于两个统一正数间，两个坐标的右端因旋转而相同。用 t13v [单窗判据 (3)](../../../20261211-ising-kac-fold/generator/commutator.md#另一项等价的符号)，包括其首次退出等条件证明，即得充分性。反向由尺度律、共形提升及 [弱交换差稿末段](bracket.md#消去交换差) 的刚体和共形计算成立。没有要求预先选定一枚切线上的伸缩指数。若 C 失败，存在一条实际切线使 (2) 里的被测量在**所有充分小** $r$ 上有同一个严格正下盖。

也可在 (2) 改用线性端在前的有界观测。写 $W_r=\tau\xi(a_r)/g(r)$，则
$$
  g(r)\mathcal C_i(\sin W_r,\xi(h_i))=
     \tau\lim_{s\downarrow0}\frac1s
                \mathcal C_i(\xi(a_r),\cos W_r\sin(s\xi(h_i))).
                                                                    \tag{3}
$$
这是[弱链式法则 (4)–(5)](bracket.md#协变性与乘积法则)的同一有界逼近，右端先固定 $r$。故只需两枚相位的和、差各一份正弦。也无需对趋零曲线上的不同 $s,r$ 作一致交换。

## 两个导子上的弱收敛

对任意实 Schwartz 面窗 $f$ 令
$$
              B_r(f)=\int f(x) F_r(\xi(a_{r,x}))\,d^2x .
$$
下式为 (1) 的主要输入，
$$
 \boxed{\begin{aligned}
           B_r(f)&\longrightarrow\xi(f)\qquad\text{于 }L^2,\\
       \delta_v B_r(f)&\rightharpoonup\delta_v\xi(f)
                                  \qquad\text{于 }L^2 .
      \end{aligned}}                                                 \tag{4}
$$
$v$ 取伸缩或特殊共形速度。各端用指数代数上反对称导子的闭包。固定 $r>0$ 后，位置积分可按二次图范数用有限和逼近，因为磁窗、$V$ 窗随位置平移在二次空间连续，速度为至多二次多项式，正弦的导数有界。第一行对光滑紧支窗由[弱交换差稿 (6)](bracket.md#以零质量窗产生一条磁腿)。Schwartz 窗可用单位小片平移的光滑分割，逐片用同一上盖。这里[局部奇平均](../../../20261211-ising-c4-03-even-channel/plane/strong.md#一枚局部奇函数的面平均)给出的统一二次上盖在单位片上只需该片的密度上确界，按近远点分离及磁混合即可。各片上确界可和。

对第二行只需统一二次上盖，随后将导子移到固定指数测试上，第一行和指数稠密性就给弱收敛。写 $B_v f=-\operatorname{div}(v f)$，$\lambda_v=\operatorname{div}v/2$。在中心 $x$ 附近分解
$$
 v(z)=v(x)+\lambda_v(x)(z-x)+M_x(z-x)+w_x(z-x),
$$
其中 $M_x$ 反对称，$w_x$ 为二次齐次项，系数与 $x$ 无关，伸缩时为零。因 $a$ 径向，反对称项作用到 $a_{r,x}$ 为零。共同平移移到中心积分的 $f$ 上。故有
$$
 \begin{aligned}
     \delta_v B_r(f)&=B_r(B_v f)\\
       &\quad+\int f(x)\lambda_v(x)J_{r,x}
            \big[\xi((B_{\rm dil}a)_{r,x})+V(a_{r,x})\big]\,d^2x
                      +E_r,\\
      J_{r,x}&=F_r'(\xi(a_{r,x})),\qquad
                      B_{\rm dil} a=-\operatorname{div}(x a).
 \end{aligned}                                                       \tag{5}
$$
二次项余量为
$$
        E_r=\int f(x)J_{r,x}
           \left[\xi\big(-\operatorname{div}
                           (w_x(\cdot-x)a_{r,x})\big)
                 +V\big((\lambda_v-\lambda_v(x))a_{r,x}\big)\right]d^2x .
$$
两枚新窗都是固定形状重标后再乘 $r$，由[逐槽上盖 (2)](../../../20261211-ising-kac-fold/generator/velocity.md#伸缩修正)，
$\|E_r\|_2\le C_f r g(r)\to0$。此外 $J_{r,x}$ 有统一上确界，是随中心平移的同尺度局部偶函数。故 (5) 第二行中磁窗项由局部奇平均给统一二次上盖，修正项由[带乘子的单环和 (1)](annulus.md#上盖)给同一结论。该上盖在载体为固定单位片时只需 $f\lambda_v$ 的上确界，仍可按单位片分割求和。第一行已经收敛，证明 (4)。没有断言两枚导子的像强收敛。

## 还原中心

在 (4) 取 $f=\phi$，另一端固定为 $\xi(x_i\phi)$。由 (1) 的三个二次配对，这里指[弱交换差的定义](bracket.md#一张真面上的问题)，
$$
     \lim_{r\downarrow0}
       \mathcal C_i(B_r(\phi),\xi(x_i\phi))
                   =\mathcal C_i(\xi(\phi),\xi(x_i\phi)).
$$
固定 $r$ 在左侧的位置积分中，把两端同时平移 $-x$。由[平移协变](bracket.md#协变性与乘积法则)，(1) 第一端的滤波窗回到中心零，另一端的窗变为 $(y_i+x_i)\phi(y+x)$。后者按 $\phi(x)$ 平均即为 $h_i$，得到 (1)。对于正弦端的平移协变，可按同一刚体交换证明，刚体导数作用到正弦时只多一枚普通磁窗，含 $V$ 的各项用 Cauchy 和磁窗的固定阶矩。Schwartz 窗的换元与各二次配对连续，可从紧支测试传递。

进一步，由同一证明，对任意固定的光滑紧支 $f,h$，
$$
       \mathcal C_i(B_r(f),\sin\xi(h))
          \longrightarrow \mathcal C_i(\xi(f),\sin\xi(h)).
$$
若 (1) 右端非零，则可先将高斯窗及其一次多项式权截到大紧集，再将线性 $h$ 改成充分小的固定频率正弦，保留非零量。按 (3) 所用的乘积法则，可对每个小 $r$ 在第一窗的固定支撑中选一个中心，使两份有界相位的检验有统一正下盖。它保留了固定频率，代价是允许中心位置随 $r$ 变动。
