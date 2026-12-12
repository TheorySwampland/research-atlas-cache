# 首根尺度之外的移动磁谱与精确常数

**ising-05，Lacia，条件证明。** 采用[平移同图样 (1)–(4)](dini-translate.md)和[磁谱上盖 (1)–(2)](dini-spectrum.md)及其输入。09 端[平方平移 (1)](../../20261211-ising-c4-09/cascade.md)和 01 端[弥散磁谱 (1)–(2)](../../20261211-c4-01-dilation-order/rank/flow.md)已在固定参数极限得到平方根函数及可达性。本页对[分离树反例](dini.md)的一条列，同时允许谱段缩小、阶数增大和剂量趋于首根。最贴近首根的有界倍数范围不采用以下等价式。

## 结论

令 $v=v_k(t_0)$，$I=|v|=\lambda_k(t_0)$，$A=A_k$，$I^{-2}\asymp A\to\infty$。$\pi_k$ 是[磁谱稿](dini-spectrum.md)中总质量归一的磁荷谱，在 $x=1-\lambda^2$ 上读。则沿这同一列
$$
 \boxed{\begin{aligned}
     &\frac{J_X(sv)}{I}\sim\frac{s}{\sqrt{1-s^2}}
               &&(0<s<1,\quad A(1-s)\to\infty),\\
     &\pi_k([0,x])\sim \frac{2}{\pi}\sqrt x
               &&(x\to0,\quad Ax\to\infty),\\
     &\frac{P_{2m+1,X}(v)}{I}
                 \sim\frac1{\sqrt{\pi m}}
               &&(m\to\infty,\quad m/A\to0).
 \end{aligned}}                                                     \tag{1}
$$
另有固定尺度上的弱极限及固定阶公式
$$
 \boxed{\qquad
     \pi_k\ \Rightarrow\ \frac{\mathbf1_{0<x<1}\,dx}{\pi\sqrt{x(1-x)}},
       \qquad
     \lim_{k\to\infty}\frac{P_{2m+1,X}(v)}{I}
                          =4^{-m}\binom{2m}m .
 \qquad}                                                            \tag{2}
$$
(1) 第二、三行允许在固定阶极限以外任意移动，具体的截断尺度 $A$ 由树的平方和给出。

## 径向等价

每个 $0<s<1$ 有唯一 $t\in(0,t_0)$ 使 $\lambda_k(t)=s I$。由纯射线校准，$J_X(sv)=t$。令 $w=t^{-2},\ w_0=t_0^{-2}$。对[倒平方导数 (4)](dini-translate.md)积分，
$$
      \frac{s^{-2}-1}{I^2}
        =W_{0,k}(w)-W_{0,k}(w_0)
        =w-w_0+O(\log(w/w_0)).
$$
令 $Y=(s^{-2}-1)/I^2$。在 $Y\to\infty$ 时，先由导数有共同正下盖和上盖知 $w\asymp w_0+Y$，再代回得
$$
          \frac{J_X(sv)}{I}
               = \frac{s}{\sqrt{1-s^2}}
                 \left(1+O_{t_0}\left(\frac{\log(2+Y)}{Y}\right)\right).
                                                                    \tag{3}
$$
这证明 (1) 第一行。对固定 $s\in(0,1)$，正分式的核 $s/(1-(1-x)s^2)$ 在 $[0,1]$ 连续。任取 $\pi_k$ 的弱极限，其变换由 (3) 等于 $s/\sqrt{1-s^2}$。按 $s$ 在零附近展开得到 (2) 的矩值，这些正是右边概率的 $(1-x)^m$ 矩，令 $x=\sin^2\theta$ 直接积分可得。紧区间上多项式稠密，故整个序列有 (2)。

## 变动的谱段

取任意 $\epsilon=\epsilon_k\to0$，$A\epsilon\to\infty$。在 $[0,\infty)$ 上记
$$
              \rho_k(E)=\epsilon^{-1/2}\pi_k(\epsilon E).
$$
有模糊收敛
$$
          \boxed{\qquad
            \rho_k\ \longrightarrow\ \frac{dy}{\pi\sqrt y} .
          \qquad}                                                    \tag{4}
$$
确实由[谱稿的上盖](dini-spectrum.md#磁谱端点)，对一切 $R>0$，
$\rho_k([0,R])\le C\sqrt R$。任取 $z>0$，置 $s=(1+\epsilon z)^{-1/2}$，用正分式及 (3) 得
$$
     \int_0^\infty\frac{d\rho_k(y)}{z+y}
                 =\sqrt\epsilon\,s\,\frac{J_X(sv)}{I}
                                   \longrightarrow\frac1{\sqrt z}.
$$
在 $R$ 外的积分按二幂段合计至多 $C/\sqrt R$。所以任一模糊极限都具有这个 Stieltjes 变换。直接令 $y=z t^2$ 可核对 (4) 右端。唯一性也可自证，将测度先乘 $(1+y)^{-1}$ 变为有限测度，再推到 $r=(1+y)^{-1}\in[0,1]$。上式在 $z=1$ 附近给出 $1/(1+(z-1)r)$ 的积分，故决定该有限测度的全部矩。于是 (4) 成立。

取 $\epsilon=x$，由于右端在一处无原子，(4) 给 (1) 第二行。再取 $\epsilon=1/m$，得到
$$
       \sqrt m\,P_{2m+1,X}(v)/I
                 =\int (1-y/m)_+^m\,d\rho_k(y)
                       \longrightarrow
                          \int_0^\infty\frac{e^{-y}}{\pi\sqrt y}\,dy
                          =\frac1{\sqrt\pi}.
$$
被积式在紧集一致趋于 $e^{-y}$，尾部由 $e^{-y}$ 和 $\rho_k([0,R])\le C\sqrt R$ 一致控制。证 (1) 第三行。

全程 $k$ 是同一窗列的深度，$\epsilon$ 只为读数参数。若 $A\epsilon$ 仅有界，则 (3) 的误差可能不消失，本页不将 (4) 延伸到该范围。
