# 形状平方与体迹的精确定量关系

## 1　非负的完整误差

沿用[体迹差 (1)–(3)](flangle.md)、[正核分解 (2)–(3)](epositive.md)、[单壁磁迹 (1)](elmagnetic.md)及所有候选输入。$p_t(x)=H_t(|x|)/b(t)$，$f_t=\sqrt{p_t}$，$\ell(t)^2=\int |x|^2 p_t(x)\,d^2x=M(t)/b(t)$，$\lambda=\ell(t)/t$。本页结论为纸面候选。记
$$
 \begin{split}
  S_t&=\int \left|\ell(t)^{-1}\nabla\widehat f_t(k)
                         +\frac{k}{|k|}\widehat f_t(k)\right|^2
                              \frac{d^2k}{(2\pi)^2},\\
  E_t&=(1-\lambda)^2+\lambda S_t,\qquad
  \alpha_t(\tau)=A_t(r_t(\tau))-6,\qquad
       r_t(\tau)=t\sqrt{e^{2\tau}-1}.
 \end{split}
$$
$S_t$ 是正核稿的形状平方，$E_t$ 连同宽度一起检验。则
$$
 \boxed{\quad
 E_t\asymp
  \int_0^\infty\!\!\int_0^\infty e^{-2\tau-2\sigma}
      \left|\int_\sigma^\tau\alpha_t(q)\,dq\right|^2d\tau\,d\sigma .
       \quad}                                                       \tag{1}
$$
全程为一致常数。右侧的每个被平方量只用体迹差即可读出。具体将[体迹差 (1)](flangle.md)右侧在同一高度、半径 $r_t(q),r_t(v)$ 的值记作 $T_t(q,v)$，则
$$
     \int_\sigma^\tau\alpha_t(q)dq
       =\lim_{L\to\infty}\int_\sigma^\tau\frac1L\int_0^L
                                      T_t(q,v)\,dv\,dq .
$$
截断的误差至多 $C|\tau-\sigma|/L$，故可在 (1) 的二次范数中取极限。没有把高频传播速度、磁单位或参考接触系数另作输入。

单壁磁迹 $\mathcal V(t)$ 和这个平方还满足
$$
 \boxed{\quad
   \frac{\mathcal V(t)}{t^2 b(t)}
    =1-\lambda^2
    =\frac12\int\frac{|x|^2}{t^2}\alpha_t\!
                 \left(\tfrac12\log(1+|x|^2/t^2)\right)p_t(x)\,d^2x ,
 \qquad
   \left|\frac{\mathcal V(t)}{t^2 b(t)}\right|\le C\sqrt{E_t}.
    \quad}                                                         \tag{2}
$$
由角向读数的定义，分部积分给
$\int |x|^2 A_t(|x|)p_t(x)d^2x=2t^2+4\ell(t)^2$，边项因六次尾消失。于是得 (2)。若角向读数 $A_t-6$ 在整个正半径上有单侧符号，则单壁磁迹同号，并且此时磁迹为零等价于 $E_t=0$。一般情形只凭一个矩为零不能在上述推导中取得平方为零。

## 2　频域的一阶算子有隙

换单位到 $t=1$，置 $f(x)=t f_t(tx)$，则 $\|f\|_2=1$，$\||x|f\|_2=\lambda$。定义
$$
     f_0(x)=\sqrt{2/\pi}(1+|x|^2)^{-3/2},\qquad
     \mathcal B F(k)=\nabla F(k)+(k/|k|)F(k).
$$
变换按 $e^{-ikx}$。由展开平方或[正核稿 (3)](epositive.md)，
$$
   \|\mathcal B\widehat f\|_2^2
     = 1+\lambda^2-\frac1t\int_0^\infty L_t(r)\,dr
     = (1-\lambda)^2+\lambda S_t=E_t .                             \tag{3}
$$
频域二次范数带 $(2\pi)^{-2}$。$\widehat f_0$ 是归一化的 $e^{-|k|}$ 倍数。

对径向 $F\in H^1$，有
$$
      \|F-(F,\widehat f_0)\widehat f_0\|_2^2
                                \le 2\|\mathcal B F\|_2^2 .        \tag{4}
$$
为证，令 $q=|k|$，$F(k)=\widehat f_0(k)w(q)$。左侧是 $w$ 在密度 $4q e^{-2q}$ 下的方差，右侧除以二是 $|w'|^2$ 的平均。此密度是两个独立密度 $2e^{-2x}$ 的非负变量之和的密度。单个变量对函数 $u$ 的方差至多 $E|u-u(0)|^2\le E|u'|^2$，后一个不等式由对 $|u-u(0)|^2e^{-2x}$ 分部积分及 Cauchy 得。分别取条件方差和条件均值的方差，后者用 Jensen，即得 (4)。可先在光滑紧支径向函数上证，再在 $H^1$ 逼近。

对 $F=\widehat f$，$c=(F,\widehat f_0)=(f,f_0)\in[0,1]$，故 $\|F-\widehat f_0\|_2^2=2(1-c)\le2(1-c^2)$。再用 $\mathcal B\widehat f_0=0$ 及
$\|\nabla(F-\widehat f_0)\|_2\le\|\mathcal B F\|_2+\|F-\widehat f_0\|_2$，由 (3)–(4) 得
$$
              E_t\asymp\int (1+|x|^2)|f(x)-f_0(x)|^2\,d^2x .       \tag{5}
$$
反向直接用三角不等式。故这里控制的是带二阶位置矩的平方根密度之差。

## 3　对数径向坐标

令 $\tau=\frac12\log(1+|x|^2)$，
$g(\tau)=\log(f(x)^2/f_0(x)^2)$。由[磁位移二点](dfield.md)，$g$ 一致有界。直接微分有 $g'=-\alpha_t$。在径向积分中 $f_0^2d^2x=4 e^{-4\tau}d\tau$，故 (5) 可比于
$$
                      \int_0^\infty g(\tau)^2 e^{-2\tau}\,d\tau .
$$
这个量可比于 $g$ 在概率测度 $d\mu=2e^{-2\tau}d\tau$ 下的方差。只须证均值平方可由方差控制。由归一化 $\int e^g 4 e^{-4\tau}d\tau=1$，$4e^{-4\tau}d\tau\le2d\mu$，记 $c=\mu(g)$，有
$$
     |e^c-1|\le C\int |g-c|d\mu\le C\sqrt{\operatorname{Var}_\mu(g)} .
$$
均值 $c$ 在固定紧段，故所需结论成立。把方差写成两份独立变量的差平方即得 (1)。

## 4　尺度平均中的精确扣除

在[真空二点的实际不等式 (5)](epositive.md)中由 (3) 可直接保留
$$
 \begin{split}
 \int_0^\infty G(\sqrt{r^2+4a^2}\,e_1)\,dr
 &\le 2\int_a^\infty m(t)b(t)t\,[1+\lambda(t)^2-E_t]\,dt\\
 &\qquad -c\int_a^\infty m(t)b(t)t\,dt .
 \end{split}                                                       \tag{6}
$$
故除了逐点 Cauchy 的严格差额，还有 (1) 中全部平方在同一个正权下的扣除。$1+\lambda^2=2-\mathcal V/(t^2 b)$，可将其中一次迹和二次迹读数同时保留。尾积分由滑动幂 $\alpha>1/2$ 有限。这里未发现左端必耗尽右端其余部分的理由。事实上逐点 Cauchy 的差额在固定端亦严格正，不能将它作为非固定端才有的耗散。

