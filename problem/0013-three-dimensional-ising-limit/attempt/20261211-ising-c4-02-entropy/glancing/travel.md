# 一维能量把每枚非零磁波送到前沿

Lacia，ising-max-02。采用[正下盖 (1)](lower.md)（Git blob 3b7f08e94e70）、[一维能量 (4)–(6)](string.md)及其候选前提。另用 t16w [换单位 (3) 后][units]（0d6cfd524483）。全篇只取一条题定实际切线 $X$，要求在一枚参数有 $\mathfrak a_X=0$。在此假设下得到如下**不逃逸**结论。对任一正紧质量带上的非零单磁波 $v=J_X f$，任意 $a<b$ 有
$$
  \boxed{\qquad
     \liminf_{T\to\infty}
       \frac1T\int_T^{2T}
                \|\mathbf1_{[t+a,t+b]}(\Lambda)e^{-itM} v\|^2 dt>0 .
     \qquad}                                                       \tag{1}
$$
不用预先给定 $d\rho_X$ 的绝对连续性或排除内因子。不要求右侧与 $v$ 的范数共同可比。

## 各尺度的正则性

换单位 $Y=\sigma_{\log R}X$，几何酉 $T_{R,X}$ 将长度 $s$ 换为 $Rs$，质量 $m$ 换为 $m/R$。常数倍送磁点至磁点。故 $U_{2,Y}(z)$ 属于 $U_{1,Y}(z)$ 的光滑长度窗一阶图闭包，等价于 $X$ 上在参数 $z/R^2$ 的相应条件，因每个固定倍率下两种图范数等价。由[全部参数 (2)](string.md#正端与源)，$Y$ 也是零代价切线。[同一首项 (5)](string.md#同一份-riesz-向量)及单位变换给
$$
       \int_0^s w_Y=r_0\int_0^{Rs} w_X,\qquad
       w_Y(s)= R^2 K_X(R)\, w_X(Rs),\qquad r_0=R K_X(R).
$$
写 $w=w_X$，$B(r)=(\log w(r))'/2$。由[密度界 (1)](lower.md)，有
$$
        \sup_{R>0}\|R B(R\,\cdot)\|_{H^\epsilon([1,2])}<\infty,
                                \qquad \epsilon=1/20.              \tag{2}
$$
可在略大区间取得。确实 $1/w_Y$ 一阶 Sobolev 范数有共同上盖，故可乘于 $H^\epsilon$。这里不要求 $B\in L^1(1,\infty)$。

## 实质量的一次系统

对 $m>0$，取实解 $y(r,m)$，
$$
         -(w y')'=m^2 w y,\qquad
                  y(0,m)=1,\quad (w y')(0,m)=0.
$$
在闭有限段上函数和通量均绝对连续，由 $w,1/w$ 局部可积的一次系统知存在唯一，且连续依赖 $m$。令
$$
       z_1=\sqrt w\, y,\quad z_2=\sqrt w\,y'/m,\qquad
       A(r,m)=\tfrac12 e^{-imr}(z_1-i z_2).
$$
在正轴上 $z_1'=B z_1+m z_2,\ z_2'=-B z_2-m z_1$，故
$$
                   \partial_r A=B(r)e^{-2imr}\overline A .
                                                                    \tag{3}
$$
给定 $0<m_0<m_1<\infty$，在 $[m_0,m_1]$ 一致有
$$
  \boxed{\quad
        \sqrt{w(r)}\,y(r,m)
          =e^{imr}A_\infty(m)+e^{-imr}\overline{A_\infty(m)}
                                     +O_{m_0,m_1,X}(r^{-\epsilon}) ,
        \quad A_\infty\text{ 连续且处处非零}.
        \quad}                                                     \tag{4}
$$

证明。由 (2) 对 $R\ge1$，$\int_R^{2R}|B|\le C$，并且
$$
 \sup_{R\le u\le v\le2R}
      \left|\int_u^v B(r)e^{-2imr}\,dr\right|\le C_{m_0}R^{-\epsilon}.
$$
事实上放回 $[1,2]$，取步长 $\pi/(2mR)$，相位反号。比较平移积分，重合部分用 $H^\epsilon$ 差分的一次范数，边端两小段用 Cauchy 得 $O((mR)^{-1/2})$，小 $R$ 可放大常数。现在在 (3) 中先由绝对值界得 $\sup_{[R,2R]}|A|+\int_R^{2R}|A'|\le C |A(R,m)|$，再对振荡系数的原函数分部，得
$$
          \sup_{R\le r\le2R}|A(r,m)-A(R,m)|
                             \le C_{m_0}R^{-\epsilon}|A(R,m)|.
$$
从充分大的固定 $R$ 开始按二幂求和，并用正反两侧的收敛乘积，得一致极限和尾误差。$|A(R,m)|$ 在固定正紧质量段有正下界，因为函数与通量不能同时为零。故 $A_\infty$ 也处处非零。

## 识别真实质量窗

记 $\mathscr I:L^2(w\,dr)\to J_X L^2(d\rho_X)$ 为零能坐标。对 $f$ 支在上述正紧质量段，
$$
      \mathscr I^* J_X f(r)
                         =\int y(r,m) f(m)\,d\rho_X(m).
                                                                    \tag{5}
$$
证明只需使用源和闭型。写 $g_n=\mathscr I^*J_X[m^{2n}f]$，由[能量及点源 (4)](string.md#低质量的零能解)有
$$
    g_n(0)=\int m^{2n}f\,d\rho_X,\quad
       -(w g_n')'=w g_{n+1},\quad (w g_n')(0)=0 .
$$
由图上盖及 $\int_0^b 1/w<\infty$，在每个 $[0,b]$ 有 $\sup |g_n|\le C_{b,f}(1+m_1^2)^n$。将 (5) 右侧的 $f$ 换成 $m^{2n} f$ 后满足同样初值、通量和递推，局部上盖由解的连续性和 $f\in L^1(d\rho_X)$。两者相减，按[循环性证明](channel.md#从源的循环性到单磁)中的 $2n$ 次有序积分及阶乘余项得零。这避免为可能奇异的磁质量选逐点归一化。

## 时间平均

对 $a\le u\le b$，取 $r=t+u$，(4)–(5) 给
$$
 \begin{aligned}
  \sqrt{w(t+u)}\,\mathscr I^* e^{-itM}v(t+u)
     &=\int e^{imu} A_\infty(m) f(m)\,d\rho_X(m)\\
     &\quad+\int e^{-im(2t+u)}\overline{A_\infty(m)} f(m)\,d\rho_X(m)
         +O_{a,b,f,X}(t^{-\epsilon}).
 \end{aligned}
$$
左侧的含义为先作用于 $v$，再取径向函数值。第二项的 $[T,2T]$ 时间均值为 $O_f(1/T)$，只用 $m\ge m_0$。第一项为非零紧支有限复测度的 Fourier 变换，在任意开区间上不恒零。用 Jensen 先取时间平均再取 $L^2([a,b],du)$ 平方，得到 (1)。这里没有将第二项的平方平均直接删掉。

[units]: ../../20261211-conformal-locality/disk/inverse.md#选取逆权
