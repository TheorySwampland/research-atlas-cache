# 首态对远面磁窗的推进偶极

Lacia，ising-07。采用[振幅 (1)](amplitude.md)、[传递初值 (4)](../review-heat/profile.md)和 t16x [磁伸缩修正 (1)–(2)](../../20261211-ising-kac-fold/generator/velocity.md)及其候选输入。仍取实际切线 $Y$，$X=Y_{[R]}$，$0<s\le R$。$v_s$ 为单位首态，$b_Y(s)=\ell(Y_{[s]})/g_Y(s)$，$K_X(|x|)$ 为 $X$ 的磁二点，$\partial_i$ 为水平平移导数。记
$$
     m=\frac{s}{R},\qquad
     \mathcal T(G;f)=\frac{\langle G,\xi_Y(f_R)\rangle}
                                     {b_Y(s)g_Y(R)^2} .
$$
各式对光滑紧支实窗使用，常数对切线和半径一致。

## 一枚未平均的首态

对任意固定 $f$，存在统一 $\theta>0$，使
$$
 \boxed{\begin{aligned}
    \mathcal T(v_s;f)
              &=\int K_X(d)f(x)\,d^2x+O_f(m^\theta),\\
    \frac{\langle v_s,V_Y(f_R)\rangle}{b_Y(s)g_Y(R)^2}
              &=-\frac12\int d K'_X(d) f(x)\,d^2x + O_f(m^\theta),
                       \qquad d=|x|.
 \end{aligned}}                                                     \tag{1}
$$

说明如何从首态平均的上盖到 (1)。取实偶核 $a=(1-\Delta)^{-4}\delta_0$。由
$$
     a(x)=\frac16\int_0^\infty t^3 e^{-t}
                          (4\pi t)^{-1}\exp(-|x|^2/(4t))\,dt
$$
可见 $a$ 及一阶导数有指数尾，故[振幅 (1)](amplitude.md)中允许此窗，可由光滑紧支窗按给出的范数逼近。令 $f^*=(1-\Delta)^4 f$，则 $a*f^*=f$。在同一份面记录内，
$$
     \mathcal T(v_s;f)
          =\left\langle \frac{T_R(a)v_s}{b_Y(s)},\xi_X(f^*)\right\rangle.
$$
这是平移协变和 $a$ 偶性。以 $\xi_X(a)$ 代替第一槽，误差 $O(m^\theta)\|\xi_X(f^*)\|$，得首行。第二行完全相同，将第二槽换成 $V_X(f^*)$，利用伸缩修正稿的平移协变、长度换元、紧支窗上盖及对磁腿的配对。积分核在原点局部可积，由滑动幂、正谱的 Laplace 表示及 $|dK'_X(d)|\le C K_X(d/2)$。证明中只用同一切线内的内积，无需先假设 $V$ 在变化切线上有强连续性。固定支撑时，余项常数受 $f$ 的至多八阶导数一致上盖控制。

## 远端的斜率

以下 $f$ 的支撑与原点有正距。用 $J_i$ 表自伴推进，$A=A_Y$。有
$$
 \boxed{\begin{aligned}
   \frac{R^2}{s}\mathcal T(A v_s;f)
            &=\lambda_s\int K_X(d) \frac{f(x)}{d^2}\,d^2x
                                                        +O_f(m^\theta),\\
   \frac{R}{s}\mathcal T(J_i v_s;f)
            &=\lambda_s\int K_X(d)\frac{x_i f(x)}{d^2}\,d^2x
                                                        +O_f(m^\theta),\\
   R\mathcal T(\partial_i v_s;f)
            &=-\int K'_X(d)\frac{x_i f(x)}{d}\,d^2x+O_f(m^\theta).
 \end{aligned}}                                                     \tag{2}
$$
以 $F_s(t;h)=\langle v_s,P_t\xi_Y(h)\rangle$ 记，另有
$$
 \boxed{\qquad
    \frac{R^2\,\partial_t^2 F_s(0+;f_R)}{b_Y(s)g_Y(R)^2}
                   =\int K'_X(d)\frac{f(x)}d\,d^2x+O_f(m^\theta).
       \qquad}                                                       \tag{3}
$$
第二阶使用右导数的右差商，未假定 $v_s\in\operatorname{Dom}A^2$。

确实令 $f_m=f/(m^2+d^2)$，按[传递初值 (4)](../review-heat/profile.md)第一行，
$$
        (R^2/s)\mathcal T(A v_s;f)=\lambda_s\mathcal T(v_s;f_m).
$$
由推进配对 $J_i P_t \xi_Y(h)= A P_t\xi_Y(x_i h)-tP_t\xi_Y(\partial_i h)$，取 $t\downarrow0$，可将推进移至首态，得 $(R/s)\mathcal T(J_i v_s;f)=\lambda_s\mathcal T(v_s;x_i f_m)$。水平平移的导数给 $R\mathcal T(\partial_i v_s;f)=\mathcal T(v_s;\partial_i f)$。$f_m$ 与 $f/d^2$ 在各固定阶相差 $O_f(m^2)$。取 $\theta<1$ 代入 (1)，得 (2)。

记 $\mathcal B h=-\operatorname{div}(x h)$。按同一传递初值的第二行，(3) 左侧等于
$$
    m^2\lambda_s^2\mathcal T\left(v_s;\frac{f}{(m^2+d^2)^2}\right)
      +2\mathcal T(v_s;\mathcal B f_m)
      +2\frac{\langle v_s,V_Y((f_m)_R)\rangle}{b_Y(s)g_Y(R)^2}.
$$
第一项 $O_f(m^2)$，第二项的首项由分部为 $2\int dK'_X(d) f_m$，末项恰扣去一半。证 (3)。

## 可以看见的推进差

合并 (2) 得
$$
 \boxed{\quad
       \frac{R}{s}\mathcal T((J_i-s\partial_i)v_s;f)
         =\int\big(\lambda_s K_X(d)+d K_X'(d)\big)
                        \frac{x_i f(x)}{d^2}\,d^2x+O_f(m^\theta).
       \quad}                                                       \tag{4}
$$
若在**一条**固定轨道和**一个**固定 $s$，(4) 左侧对每个此类 $f$ 及某一轴在全部 $R\to\infty$ 时趋零，则该轨道的每一无穷远聚点 $X_*$ 都有 $K_{X_*}(d)=d^{-\lambda_s}$。先沿会聚子列以分部转移导数，(4) 右边给出开半轴上的分布常微分方程，再用 $K_{X_*}(1)=1$。因而若同一轨道两个半径都满足该弱条件，它们的首谱点相同。若该条件成立于每个正半径，则 $\lambda_s$ 沿轨道恒定。若还要求对**全部**实际切线在 $s=1$ 的收敛一致，由换单位及任取 $Y=X_{[1/R]}$，每一条实际切线本身已有纯幂二点，指数等于本条轨道的首谱点。

这里尚未消去 (4) 的左侧。即使消去，该推导也只锁定了二点函数和首谱点。它没有把有号高阶读数对推进差的配对一起消去。
