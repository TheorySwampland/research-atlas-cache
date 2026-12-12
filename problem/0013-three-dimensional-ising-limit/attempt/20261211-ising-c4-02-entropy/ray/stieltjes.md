# 临界热密度与正 Stieltjes 余项

ising-02，Lacia。固定三维最近邻单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$。只用其内菱形增广网。采用 03 [质量条带](../../20261211-ising-c4-03-even-channel/support/inner.md#解析向量和外函数)、[纯实热波 (1)–(9)](../../20261211-ising-c4-03-even-channel/balance/thermal.md)、[实热窗 (1)](../../20261211-ising-c4-03-even-channel/balance/window.md)、[取等后的整场选择](../../20261211-ising-c4-03-even-channel/balance/criterion.md#单切线严格上盖)以及 t16w [磁质量 (1)](../../20261211-conformal-locality/light/scalar.md#磁质量)的候选输入，所读 Git blob 依次为 a2fdf4ea3fc3、52391cfc96b9、4e9aeae37783、5e6d5940d7c0、5064b92927dc。没有假设整锥标准、磁质量有密度或任何模期望有限。

## 一点检验

记 $\rho$ 为原磁质量测度，$G_r=J[e^{-rm^2}]$ 为单磁高斯，$\Lambda^2=\kappa$ 为内长度平方。令 $\nu$ 为相对长度窗的实热极限，即
$$
      \nu((c,d))=\lim_{r\to\infty}
          \|\mathbf1_{2cr<\Lambda<2dr}e^{\kappa/(4r)}G_r\|^2
                         \qquad (0<c<d<\infty) .
$$
则 $d\nu(m)=H(\log m)dm/m$，$H$ 在 $|\Im z|<\pi/2$ 全纯，实轴上非负。若不恒零，实零点孤立且阶为偶数。取任意
$$
                 \delta_+-\tfrac12<d<\delta_-+\tfrac12,
$$
其中 $0<\delta_-\le\delta_+<1/4$ 是磁质量上盖中的两个指数。下文 $d$ 只表示这一倾斜参数。对 $s>0$ 定义
$$
 \boxed{\displaystyle
      F_d(s)=\frac2\pi\int_0^\infty
                \frac{u^{1-2d}}{s+u^2}\,d\rho(u)
               -\frac{H(\tfrac12\log s)}{s^{1/2+d}} .
       }                                                            \tag{1}
$$
这是一个正测度的 Stieltjes 变换，没有额外常数项。若 $X$ 非整场伸缩固定点，则对每个上述 $d$ 有
$$
   (-1)^j F_d^{(j)}(s)>0\quad(j=0,1,\ldots),\qquad
   F_d(s)\ge \min(1,t/s) F_d(t)\quad(s,t>0).
                                                                    \tag{2}
$$
特别地，$F_d$ 在任一点取零，或 $\liminf_{s\downarrow0}F_d(s)=0$，或 $\liminf_{s\uparrow\infty}sF_d(s)=0$，都足以固定**这一枚**切线。反过来，若已知它固定，二点的相应指数为 $\delta$，再用 03 纯幂情形的实热取等，即得 $F_\delta=0$。若每枚实际切线各能取到一个 $d$ 满足上述充分条件，则沿用固定点选择得到完整 Comparator C。实际取等尚无证明。

## 实热核还原模振幅

令 $E$ 为整锥标准部分投影，$x=\log m$。采用 03 的标准部分内部模坐标 $L^2(dx;\mathcal N)$，$e^{itD}$ 将函数参数从 $x$ 换成 $x+t$。单磁波的标准部分为
$$
       (EJf)(x)=a(x)f(e^x),\quad
       w(x)=\|a(x)\|^2,\quad d\rho_{\rm s}(m)=w(\log m)dm/m .
$$
令 $\rho_\perp=\rho-\rho_{\rm s}\ge0$。若 $\rho_{\rm s}=0$，取 $a=0$。否则 $a(z)$ 是 $0<\Im z<\pi$ 上的解析向量，边值 $a(x+i\pi)=-i\mathfrak c a(x)$，其中 $\mathfrak c$ 是 $\mathcal N$ 的共轭。写
$$
          A(z)=e^{i\pi/4}a(z+i\pi/2),\qquad |\Im z|<\pi/2.
$$
由边值对称性有 $A(\bar z)=\mathfrak c A(z)$，可先乘 $e^{-z^2}$ 后用条带二次边值唯一性。内积第二槽线性。

令 $W_h(z)$ 为 03 纯实热波稿 (6) 的全纯向量。其 (8) 给 $b>0$ 时
$$
   W_h(b)=e^{i\log b\,D}EG_{h/b^2},
        \qquad W_h(b)(x)= e^{-h e^{2x}}a(x+\log b).
$$
第二式向上半平面全纯延拓，取 $0<\Im\log z<\pi$。具体可先将右侧限制到任一紧 $x$ 段，和左侧同一投影比较。右侧由质量条带稿中 $e^{-z^2}a(z)$ 的强二次边值和实平移连续性，有连续的局部二次正轴边值。故任意标量配对的差在正轴连续为零，反射后由唯一性为零。再取紧段穷尽。左侧没有零质量项，因为投到零质量后的正轴边值为零。故
$$
 \begin{aligned}
     W_h(ip)(x)&=e^{-i\pi/4-h e^{2x}}A(x+\log p),\\
     K_h(p,q)&=\int_\mathbb R e^{-2h e^{2x}}
               \langle A(x+\log p),A(x+\log q)\rangle\,dx,\\
     H(z)&=\langle\mathfrak c A(z),A(z)\rangle .
 \end{aligned}                                                       \tag{3}
$$
这里 $K_h$ 就是 03 纯实热波稿 (1) 的纯实极限 Gram 核。第三行由实热窗的定义
$d\nu(m)=e^{2h m^2}d\langle W_h(i),\mathbf1_{M\le m}W_h(i)\rangle$
在实轴上给出，再取所示全纯延拓。实轴上 $H=\|A\|^2$，下边界为 $i\langle\mathfrak c a,a\rangle$，上边界为其复共轭。

还有一项还原。全部正 $p,q$ 上的单份 $K_1(p,q)$ 已确定 $K_h(p,q)=K_1(p/\sqrt h,q/\sqrt h)$。对 $h$ 取 Laplace 反演即得实轴上的 $\langle A(x),A(y)\rangle$。确实对固定 $p,q$，被积函数去掉高斯后是连续函数，乘任一正高斯绝对可积，由两条对角及 Cauchy 不等式即得。故反演后可逐点读取，取 $x=0$ 即足够。再对两变量分别解析延拓
$$
                   \langle\mathfrak c A(z), A(v)\rangle
$$
并在 $z=x+i\pi/2,\ v=y-i\pi/2$ 取边值，得到 $\langle a(x),a(y)\rangle$。边值按局部二次向量或几乎处处竖直值理解。等价地，实轴 Gram 唯一确定实闭张成上全部 $A$ 的向量实现，再复化和取强边值。故 $K_1$ 配合原磁谱确定 $J^* E J$ 和全部 $J^*e^{itD}EJ$，后者的每个固定 $t$ 可由向量实现取平移，从而无须把二元几乎处处的式子限制到一条零测直线。这只恢复单磁压缩。

## 同一余项的两种表示

以下用 $\widetilde\rho,\widetilde\rho_\perp$ 表示相应测度按 $\log$ 推前。取
$$
    P(t)=\frac1{\pi\cosh t},\qquad
    B_d(z)=e^{-dz}A(z),\qquad
    b_d(y)=e^{-dy+i\pi(1/4+d/2)}a(y).
$$
$B_d$ 的下边界是 $b_d$，上边界是 $\mathfrak c b_d$。由 03 质量条带的对数上盖，$B_d$ 的范数平方在条带内由两边同时取 $e^{-2dy}w(y)$ 的 Poisson 积分控制。具体先从 $\log w(y)$ 中减去 $2dy$，线性函数的 Poisson 延拓仍为本身，再用 Jensen。磁质量上盖及 $d$ 的开区间保证
$$
                  \int e^{-|y|-2dy}d\widetilde\rho(y)<\infty,
$$
故所得调和上盖有限。这也证明在以任意实点 $x$ 为圆心原像的 Cayley 圆盘上，$B_d$ 属于向量 Hardy 二次空间。它在上下边界的二次值与条带的局部强边值相同，可用圆盘 Poisson 表示在边值强 Lebesgue 点取非切向极限。圆心调和测度在两条水平边各为 $\tfrac12 P(x-y)dy$。

于是有以下精确方差式
$$
 \begin{aligned}
   &\int P(x-y)e^{-2dy}d\widetilde\rho(y)-e^{-2dx}H(x) \\
   &\qquad =\int P(x-y)e^{-2dy}d\widetilde\rho_\perp(y)
             +\int P(x-y)\|b_d(y)-B_d(x)\|^2dy\\
   &\qquad =\int P(x-y)e^{-2dy}d\widetilde R_d(y),\\
   d\widetilde R_d(y)
   &\qquad =d\widetilde\rho_\perp(y)
            +\tfrac12\|a(y)+i e^{-i\pi d}\mathfrak c a(y)\|^2dy .
 \end{aligned}                                                       \tag{4}
$$
第一步对向量取圆心平均，利用 $\mathfrak c B_d(x)=B_d(x)$。第二步对解析标量 $\langle\mathfrak c B_d(z),B_d(z)\rangle$ 取同一平均，它在圆盘的一次 Hardy 空间，因向量的二次强边值给出乘积的一次强边值。上下边取平均得到 $\Re\langle\mathfrak c b_d,b_d\rangle$，再用 $\|b_d\|^2-\Re\langle\mathfrak c b_d,b_d\rangle=\tfrac12\|b_d-\mathfrak c b_d\|^2$。

写 $R_d$ 为 $\widetilde R_d$ 按指数推回正质量轴的测度。将 $s=e^{2x}$ 代入，$P(x-\log u)=2\sqrt s\,u/[\pi(s+u^2)]$，故
$$
                 F_d(s)=\frac2\pi\int
                        \frac{u^{1-2d}}{s+u^2}\,dR_d(u).           \tag{5}
$$
若 $R_d$ 非零，(2) 直接得到。若 (4) 左边在一处为零，则 $\rho_\perp=0$，且两边界向量都几乎处处等于该处 $B_d(x)$。圆盘 Poisson 表示给 $B_d$ 恒定，非零性来自原始磁谱。于是 $a(x)=e^{dx-i\pi(1/4+d/2)}v$，$v\ne0$ 且 $\mathfrak c v=v$。原磁谱为纯幂，严格滑动幂迫使 $\delta_-\le d\le\delta_+$。由 (3) 还有 $\nu=\rho$，故 03 取等后的整场选择给出该枚切线固定。
