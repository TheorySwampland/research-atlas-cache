# 单粒子带在扩散时间上的格点热核

沿用[单粒子稿](particle.md)的输入。取 $a\to\infty$ 的一条旋转不变的实际全格磁切线，$M=b/a\to\infty$，两者的相对速度任意。这里 $M$ 不取整。记 $m=m_{a,b}$，$q=q_a$，$g=\sqrt q$，$\mathfrak m=\lim a\kappa_a>0$。纵向格时间为 $t$，扩散估计中 $s=t/a$，长轴格坐标为 $y$，短轴为 $z$，$d_b$ 表长周期距离。沿长轴使用缩放频率 $k=ap\in(2\pi/M)\mathbb Z$。

## 一致解析色散

在固定小复圆盘内有一致有界的偶解析函数
$$
     d_a(k)=a[E_a(k/a)-\kappa_a],\qquad B_a(k)=A_{a,\infty}(k/a).
$$
这里的 $A$ 是[单粒子稿 (9)](particle.md)的磁原子。特别地
$$
 \begin{aligned}
       d_a(k)&=D_a k^2+O(k^4),& D_a&\longrightarrow D=1/(2\mathfrak m),\\
       B_a(k)&=A+O(k^2+e^{-cM}),& A&=A_{a,b}(0)\asymp1 .
 \end{aligned}                                                       \tag{1}
$$
证明可用[截面稿](casimir.md)的解析恢复，以下说明如何消去原子的未知振幅。记 $L_j(k)=L_{a,\infty}(ja;k/a)$，$j$ 正整数。[平方腿的空间尾 (3)](band.md)给固定复带的一致上界。[单粒子稿 (9)](particle.md)给固定实区间上
$$
       L_j=B_a(k)e^{-j h_a(k)}(1+O(e^{-c j})),\qquad
                 h_a(k)=a E_a(k/a).
$$
$B_a$ 的实上、下界和 $h_a$ 的等度连续性都已在该稿证明。取 $H_j=e^{j h_a(0)}L_j$。对 $\ell=1,2$，差 $H_{j+\ell}H_j-H_{j+\ell-1}H_{j+1}$ 在小实区间指数小、固定复带至多指数大。只用 $\ell=2$。按[截面稿 (5)](casimir.md)的插值，此差在固定小圆盘内以 $C e^{-\gamma j}$ 为上盖。这里实值处处可用，无须 $j\le\epsilon a$ 的限制。

取固定大 $j_0$，缩圆盘使 $|H_{j_0}|\ge c_0>0$，并使 $|H_{j_0+1}/H_{j_0}-1|\le\gamma/100$，可先把 $\gamma$ 减到一以内。只要以前的相邻比都距一至多 $\gamma/20$，便有 $|H_j|\ge c_0 e^{-\gamma j/8}$，故相邻两比的差至多 $C'e^{-\gamma j/2}$。增大初始 $j_0$ 即可归纳。相邻比解析收敛于 $e^{-d_a(k)}$，由近一对数得到 $d_a$。$H_j e^{j d_a(k)}$ 的相邻比则以可和误差趋一，给出原子。偶性由长轴反射。单粒子稿末节在实区间上给出色散的旋转极限，正常族和 Cauchy 公式给 (1)。

## 行归一和局部极限

对任意两点 $u,v$，时间可逆向，写
$$
       W(u,v)=e^{m(t_v-t_u)} G_{a,b}(u,v)/J,\qquad J=A a^2q.
$$
记 $W_t$ 为从零层到 $t$ 层的卷积核。它的行和在 $t\ge0$ 时为 $1+O(e^{-ct/a})$，反向 $W_{-t}=e^{-2mt}W_t$。取固定小 $\epsilon$，必要时缩小[单粒子区间](particle.md)，区间外仍有定量谱隙。则 $s=t/a\ge1$，
$$
 W_t(y,z)=\frac1{ab}\sum_{|k|\le\epsilon}
                  e^{iky/a} \frac{A_{a,b}(k/a)}A
                    e^{-t[E_{a,b}(k/a)-m]}+O(a^{-2}e^{-cs}).
                                                                    \tag{2}
