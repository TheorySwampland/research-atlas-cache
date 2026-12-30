# 交叉角矩的两侧首项

沿用[开段角右端 (1)–(4)](production-curve.md)、[低侧主项 (1)–(2)](production-pole.md)及 t13y 的[有限围道 (5)](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/angle-edge.md#a-finite-contour)（research-task@65b7b49）的前提。记两侧的小固定闭能段为 $J_\ell,J_h$，内含 $x(q),w(q)$。可缩小 $q$ 的紧段使这些点始终在内区，且两侧都有[曲率展开 (4)](production-curve.md)。令 $\xi>0$，在每一侧定义
$$
        H_i(\xi,q)
             = \sum_{j=2,4,\ldots} j^2
                     \int_{J_i} e^{j\beta(v,R(q)-\xi,q)} I_j(v)\,dv ,
                         \qquad i=\ell,h .
$$
置
$$
     C_\ell(x)=\frac{8\pi^2}{\sqrt x},\qquad
     C_h(w)=\frac{8\pi^2 r}{\sqrt w},
            \qquad x=U(w),\quad r=\frac4{(x-1)^2}=\frac{(w-4)^2}4 .
$$
则在上述紧段一致有
$$
  \boxed{\qquad
      H_i(\xi,q)\sim
            \frac{\pi C_i(v_i)}{2B_i\sqrt{K_i}}
                      \frac{\xi^{-1/2}}{\log^4(1/\xi)}
                          \qquad(\xi\downarrow0).
             \qquad}
 \tag{1}
$$
这比单侧的幂次下盖多给出常数。在这里只读正权的积分，尚未交换高侧的角级数与单点能量极限。

## 低侧

把 $I_j$ 换为[低段的 $A_j^2/(2\sqrt v)$](production-pole.md)。因 $b_\ell=2\alpha$ 且 $\beta\le b_\ell$，全部误差为 $O(1)$，一致于 $\xi,q$。该稿 (2) 允许在首项中换成
$$
     \frac{8\pi^2 e^{-j b_\ell(v)}}{\sqrt v\,j^2\log^4 j}
$$
至相对趋零，有限多个角的贡献仍有界。写 $u=j\xi,\ y=(v-x(q))/\sqrt\xi$，在 $u$ 正紧段与有界 $y$ 内，(4) 型曲率展开使指数趋于
$-uB_\ell(1+K_\ell y^2)$。在全域有上盖 $-c u(1+y^2)$。和中 $j<\xi^{-1/2}$ 的贡献至多 $C\sum j^{-1/2}=O(\xi^{-1/4})$，因每个能量积分至多 $C/\sqrt j$。在余下区间 $\log(1/\xi)/\log j\le2$，且 $u$ 近零与趋于无穷时可由可积的 $C u^{-1/2} e^{-c u}$ 控制相应网格和。因此
$$
 \begin{aligned}
     \sqrt\xi\log^4(1/\xi)H_\ell(\xi,q)
       &=\frac{C_\ell(x)}2
          \int_0^\infty\!\!\int_{\mathbb R}
                      e^{-u B_\ell(1+K_\ell y^2)}\,dy\,du+o(1)\\
       &=\frac{\pi C_\ell(x)}{2 B_\ell\sqrt{K_\ell}}+o(1).
 \end{aligned}
$$
系数 $1/2$ 只来自正偶网格。积分上盖和展开在给定紧段上一致。

## 两侧的首项必须抵消

用[有限围道矩 (5)](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/angle-edge.md#cancellation-on-the-circle)的 $p=1$，即
$$
         \int_1^{64} X_v(v,z,q)\,D(v,\tau(v,z,q))\,dv .
$$
这枚矩在 $(z,q)$ 近 $(16,10)$ 联合全纯。所引证明在外环、第三切口上都有严格余量，对 $q$ 的复小变动保留，由同一积分及支配即得。沿实 $z<R(q)$ 从小 $z$ 继续，该稿的首次阻挡判据保证此处仍由原积分读出。对每个 $\xi>0$，在 $z=R(q)-\xi$ 可两次求导。导数在 $\xi\downarrow0$ 有共同上盖。

在 $J_\ell,J_h$ 以外，$z=16,q=10$ 时 $\tau(v,16,10)<16/v$，因在 $1<v\le64$ 等号仅发生在二与八。用[全域下盖 (2)](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/angle-edge.md#positive-moments-at-the-first-obstruction)及端段控制，略缩 $q$ 的紧段，即有可积的全纯上盖。相同说法适用于每区内离其对应 $v_i(q)$ 任一固定正距离处，由 (4) 的严格二次余量和有限覆盖。对两段中每个正偶 $j$，一对正负角的系数满足
$$
   \partial_z^2\!\big(2 X_v\cosh(j\beta)\big)
              =j^2 e^{j\beta}\big[X_v \beta_z^2+O(j^{-1})\big].
$$
$X_v$ 在低段严格负、高段严格正，$\beta_z$ 一致正。故低侧的发散迫使高侧同阶发散，且两侧归一后的正量均集中到 $j\to\infty,\ v-v_i(q)\to0$。具体可先选大整数使误差小于各处主项的一半，比较两边之和，再逐步缩小位置误差并增大起算整数。于是
$$
       \frac{H_h(\xi,q)}{H_\ell(\xi,q)}
             =-\frac{X_v(v_\ell,R(q),q)\,B_\ell^2}
                      {X_v(v_h,R(q),q)\,B_h^2}+o(1)
             = r\, (B_\ell/B_h)^2+o(1).
 \tag{2}
$$
这里用[两侧的导数比 (3)](production-curve.md)。再用
$C_h(w)=C_\ell(x)B_\ell/B_h,\ \sqrt{K_h}=\sqrt{K_\ell}/r$，
得 (1) 高侧。特别在 $q=10$，比值趋于 $16$，与[原角矩 (12)](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/angle-edge.md#matching-the-divergent-moments)相合。
