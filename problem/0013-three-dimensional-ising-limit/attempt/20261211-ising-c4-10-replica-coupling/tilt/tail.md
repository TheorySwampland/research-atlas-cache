# 远端磁荷的指数混合尾比较

ising-c4-10 内部 tilt。采用[射线稿 (1)–(3)](ray.md)、[加性误差稿](envelope.md)的记号和候选输入，另用 09 端[有限图虚源 (7)](../../20261211-ising-c4-09/radius.md#逐阶上盖)、[网格传递 (1)](../../20261211-ising-c4-09/limit.md)与 t13s 的[三标总质量 (1)](../../20261211-tangent-uniqueness/rigidity/vertex.md)。本稿可在体窗或面窗上使用。这里不使用射线稿中特属于平面伸缩的符号。未独立核验上游输入。

## 尾与势

对任一实际切线 $Z$ 的任意固定正倍数，仍用 $Z$ 为下标。令 $f$ 为非负有界紧支窗，允许可测。沿用射线稿 $p_{Z,f}$ 和 $P_{Z,f}$，写
$$
 \begin{aligned}
   D_Z(f,u)&=|f|-P_{Z,f}(u)=\sum_j a_j e^{-u/\lambda_j},
            & \lambda_j&=r_j^{-1},\\
   U_Z(f;x)&=\iint K_Z(D(x,y,z))f(y)f(z)\,dy\,dz,
            & E_Z(f)&=\int f(x)U_Z(f;x)\,dx,\\
   \rho_Z(f)&=\sup_{0\le h\le f,\ |h|>0} E_Z(h)/|h| .
 \end{aligned}                                                       \tag{1}
$$
$D(x,y,z)$ 表欧氏直径，$D_Z(f,u)$ 是未归一尾质量。$f=0$ 时各量为零。紧支可测窗由有共同有界紧支包络的近似传递，二点在面及体局部可积，故均方收敛，Wick 与远端一次范数界给固定实、复倾斜的分子分母收敛。正实部与指数混合表示亦可直接由格上逼近得到。非零时 $0<\rho_Z(f)<\infty$。由 09 端所引输入，
$$
      \lambda_j\le C\rho_Z(f),\qquad
      \sum_j a_j\lambda_j\asymp E_Z(f).                             \tag{2}
$$
确实 $\lambda_j$ 不超过首根倒数平方，第二项是 $-[t^3]L_Z(tf)$。这里和下文均不需要每个 Lee–Yang 根实际出现于混合中。

**结论。** 若两枚实际切线在所用单位下有 $K_Y(r)\le M K_X(r)$ 对全部 $r>0$，$M>0$，则存在模型常数 $C,c>0$ 使
$$
 \boxed{\quad
     D_Y(f,u)\le C D_X(f,c u/M)
         \le C \exp\!\left[-\frac{c u}{2C_1 M\rho_X(f)}\right]
                     D_X(f,c u/(2M)).
       \quad}                                                       \tag{3}
$$
第二式假设 $f\ne0$，$C_1$ 是 (2) 中的上界常数。[下一稿](order.md)会去掉第一式最外面的常数 $C$，代价是再调横轴的一个正常数。所有比较都允许两条切线及其场单位各自选取。

## 加一枚非负方向时的尾

[射线稿 (2)](ray.md#对实窗的变分)给出一个以位置为参数的概率核 $\gamma^Z_{x,f}$，
$$
  D L_Z(\sqrt v f)[h]
    =\int h(x)\!\int_0^\infty e^{-vu}d\gamma^Z_{x,f}(u)\,dx .
$$
可以先在可数有界盒上将 $h\mapsto\Gamma_f[h]$ 对位置解体，再拼接各盒。这里允许零点原子。对非负 $h$ 且 $f\le g$，
$$
             \Gamma_f[h]([0,u])\ge\Gamma_g[h]([0,u])\quad(u>0).
                                                                    \tag{4}
$$
证明在有限图上，用 t13t [删除稿 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)的协方差公式对第三个站场求导。在实场 $\sqrt v f$，
$$
  -\frac{\partial_{h_z}\operatorname{Cov}_h(\sigma_x,\sigma_y)}
               {\sqrt v}
     =2 G(x,y)\, E^{xy,\varnothing}
          \left[e^{-2 A_K(\sqrt v f)}
            \frac{m(z;\sqrt v f)-m_{\setminus K}(z;\sqrt v f)}{\sqrt v}\right].
$$
这里 $h$ 在偏导内表示外场表。右边完全单调，由[射线稿 (6)](ray.md#第一项的完全单调性)，删去带源站时，可先补回无键、有原场的孤站再单独去掉该站场，后一差除以 $\sqrt v$ 后是零或 $\tanh(\sqrt v f_z)/\sqrt v$，同样完全单调。沿 $f$ 到 $g$ 的正线段积分后传极限，得到
$$
       \big(D L_Z(\sqrt v f)[h]-D L_Z(\sqrt v g)[h]\big)/v
$$
完全单调。除以 $v$ 对应累积积分，Laplace 唯一性先给 (4) 几乎处处，再由右连续给全部阈值。

沿非负源线段的 Laplace 变换积分给测度恒等式。因此对 $f\ge h\ge0$，
$$
 \begin{aligned}
 D_Z(f,u)-D_Z(f-h,u)
    &=\int_0^1 \Gamma_{f-\theta h}[h]((u,\infty))\,d\theta\\
    &\le \int h(x)\gamma^Z_{x,f}((u,\infty))\,dx .
 \end{aligned}                                                       \tag{5}
$$
同一式与 (4) 给 $D_Z(f+g,u)\ge D_Z(f,u)+D_Z(g,u)$。还给出 $P_{Z,f}$ 和 $D_Z(f,\cdot)$ 在正源次序下均非减。累积函数在此通过测度积分计算，未假设每一位置、每一阈值均有形状导数。

## 一枚位置的虚场上盖

省略 $Z$。若 $V$ 服从 $\gamma_{x,f}$，则对几乎处处 $x$，
$$
      E V\asymp U(f;x),\qquad
      E e^{s V}\le C\exp(C s U(f;x))
                      \quad(0\le s\le c_0/\rho(f)).                \tag{6}
$$
第一式从 $-D^3L(0)[f,f,h]/2$ 的混合核得出，用上述三标总质量比较。为说明第二式，对任意固定紧支非负 $h$，在有限格上对 $D L(i\sqrt s f)[h]$ 的截断协方差使用 09 端虚源稿 (7)。该稿的 $D(f)^2$ 对应这里的 $\rho(f)$，用最大范数和二幂取整。其格源取 $u_n\int_{\mathrm{胞}} f$。有限阶 Taylor 上盖的两个端点分别为当前受扰站与远站，两端的指数权分别不超过
$$
              e^{C s U_{\rm lat}(f;x)},\qquad
              e^{C s U_{\rm lat}(f;o)} .
$$
这里 $U_{\rm lat}$ 用格上二幂三点核和格源，因该稿 $P_x(n;h)$ 的每对位置按包住两点与 $x$ 的全部放大盒求和，可由滑动幂的几何和给出此上盖。有限图二点前因子为 $C q_{n(x,o)}$，对充分远的远站和固定受扰盒，与归一所用的无限格二点之比一致有界。先自由耗尽再令远站趋无穷时，第二端势趋零。

按 09 端[网格传递](../../20261211-ising-c4-09/limit.md#传到切线含质量退化的子窗)的证明，格上三次能量与子窗质量的最坏比值上极限至多 $C\rho(f)$。同一传递给当前点位的 $U_{\rm lat}(f;x)\le C U(f;x)+o(1)$，在固定紧集上一致。具体地，在直径大于 $\delta$ 的部分用连续截断和二点核分离一致收敛，不改变各格胞中 $f$ 的积分；直径小于 $2\delta$ 的部分由统一密度上盖和 $2b<2$ 给出 $o_{\delta\downarrow0}(1)$ 的上极限。因而对固定 Taylor 阶数，乘 $h$ 的站权并按远端磁荷单位还原，即得 (6) 第二式积分后的上盖。各阶系数为 $\Gamma_f[h]$ 的正矩除以阶乘，由零点右导数及单调收敛得出。系数逐阶传递只需固定窗矩的格极限。再把阶数送到无穷，按非负 $h$、可数 $s$ 与单调性取共同版本，即得 (6)。这不要求在虚源极点上作任何比较。

由 (6) 取 $s=c_0/(\rho+U)$ 得 $E V^2\le C(\rho+U)^2$。故存在模型常数 $c_2,c_3>0$，
$$
     U(f;x)\ge \rho(f)
            \quad\Longrightarrow\quad
                \gamma_{x,f}((c_2 U(f;x),\infty))\ge c_3.          \tag{7}
$$
这用二次矩下界。把局部尾还原到 (1) 时，[射线稿 (3)](ray.md#对实窗的变分)给
$$
 \int f(x)\gamma_{x,f}((a,\infty))\,dx
        =D_Z(f,a)+2a p_{Z,f}(a)\le C D_Z(f,a/2).                    \tag{8}
$$
最后一项用 $(1+2w)e^{-w}\le C e^{-w/2}$。因此即使单点势很大，位置总质量也可以由稍早的混合尾控制。

## 依次取出能量较大的子窗

从 $v_1=f$ 起，设 $r_j=\rho_X(v_j)>0$，取 $0\le h_j\le v_j$ 使
$$
                 E_X(h_j)\ge \tfrac12 r_j |h_j|,\qquad |h_j|>0 ,
$$
令 $v_{j+1}=v_j-h_j$，余窗为零时即停。若无限进行则 $r_j\downarrow0$ 且 $|v_j|\to0$。事实上 $|h_j|\to0$，而 $0\le h_j\le f$ 时 $E_X(h_j)/|h_j|\to0$。先截小直径，代价由共同有界紧支上盖且先积另两个位置控制，再对大直径用 $O_\delta(|h_j|^2)$。若剩余窗非零，其能量与质量之比将给 $r_j$ 统一正下界，矛盾。

按 (2)，$h_j$ 的权 $a_k$ 有至少固定正比例的质量位于 $\lambda_k\ge c_4 r_j$。于是
$$
   D_X(h_j,a)\ge c_4 |h_j| e^{-a/(c_4 r_j)} .                        \tag{9}
$$
常数 $c_4$ 可同时取得充分小。由于 (5) 的超可加性，任意一批这些尾的和都由 $D_X(f,a)$ 上盖。

证明 (3)。置 $T=u/M$。固定一枚小常数 $\delta>0$，使 (6) 右边的指数常数乘 $\delta$ 至多 $1/2$。先将所有 $r_j\ge\delta T$ 的子窗取出。这些项在 $D_Y(f,u)$ 中的成本至多其质量之和，由 (9) 及超可加性至多 $C D_X(f,cT)$，其中 $c>0$ 可任意缩小。若已取完，证明结束。

把刚剩下的窗记为 $v$，故 $\rho_X(v)<\delta T$。在区域 $U_X(v;x)>\delta T$ 上，(7)–(8) 保证其 $v(x)dx$ 质量至多 $C D_X(v,c_2\delta T/2)$。在 (5) 中对余下全部步骤的该区域贡献合计不超过这份质量。其它位置上对以后每个 $j$ 均有
$$
             U_Y(v_j;x)\le M U_X(v;x)\le\delta u,\qquad
                         \rho_Y(v_j)\le M r_j .
$$
在 (6) 取 $s=c_0/(M r_j)$，由指数 Markov 不等式
$$
       \gamma^Y_{x,v_j}((u,\infty))\le C e^{-c_0 T/(2r_j)} .
$$
故按 (5) 此区域第 $j$ 步的成本至多 $C |h_j| e^{-c_0 T/(2r_j)}\le C' D_X(h_j,cT)$，只须 $c\le c_0c_4/2$。用 (9) 后的求和结论，余项由 $|v_j|\to0$ 去掉。再令 $c\le c_2\delta/2$，三部分便全部得到 (3) 首式。末式直接按 (2) 的支撑界逐项比较。