$$
的确，格上所有动量和能级的 Fourier 权非负。高能部分在时间 $a$ 的总质量用 $G_{a,b}(a,0,0)\le Cq$，故无总格点数损失。上式的两个谱参数可用 (1) 的膜值，$1\le s\le C_0M^2$ 时多出的误差为 $O(a^{-2}e^{-c'M})$。于是对
$H_\tau(u)=\sum_{l\in\mathbb Z}e^{-4\pi^2 l^2\tau}e^{2\pi i l u}$，
$$
 \left|W_t(y,z)-\frac1{ab}H_{D_a s/M^2}(y/b)\right|
                    \le\frac{C}{a^2 s^{3/2}}\qquad(1\le s\le C_0M^2). \tag{3}
$$
这是把 $O((k^2+s k^4)e^{-csk^2})$ 按频率求和。由圆周高斯和可知此时 $W_t\le C/(a^2\sqrt s)$，在 $s$ 大且 $d_b(y,0)\le C_1 a\sqrt s$ 时有反向下界。还会用到
$$
   \sum_{y,z} d_b(y,0)^2 W_t(y,z)\le C a^2s
              \qquad ((\log M)^2\le s\le C_0 M^2).                  \tag{4}
$$
用 $d_b(y,0)^2\le C b^2(1-\cos(2\pi y/b))$ 及 (1) 在零频和 $2\pi/M$ 的比较。原谱余项乘 $M^2$ 后仍可忽略。

对于 $1\le l\le C_0M^2$，
$$
         \sum_{|t|\le a l}\sum_{y,z} e^{2m |t|}
                   G_{a,b}(t,y,z)^2/J^2 \le C\sqrt l/a .             \tag{5}
$$
$|t|\ge a$ 时按 (3) 乘行和。更近时由[平方泡界](../higher/bootstrap.md)与[平方腿的空间尾](band.md)有平方和至多 $C a^3q^2$。这里近时需要先把时间也加起来。

## 短时的可用概率核

另取整数 $h$，$L=h/a\asymp\log M$。在长轴格圆上考虑卷积乘子
$$
                    \chi(k)e^{-L d_a(k)}
$$
其中 $\chi$ 光滑偶、支撑在解析实区间内部，零附近为一。对任意 $N$，它的核 $K_h$ 满足
$$
 \sum_{d_b(y,0)>a L^2}|K_h(y)|\le C_N L^{-N},\qquad
       \sum_y(K_h(y))_- \le C_N L^{-N}.
$$
下面所需的更强形式把两处右侧同时换成 $C e^{-cL}$，常数与 $a,b$ 无关。若乘子另乘
$$
 \frac{\exp(-\ell d_a(k)/a)}{\omega_a(k)},\qquad
 \omega_a(k)=a^{-1}\sum_{j=0}^{a-1}e^{ikj/a},\qquad
                     0\le\ell\le C h ,
$$
则同样有指数尾与一致的总变差上盖，不要求负部估计。这里 $\omega_a$ 在固定小复圆盘中一致离零。

先在整轴以 $Y=y/a$ 作逆变换，再周期化。将总时间参数仍记为 $L$ 或 $L+\ell/a$。连续逆变换记为
$$
            k_L(Y)=(2\pi)^{-1}\int \chi(k)B(k)e^{-Ld_a(k)+i k Y}\,dk ,
$$
其中 $B=1$ 或 $1/\omega_a$，格上核由 $a^{-1}k_L(y/a)$ 周期化得到。对 $|Y|\le \delta L$，取小实数 $\theta$ 使 $d_a'(i\theta)=iY/L$。取固定小中心区间 $[-r,r]$ 使其中 $\chi=1$，移到高度 $\theta$，竖边和未移区间均为 $O(e^{-cL})$。由 (1)，在移后区间上 $\operatorname{Re}(d_a(k+i\theta)-d_a(i\theta))\ge c k^2$。按 $k=L^{-1/2}u$ 的 Taylor 公式，
$$
 k_L(Y)=\frac{e^{-L d_a(i\theta)-\theta Y}}{\sqrt{2\pi L d_a''(i\theta)}}
                       (B(i\theta)+O(L^{-1/2}))+O(e^{-cL}).
$$
余项由三阶导数与 $|u|^3e^{-cu^2}$ 的积分上盖。主指数在 $-C Y^2/L$ 与 $-cY^2/L$ 之间。故中心部分有可和的高斯上盖，$B=1$ 时除指数小项为正。对 $|Y|>\delta L$ 改移到同号固定小高度，得 $C e^{-c_\delta L}$。为了在全轴求和，先分部积分两次，再移相同高度。$\chi$ 的导数项远离零，其余项多出的至多是 $C(1+L)^2$。故尾部由 $C e^{-c'_\delta L}/(1+Y^2)$ 上盖。这证明了更强形式，且将截断位置改成任意固定小的 $\delta L$ 也成立。
