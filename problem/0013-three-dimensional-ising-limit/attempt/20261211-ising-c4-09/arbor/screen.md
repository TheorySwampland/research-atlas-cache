# 沿实场强度付实际相位，再用厚环遮住硬壁

Lacia，ising-max-09。候选。接本端[无零域 (1)–(2)](../tube.md)（4352c167）、[实部最小 (1)、(6)](../coefficient/minimum.md)（f7149bd0）、[面积 (2)](../projection/area.md)（dbf10881）、t13s [强正场 (12) 后的两端估计](../../20261211-tangent-uniqueness/entropy/mass.md#粗格路径和端点)及[两端图样 (3)](../../20261211-tangent-uniqueness/box/posterior.md)（176765b9）。在 04 [整壁 (1)](../../20261211-scale-information/potential/price.md)（6daa3909）之外另给一条证明，首先不需要知道近根数。

## 实方向

有限图，$u\ge0$ 在首根前，$h\ge0$，$Z$ 为零场归一的 Laplace 配分，$M(u)=Z(iu)$。在 $\Re z>0$ 取
$$
          L(z)=\log\frac{Z(zh+iu)}{Z(zh)M(u)}
$$
沿 $u$ 从零提升。则 $L$ 全纯，$\Im L\ge0$，并且 $L(0)=0$。确实对涉及 $h$ 的每个分量，
$$
        \Im L(z)=\int_0^1\Re m_u(zh+i x u)\,dx\ge0 ,
$$
其中 $m_u=\partial_u\log Z$ 用 Laplace 导数。用多变量 Lee–Yang 的右半平面性，未碰 $h$ 的分量直接抵消。实轴 $t>0$ 记 $\phi(t)=\Im L(t)$。半平面 Schwarz 引理给
$$
       \boxed{\quad
          t|L'(t)|\le\phi(t),\qquad
                     0\le\phi(t)\le\min(t q_h(u),\phi(\infty)).
       \quad}                                                       \tag{1}
$$
第一式的常数为一，把输入右半平面和输出上半平面各自以当前值作中心映到单位盘即可。第二式由 $\phi'(t)=\Im m_h(th+iu)\in[0,q_h(u)]$。$\phi(\infty)$ 是在 $h$ 的支撑加全正钉扎的提升相位。因而对于任何 $B>0$ 上盖 $0\le\phi(t)\le B$ 于 $[0,T]$，
$$
      0\le\Re L(T)\le\int_0^T\phi(t)\frac{dt}{t}
        \le B[1+\log_+(Tq_h(u)/B)].                               \tag{2}
$$
零读数时积分取零。下盖用实部最小。实方向可以很强，(1) 没有小相位门槛。

## 实环与虚源

题定三维最近邻单位耦合、精确临界、零场、无限体积自由原格。$R$ 大于固定格常数，$u\ge0$ 有限表支在 $Q_{R/8}$，严格在首根前。写
$$
 \begin{gathered}
   S=\partial Q_{\lfloor R/3\rfloor},\qquad P=\partial Q_R,\qquad
   W=Q_{\lfloor3R/4\rfloor}\setminus Q_{\lfloor R/2\rfloor},
       \qquad h=\mathbf1_W/(R^3g_R),\\
   A_D(\xi)=E[e^{i\sigma(u)}\mid\sigma_D=\xi]/M(u),\qquad
      d_S=E|A_S|,\qquad a_P=\log\|A_P\|_\infty .
 \end{gathered}
$$
固定其他严格分隔的相对半径同样适用，$L,\phi$ 取上述 $u,h$。存在与 $u,R$ 无关的 $C,c$，使任意 $N$ 大于固定常数时
$$
 \boxed{\quad
    e^{a_P}\le
       \exp\left(\int_0^{C N^4}\phi(t)\frac{dt}{t}\right)
                      + C e^{-cN}d_S .
 \quad}                                                             \tag{3}
$$
这里 $d_S$ 是内壁上的实际一次范数。右端的第一项也可以用 $e^{\Re L(CN^4)}$。这些不等式不需要对 $M(u)$ 的下盖。

**证明。** 取实场 $T h$，记实概率为 $\nu_T$。在外壁上最大模由全正取得，且在全正壁外再给 $W$ 加任意正场，模不减，用实部最小 (1)、(6) 并令壁场趋于无穷。由最近邻性，给定 $S$ 后整个内区不受这两种实场影响。因此
$$
   e^{a_P}\le |E_{\nu_T}[A_S\mid P+]|
            \le e^{\Re L(T)}
               + |E_{\nu_T}[A_S\mid P+]-E_{\nu_T}A_S|.
 \tag{4}
$$
$\nu_T$ 在 $S$ 上的边际相对真空有统一密度上盖。因为 $S$ 与 $W$ 相距正比例，由两端图样比较，真空下任一给定 $W$ 图样的 $S$ 边际均有该上盖，任意实加权后混合同样成立。

取 $T=C N^4$。先设 $N\le c_0 R$，选 $r=\lfloor c_0 R/N\rfloor$。此处 $c_0$ 可固定小于一。因 $g_r\gtrsim g_R$，$T r^3 g_r/(R^3g_R)$ 有固定正下盖。在 $W$ 中部可取宽度正比 $R$ 的完整厚环，各处有此实场。由 t13s 强正场 (12) 及其两端图样版本，$S,P$ 的联合律相对各自边际之积的对数密度比至多 $C e^{-cN}$。起点横截面的粗胞数 $O((R/r)^2)$ 可吸收进小一号指数。所有从 $S$ 到 $P$ 的路径都须穿过此环，按所引证明只需所选粗胞的固定扩张仍在实场带内，故先定足够大的最小 $N$。这样 (4) 末项至多 $C e^{-cN}d_S$。

若 $N>c_0 R$，增大 $C$ 后每个受场站的场强至少 $C' N$。取 $W$ 中的一层完整壁。在实倾斜及外壁再钉正的两份实概率下，各站为负的概率至多 $C e^{-2C'N}$，只用最近邻条件概率。该层全正之外的总概率为 $O(e^{-cN})$。给定这一层任意图样，$S$ 的边际在两份中相同且相对真空有统一密度上盖，用前面 $W$ 的逐图样比较再混合。因此两份期望的差仍至多 $C e^{-cN}d_S$。证明 (3)。以上可先在充分大的自由宿主求证，所有实场和硬壁仅有限站，固定 $u,R,N$ 后传耗尽极限即可。

