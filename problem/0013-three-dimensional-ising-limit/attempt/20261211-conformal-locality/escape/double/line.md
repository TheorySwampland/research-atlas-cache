# 归一双迹在整条线段上的读数

采用[归一递推 (1)](normal.md)、[联合估计 (1)](control.md)、[分离调和矩 (1)–(5)](../../midpoint/harmonic.md)、[单条线段 (1)](../../light/single.md)、12 [截锥压力 (1)](../../../20261212-ising-12-scale-flow/pressure.md)和对应候选输入。以下适用于原题任一实际切线。关键是对磁二点的**对数**作过去积分。

记 $x_0=\log r$，$\partial=d/dx_0$，$f(x_0)=\log K_X(e^{x_0})$。用[全角修正](../far/point.md#任意切线上的显式修正)的 $k(l)=2/\sqrt{e^{2l}-1}$、$G(v,p)=\min(v(1-p),(1-v)p)$ 及 $\lambda(v)=v(1-v)$，置
$$
 \begin{aligned}
      E_f(r,v)&=\frac1{4\pi}\int_0^\infty k(l)\int_0^1
                 \frac{G(v,p)}{\lambda(p)}
                     f''\big(x_0-l+\tfrac12\log(4\lambda(p))\big)dp\,dl,\\
      Q_X(r,v)&=\frac{P_X(r,v)}{K_X(r)}+E_f(r,v),\\
      Z_X(r,v)&=\left(1-(v-\tfrac12)\partial_v\right)\partial Q_X(r,v)
                                         -\lambda(v)\partial_v^2 Q_X(r,v).
 \end{aligned}
$$
本页 $Z_X$ 是线段函数，区别于 12 的复热参数压力。$Q_X$ 关于中点对称，端点为零。则
$$
 \boxed{\begin{aligned}
     4Q_X(r,1/2)&= D_X(r/2),\\
      \int_0^1(v-1/2)^n Z_X(r,v)\,dv
             &=\frac1{2 r^2}\iint (p_u-p_x)^2\,U_c(x,u;y)\\
       &\hspace{3em}\cdot\int_0^1
          \left(\frac{(1-s)p_x+s p_u}{r}\right)^n ds\,d^3x\,d^3u ,
                          \qquad n=0,1,\ldots .
 \end{aligned}}                                                     \tag{1}
$$
$D_X$ 是 12 截锥压力，$U_c,p_x,p_u$ 和双积分顺序同[归一双迹稿](normal.md)。右端的 $p_x,p_u$ 是复零向量下的欧氏投影。仅对多项式权使用第二行，不能直接以复自变量代替中点的 Dirichlet 核。

## 过去修正的两份表示

$f'$ 及其任意固定阶导数有统一上盖，直接用磁质量 Laplace 公式和严格滑动幂。因而 $E_f$ 和其半径导数在角端点至多为 $C\lambda(v)(1+|\log\lambda(v)|)$，一阶角导数为 $O(1+|\log\lambda(v)|)$，二阶为 $O(\lambda(v)^{-1})$。$P_X/K$ 及其半径导数的零、一、二阶角导数分别至多为 $C_j\lambda^{\nu-j}$，可取 $\nu=(1-\delta_+)/2>0$，由[单条线段式](../../light/single.md#可逆性)和右半面热波上盖在固定比例复盘求导。各估计先在单位半径核对，再用变换单位。特别 $Z_X$ 可积，以下端点分部合法。

有
$$
         4E_f(r,1/2)
                = f'(x_0)-\frac1\pi\int_0^\infty k(l)f'(x_0-l)dl .
                                                                    \tag{2}
$$
确实将内层积分换元 $4\lambda(p)=e^{-2t}$ 且合并两根，权 $G(1/2,p)/\lambda(p)$ 给 $(g_0(t)-1)dt$，其中 $g_0(t)=(1-e^{-2t})^{-1/2}$。由[角递推卷积](moment.md#一次递推)有 $k*g_0=\pi$ 于正半轴，故 $k*(g_0-1)=\int_t^\infty k$，对 $f''$ 作一次分部即得 (2)。这正是 12 的 $I(r/2)-2L(r/2)$，证明 (1) 首式。

令 $L_0=f'$，对偶数 $\ell\ge2$ 递推
$$
       L_\ell=\frac{\ell-1}{4}(\partial+\ell-1)^{-1} L_{\ell-2},
      \qquad
      (\partial+c)^{-1}A(x_0)=\int_0^\infty e^{-ct}A(x_0-t)\,dt .
$$
对任意中点对称、两端为零的多项式 $H(v)=\sum h_\ell(v-1/2)^\ell$ 有
$$
     \int_0^1 -H''(v) E_f(r,v)\,dv=\sum h_\ell L_\ell(x_0).         \tag{3}
$$
可在[角递推卷积](moment.md#一次递推)中把 $F$ 换为 $f$。为避免从负无穷端单独积分 $f''$，置
$$
   g_\ell(t)=(1-e^{-2t})^{(\ell-1)/2},\qquad
      a_\ell=\frac{4^{-\ell/2}}{\pi} k*g_\ell\quad(t>0).
$$
用 $4\lambda(p)=e^{-2t}$ 换元，(3) 左侧等于 $(\sum h_\ell a_\ell)* f''$。$a_0=1$，$\ell\ge2$ 时 $a_\ell(0)=0$，
$(\partial_t+\ell-1)a_\ell=(\ell-1)a_{\ell-2}/4$。故在正半轴 $a_\ell$ 趋于 $2^{-\ell}$ 且有指数余量。由 $H(0)=0$，组合核在无穷端指数衰减。将各 $a_\ell$ 在负半轴延为零，分布导数满足 $a_0'=\delta_0$、$a_\ell'*f'=L_\ell$，对组合核分部即得 (3)。

## 从递推恢复线段

取 $B_\ell$ 如[归一双迹稿](normal.md)，$R_\ell=B_\ell-L_\ell$，则 $R_0=0$。用[分离调和矩 (1)](../../midpoint/harmonic.md#结论)和[逐条切线的端点消去](../length/README.md#中点读数的另一份逼近)，
$$
      \int_0^1-H''(v)\frac{P_X(r,v)}{K_X(r)}\,dv
                         =-\sum h_\ell B_\ell(r).
$$
确实先在 $\lambda(v)^j$ 上使用，实空间权为相应的复零方向调和多项式。$B_\ell$ 的常数项因 $\sum h_\ell 2^{-\ell}=0$ 消失。合并 (3)，再取 $H(v)=(v-1/2)^\ell-2^{-\ell}$，得
$$
     R_\ell=\ell(\ell-1)\int_0^1(v-1/2)^{\ell-2}Q_X(r,v)dv ,
     \qquad
        (\partial+\ell-1)R_\ell-\frac{\ell-1}4 R_{\ell-2}=J_\ell^c .
                                                                    \tag{4}
$$
因此在 $t=v-1/2$、$n=\ell-2$ 下，
$$
     \frac{J_\ell^c}{\ell-1}=\int_0^1
       \left[(n+2)t^n\partial Q_X
              +\partial_v^2\big((t^2-\tfrac14)t^n\big)Q_X\right]dv
                    =\int_0^1 t^n Z_X(r,v)dv .
$$
最后的分部使用两份端值和 $\lambda\partial_v Q_X$ 的端值均为零。再将
$(p_u^{\ell-1}-p_x^{\ell-1})/(\ell-1)$ 写成沿两迹连线的一次积分，得到 (1) 次式。奇数 $n$ 时右侧对 $x,u$ 同时反演为奇，可先在同一对称截断中取零，左侧由中点对称为零。

特别地，不要求任何短距固定点就有
$$
   2\int_0^1Q_X(r,v)\,dv
                      =\int_0^\infty e^{-s} J_2^c(r e^{-s})\,ds .    \tag{5}
$$
这是 (4) 在 $\ell=2$ 的有界全轨道解。右端由[联合估计 (1)](control.md)控制，所得上盖只含一份过去积分和按对数尺度指数衰减的迹二点权。
