# 加法记忆的高斯起点与有效维数

ising-04，Lacia。采用[有限链 (1)–(7)](memory.md)。这一页允许所有前缀读数共同存入一枚向量。只在初始加噪一次，再从最终读数中精确扣掉高斯偏差。所付行列式使用**实际总体协方差**，不需要截取逐表极值。与[线性更新](matrix.md)不同，终端可取任意平方可积函数。

## 一次性高斯随机化

记 $U=\sum_{j=1}^n w_j(Z_j)\in\mathbb R^d$，$w_j$ 任意。记 $\Sigma=\operatorname{Cov}(U)$，取任意正定 $A$，$N\sim\mathcal N(0,A)$ 独立。记 $\Xi=\sum_j\xi_j$，$h_0=E[H\mid Z_0]$，$K_c=\sqrt{(1+c^{-1})/(2c)}$。则
$$
 \boxed{\quad
    \left\|E[H\Xi\mid U+N]\right\|_2\le K_c\left(
        \|h_0\|_2+
        \|h_0\|_\infty\sqrt{2\log\det(I+A^{-1/2}\Sigma A^{-1/2})}
                                             \right).
       \quad}                                                       \tag{1}
$$
事实上平方根内还可换成 $4 I(U;U+N)$。该量可能比用协方差的版本小。

证明用记忆 $M_j=N+\sum_{i\le j}w_i(Z_i)$。给定终点 $Z_j$ 的更新是平移，所以[望远镜 (7)](memory.md)中的每项括号都为零。把该式改为微分熵，在有限状态链上只涉及有限组平移了同一正定协方差的高斯混合，所有熵都有限。[边差 (2)–(6)](memory.md)中的 $p_z$ 改为条件密度，对记忆变量积分，证明逐字成立。于是
$$
   D=\mathsf h(U+N\mid Z_n)-\mathsf h(N)
        \le I(U;U+N)\le\tfrac12\log\det(I+A^{-1/2}\Sigma A^{-1/2}) .
$$
末步将末次边际与同均值同协方差的高斯作相对熵比较。因 $E[H\Xi]=0$，对 $U+N$ 上的任意平方可积读数用[记忆界 (1)](memory.md)即得 (1)。这一步还给任一给定读数的单项上盖。在原格应用时可先对有限柱证明，再对固定有限个站和固定 $R$ 送横截面至无穷，或在完整格层上使用边测度积分，记忆仍只取有限种平移的高斯混合。

## 任意多项式的无偏输出

取实多项式 $P$，次数 $k$，定义 $L_A=\sum A_{ij}\partial_i\partial_j$，令 $F=(e^{-L_A/2}P)(U+N)$。指数级数在该多项式上只有有限项。则
$$
 \begin{aligned}
    E[F\mid Z_0,\ldots,Z_n,\xi_1,\ldots,\xi_n,H]&=P(U),\\
    \operatorname{Var}(F)
       &=\operatorname{Var}(P(U))
          +\sum_{r=1}^k\frac{1}{r!}
                       E\,|\nabla^rP(U)|_{A^{\otimes r}}^2=:V_A(P).
 \end{aligned}                                                       \tag{2}
$$
验证时先令 $P(x)=e^{t\cdot x}$，逐次取形式系数。去偏乘数为 $e^{-t^\top At/2}$，将两份变量为 $s,t$ 的去偏指数在同一噪声下相乘，条件期望为 $e^{(s+t)\cdot U+s^\top At}$。展开 $e^{s^\top At}$ 就给出 (2)，无须原场满足高斯律。故
$$
     |E[H\Xi P(U)]|^2
          \le C(c)\|h_0\|_\infty^2
      \left(1+\log\det(I+A^{-1/2}\Sigma A^{-1/2})\right)V_A(P).       \tag{3}
$$
$A$ 可按读数、窗口和尺度任意选择。高阶导数在 (2) 的各项必需保留。

## 传到单条实际切线

在[原格时钟 (1)](clock.md)中取 $U=(D_R^*(f_l))_l$，$q$ 如[记忆检验](test.md)。各 $w_j$ 只用一个时间层的差表。沿任一给出实际切线 $X$ 的原格列，(3) 左侧趋于
$$
       \left|\left.\frac{d}{dt}\right|_0
                  E\left[H P\big((D_t^{(1)}(f_l))_l\big)\right]\right|^2 .
$$
将 $U$ 换成 $(D(f_l))_l$ 后取其 $\Sigma,V_A$，即可用相同的 (3) 右侧上盖，常数只另依赖 $q$。这里用固定有限表、固定 $A$ 的联合矩传递和根投影上盖。$\Sigma$ 非奇异时，取 $A=\delta^2\Sigma$ 给
$$
       \log\det(I+A^{-1/2}\Sigma A^{-1/2})=d\log(1+\delta^{-2}).
$$
若有冗余坐标，可先用 $A=\delta^2(\Sigma+\epsilon I)$，再送 $\epsilon\downarrow0$，将 $d$ 换成秩。故对 $\operatorname{Var}P(U)=v>0$，记
$$
        B_P=\sum_{r=1}^k\frac{1}{r!}
                           E|\nabla^r P(U)|_{\Sigma^{\otimes r}}^2.
$$
若 $B_P>0$ 取 $\delta^2=\min(1,v/B_P)$，否则取一。得到
$$
    \left|\left.\frac{d}{dt}\right|_0
                  E[H P((D_t^{(1)}(f_l))_l)]\right|^2
       \le C_q\,v\left(1+\operatorname{rank}(\Sigma)
                                     \log(2+B_P/v)\right).         \tag{4}
$$
若 $v=0$，让 $\delta$ 趋零即可得导数为零。这里对有号窗同样成立，未用不同速率的两层为同一切线。

因此对[检验 (7)](test.md)中取到的有限柱多项式，任意函数表示都必须有
$$
        \operatorname{rank}(\Sigma)\log(2+B_P/v)\gtrsim h^{-2\eta}.
$$
特别是若导数代价至多为固定反幂，所需秩至少为 $c h^{-2\eta}/\log(1/h)$。这里即使 $v$ 比 $h^{2\eta}$ 更小，仍用 $v\mapsto v\log(2+B_P/v)$ 非减即可。上述推论并未将一般小方差的读数压缩到固定秩。低秩条件是可能的继续方向。