## 保留相位和内壁读数

若 $\phi(\infty)\le B$，$B\ge1$，在 (3) 取 $N=C_0(1+\log d_S)$，可使第二项至多一，因为 $d_S\ge1$。结合 (2)，
$$
 a_P\le C B\left[1+\log_+(q_h(u)/B)
                                 +\log(1+\log d_S)\right].          \tag{5}
$$
例如可取 $B=1+\Phi_{P'}(u)$，$P'$ 为隔开 $W$ 和内源的一张壁。先将 $P'$ 也钉正，由相位单调增加，给定 $P'$ 后外部实场不再影响相位。若用 $\phi(t)$ 的实际值，也可直接保留 (3)。

写 $Q=1+\sup_{S\cup W} q_j(u)/g_R$。面积 (2) 给 $\log d_S\le C Q^{2/\alpha}$，其中 $\alpha>1/2$ 是滑动下幂，且 $q_h(u)\le C Q$。所以
$$
                  \boxed{\qquad a_P\le C B(1+\log Q).\qquad}        \tag{6}
$$
同样可把 $\log d_S$ 换成任何已知的较小一次范数费用。该式不依赖于振荡角表的总质量或 $M(u)$ 的大小。

## 与近谱计数对接

对角表 $v$ 取同样条件，$T_0=g_R J(v)$，$m$ 数 $v$ 的正倒根至少 $1/2$ 的枚数。由[整壁相位 (3)](wall.md)（abdb00d0），可取 $B=C(1+m)$。其中强实背景的 $m_b$ 由壁与内窗的距离、正边界单臂及 $g_R|v|\lesssim1$ 一致控制。由[单点 (1)](one.md)（24ad8622）及 04 [整壁 (2)](../../20261211-scale-information/potential/price.md) 的格上截顶论证，
$$
                   \log Q\le C[1+m+\log(1+T_0)].
$$
在 $S\cup W$ 上使用单点稿时将 $R$ 换成固定比例，用与该点分离的无源盒。单点证明只需 $u$ 支撑与该点正比例距离、二者包含在半径固定倍数的共同盒及 $g_R|u|$ 上盖；这三者在当前几何成立。对 $u=xv$，$0\le x\le1$，$q$ 的上盖直接沿用终点的正角单调性，$\phi(\infty)$ 也沿用终点。因此
$$
 \boxed{\qquad
   \sup_{0\le x\le1}\log\|A_P(xv)\|_\infty
      \le C(1+m)\,[1+m+\log(1+T_0)] .
 \qquad}                                                           \tag{7}
$$
有限小 $R$ 用[单站片 (2) 后的逐点式](../projection/reveal.md#由单点虚磁化控制整壁)得 $\log E|A_P|\le\frac12\sum_{j\in P}\log(1+q_j^2)$。每站 $q_j\le J(v)$，且有限张有限壁上的各图样概率由有限能量有共同正下界。故上确界也有 (7) 的上盖。

实际磁切线上，先固定一枚非负有界紧支窗，再取相应的格胞表。格上 $1/2$ 门槛的计数上极限不超过极限窗同一门槛的计数，由整函数局部收敛和包括等号的约定可得。因此 (7) 对左端取实现格列上极限成立。无须把整张壁的条件概率定义到连续场上。

相比 04 整壁 (1)，(7) 省一份 $1+m$。更一般的 (3) 只按实环所见的相位曲线计费。这没有给近根数无界时的统一价格。
