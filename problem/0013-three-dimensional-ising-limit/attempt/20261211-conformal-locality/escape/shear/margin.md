# 有限迹谱的剪切投影有统一严格余量

沿用[投影公式 (1)–(5)](projection.md)的所有条件，特别 $\mathcal B_X<\infty$。另采用 06 [有号位置一次矩](../../../20261211-c4-06-exterior-response/limit/slope.md#位置式)，其直接证明只用两动量核及有理和式。离轴平滑核的计算参照 06 [固定符号](../../../20261211-c4-06-exterior-response/light/first.md#固定符号)，下面保留任意真实剪切测度。记 $k=k_{2,X}$ 按偶函数延拓，$H(x)=\operatorname{sgn}(x)\int_{|x|}^\infty k$，$b_X(r)=\langle\Theta(0)\Theta(re_3)\rangle_X$。则存在不依赖于实际切线 $X$ 的 $\epsilon>0$，使
$$
 \boxed{\qquad
    \int_{\mathbb R}\frac{|x k(x)-3H(x)|^2}{k(x)}\,dx
           \le (1-\epsilon)\frac{4\pi}3
                                      \int_0^\infty r^4 b_X(r)\,dr .
 \qquad}                                                            \tag{1}
$$
在[首能级稿](../level.md)的快速分支上，$d<5/2$ 时适用，因为短距端 $b_X(r)=O_X(r^{-2d})$，无穷端有 $O(r^{-6})$ 上盖。一般的有限谱情形不需要已有尺度律端点。

## 一次位置乘子的一致界

用 $\tau=k/8$ 和上页的 $\iota Z,A(g),Y,W$。有
$$
             \|Y A(g)\|\le C\|g'/x\|_{L^2(dx)}
                       \qquad(g\in C_c^\infty(\mathbb R^\times)).    \tag{2}
$$
先设 $R\le|x|\le4R$ 包含 $g$ 的支撑。位置 $s\le |Y|\le 2s$ 上，$s\le8R$ 时由等距性上盖于
$C(s/R)\|g'/x\|_2$。若 $s>8R$，在位置正半轴用
$$
       -\tfrac12\int g(t)(J_t-iJ_w)
                         [M^3 e^{-M(Y+t)}]\,dt
$$
表示 $A(g)$ 的膨胀向量。这里 $J_t$ 的下标表示剪切标签，$Y$ 在方括号中按膨胀位置读取，即质量变换后再乘相应位置系数。事实上 $\int q^2\varphi(q)e^{-iqY}\,dq=-g''(-Y)$ 在该带为零，剩下 $-q^2v_q$ 的 Fourier 变换按两份有理质量函数直接计算，除去位置在零的多项式项即为上式。负半轴取反射。可以先限到正紧质量带，对缓冲后的 $Y+t$ 作 Fourier 反演，前式中 $v_q$ 的截断按普通范数和 $C\sqrt{|q|}$ 的支配收敛。

为核对去掉质量截断后的范数，在 $Y=3s/2$ 展开指数。第 $j$ 项的质量范数乘相应位置上盖至多
$$
       \frac{(s/2)^j}{j!}
                  \left(\int M^{6+2j}e^{-2sM}dD(M)\right)^{1/2}
                      \le C(1+j)^4 2^{-j} s^{-7/2} .
$$
因 $3s/2+t\ge s$。末个估计可用 $D([0,L])\le CL$ 及一次分部后取 Gamma 积分。幂级数在膨胀空间绝对收敛，各项按普通质量范数去截止即有上述表示。故远带上 $\|Y A(g)\|$ 至多 $C s^{-5/2}\|g\|_1\le C(R/s)^{5/2}\|g'/x\|_2$。

按二幂光滑分割分解一般 $g$。分割导数项由 $\|g/x^2\|_2\le (2/3)\|g'/x\|_2$ 控制，在每条半轴将 $|x|^{-4}$ 取一次原函数后用 Cauchy 即可。各带平方和再用刚得的两端可和卷积核，得 (2)。

## 投影余项控制的微分方程

记
$$
         \psi(x)=3H(x)/k(x)-x,\qquad F(x)=\int_0^x\psi(t)\,dt,
                      \qquad R_*=\|\iota Z-W\psi\|.
$$
在正半轴测试实 $g$。由 06 的有号一次矩，极化得
$$
        \langle W\psi,Y A(g)\rangle
           =\int_0^\infty \tau(x)
                  \big[-x\psi(x)g'(x)+(F(x)g(x))'\big]\,dx .        \tag{3}
$$
确实 06 的 $B_g$ 是 $-A(g)$，两槽同换号。先用 $F_n'\to\psi$ 于 $L^2(\tau)$，$F_n\in C_c^\infty(\mathbb R^\times)$。则 $F_n\to F$ 在任意固定紧集上一致，由从零积分和 $\int_0^R\tau^{-1}<\infty$。在左边只需 $Y A(g)$ 在二次空间，故可取极限得到 (3)。

将[上页 (3)](projection.md#有号一次矩)与 (3) 相减，再用 (2)。一次分部给
$$
 \boxed{\quad
    \left|\int_0^\infty g(x)
          \left[\frac{x}2(\tau\psi)' +\tau\psi-\tau'F\right]dx\right|
                           \le C R_* \|g'/x\|_2 .
        \quad}                                                      \tag{4}
$$
直接核对符号，两份相加的积分为
$\int\tau[-x\psi g'/2+F g'+3\psi g/2]$，恰为左边取绝对值前的量。

写 $t=\log x$，点号为 $t$ 导数，在正半轴置
$$
    P=x^4\tau,\quad v=\psi/x,\quad b=F/x^2,\quad a=b+1/2 .
$$
$P$ 与 $1+v$ 均有共同正上下界，且各固定阶导数有共同上盖，因 $\tau\asymp x^{-4}$ 和质量上盖。$a$ 也如此，因为
$x^2a=\int_0^x s(1+v(\log s))ds$。由 $P(1+v)=3x^3\int_x^\infty\tau$ 得
$$
         \dot b=v-2b,\qquad
               \dot P/P=(3v-\dot v)/(1+v) .
$$
(4) 中的方括号因此为
$$
         x^{-3}\frac P{1+v}
            \left[a\dot v + v^2-v/2+4b+bv\right].
$$
取 $g=x^{3/2}(1+v)G(t)/P$，得
$$
       \left\| e^{-t/2}\big[a\dot v + v^2-v/2+4b+bv\big]
                         \right\|_{H^{-1}(\mathbb R)}
                              \le C R_* .                           \tag{5}
$$
这里 $G$ 首先是光滑紧支实函数，$\|g'/x\|_2\le C\|G\|_{H^1}$。另有
$$
          \|\psi\|_{L^2(\tau)}^2
                     =2\int_{\mathbb R} e^{-t}P(t)|v(t)|^2\,dt.
$$

## 定量消去

要证 $N:=\|e^{-t/2}v\|_2\le C R_*$。反设有 $N>0$ 的一列且 $R_*/N\to0$。把 $P,v,b,a$ 全部平移 $t\mapsto t+s$，选 $e^{s/2}N=1$。平移后 $N=1$，(5) 左端趋零，因 $H^{-1}$ 范数在普通平移下不变。各导数上盖不变。由局部光滑紧性，取一份极限。它满足 $N\le1$、正下界与前述导数上盖，并有
$$
        a\dot v+v^2-v/2+4b+bv=0,\qquad \dot b=v-2b .
$$
先说明极限必为 $v=b=0$。有限 $N$ 及导数上盖给 $v(t)\to0$ 当 $t\to-\infty$。因 $b$ 有界，$\dot b=v-2b$ 从负无穷起的积分也给 $b,\dot b\to0$。消去 $v$，得到
$$
       a\ddot a+\dot a^2+(7a-3)\dot a+6a^2-3a=0 .
$$
以 $h=a^2/2$ 改写为
$$
       \ddot h+(7-3/a)\dot h+6a^2-3a=0 .
$$
$h=1/8$ 附近，摩擦系数严格正，末项关于 $h$ 有严格正导数且在 $1/8$ 取零。故动能 $\dot h^2/2$ 加末项自 $1/8$ 起的原函数非负且不增，在负无穷端趋零。这迫使该段 $h=1/8$，再按常微分方程唯一性得到全轴结论。

回到所取列。乘 (5) 的表达式以 $2$，减去线性化，余项
$$
                2e^{-t/2}(b\dot v+v^2+bv)
$$
在二次范数趋零。确实 $\|e^{-t/2}b\|_2\le(2/5)N$，由 $\dot b=v-2b$ 的卷积式。$t\to-\infty$ 时 $v$ 一致趋零，由 $N=1$ 和导数上盖，故 $b$ 也一致趋零。$\dot v$ 一致趋零可用相同的 $v$ 尾和二阶导数上盖插值。对任意固定 $L$，在 $t\le L$ 合并局部光滑收敛即有余项的上极限为零。在 $t>L$ 用各量一致有界及 $e^{-t}$ 的可积尾即可。

于是令 $z=e^{-t/2}b$，有
$$
     \left\|(\partial_t^2+2\partial_t+27/4)z\right\|_{H^{-1}}
           =\|e^{-t/2}(\dot v-v+8b)\|_{H^{-1}}\longrightarrow0 .
$$
左侧控制 $\|z\|_{H^1}$，因为实频率 $\xi$ 下
$|-\xi^2+2i\xi+27/4|\ge c(1+\xi^2)$。但 $e^{-t/2}v=\dot z+5z/2$，与 $N=1$ 矛盾。因此 $N\le C R_*$。由[投影恒等式 (2)](projection.md#投影公式)即得 (1)。

本结论只用迹与剪切两份谱的单侧比较。仍缺足以消去正迹谱的反向约束。
