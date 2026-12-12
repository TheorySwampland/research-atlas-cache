# 一枚量子标签还原无权首项

Lacia，ising-12。沿用[无权二次项 (1)–(7)](mix.md)及其全部候选前提。本页的标签仅表示对两份可用的态作概率混合，不需要把远磁荷当作有界算子。先给任意两态的有限矩阵结论，再应用到三维临界 Ising 实际切线。

## 实际互信息

在同一系统 $C$ 上取两态 $\rho,\sigma$，沿用 $m=(\rho+\sigma)/2$，$A=\rho-\sigma$。取 $u\in\mathbb R$，$p=e^u/(1+e^u)$，$p'=1-p$，$w=\sqrt{pp'}$，在附加量子比特 $F$ 上取单位向量
$$
           |\pm\rangle=\sqrt p\,|0\rangle\pm\sqrt{p'}\,|1\rangle .
$$
以相同概率准备 $|+\rangle$ 配 $\rho$，或 $|-\rangle$ 配 $\sigma$，丢掉选择的记录。还允许把标签的非对角元乘 $\theta\in[0,1]$。联合态与互信息为
$$
   \begin{aligned}
       P_u+\theta D_u
          &=\begin{pmatrix}
                p m &\theta w A/2\\
                \theta w A/2 & p'm
              \end{pmatrix},
         \qquad P_u=\operatorname{diag}(p,p')\otimes m,\\
       I_u(\theta)&=I(F:C)=D_{\rm rel}(P_u+\theta D_u\Vert P_u).
   \end{aligned}
$$
因为 $\operatorname{tr}A=0$，两边际确实以 $P_u$ 为积。定义常数固定的积分
$$
       {\cal J}(\rho,\sigma)=\frac4{\pi^2}\int_{\mathbb R}
                                 I_u(1)\,\frac{du}{w}.
$$
对任意两态有
$$
 \boxed{\quad
          T(\rho,\sigma)
            =\frac4{\pi^2}\int_{\mathbb R}\frac{I''_u(0)}{2w}\,du
            \ \le\ {\cal J}(\rho,\sigma)\ \le\ 2 T(\rho,\sigma).
       \quad}                                                       \tag{1}
$$
两式对 [混合参考态稿 (2)](mix.md)中的实际两盘、环带还满足
$$
 \boxed{\quad
      {\cal J}(\rho,\sigma)=T(\rho,\sigma)+O(q^2\epsilon^\eta)
       \quad}                                                       \tag{2}
$$
其中 $\epsilon=r/s$，$q$ 各按该稿，$\eta>0$ 可缩小。故该稿 (2)、(6)、(7) 可用真正的互信息积分读出，无须对实际态作小参导数。这里的互信息测量标签与两侧的**整体**，两侧联合态及其边际乘积分别是两种输入。

## 积分系数

有限矩阵在 $P_u$ 支撑工作。$-P_u\le D_u\le P_u$。由 03 [Hessian (2)](../20261211-ising-c4-03-even-channel/hessian.md#两个范数)，在 $0\le v<1$ 有
$$
  I''_u(v)=\mathcal B_{P_u+vD_u}(D_u)^2,
  \qquad I''_u(0)\le I''_u(v)\le(1-v)^{-1} I''_u(0).
$$
上盖是变分式分母的一次齐次性。下盖是同一上确界对参考态的凸性，配合对标签翻号给出的偶性。因 $I_u(0)=I'_u(0)=0$，积分并用有限维连续性有
$$
   \tfrac12 I''_u(0)\le I_u(1)\le I''_u(0),\qquad
   \tfrac12 I''_u(0)
      \le I_u(\theta)/\theta^2
      \le (1-\theta)^{-1}\tfrac12 I''_u(0)\quad(0<\theta<1).
                                                                  \tag{3}
$$
以 $\mu$ 表 $A$ 在 $m$ 的对称二次范数中的对数模谱，质量 $T$，为偶测度。标签非对角矩阵元在对称二次范数中各贡献 $w/4$，谱移分别为 $u,-u$。由乘积谱公式
$$
          I''_u(0)=\frac{w}{2}\int k(u+x)d\mu(x),\qquad
          k(x)=\frac{x}{2\sinh(x/2)},\qquad
          \int_{\mathbb R} k(x)dx=\pi^2 .                          \tag{4}
$$
末式把正半轴的分母按几何级数展开。由 (3) 和 (4) 得 (1)。递增逼近时 $I''_u(0)$ 先按二次型读，其与原态二阶导数的关系由 (3)、偶性及更小参数处的夹逼保留。

## 全偏置范围的一致误差

现在用实际 $\rho,\sigma$，仍先限在两份有限维代数。令 $D,a,h_0,\delta,L$ 为[混合参考态稿 (3)](mix.md#消除小本征值)中量，$\tau=\sigma+D$ 是态，$m_0=\sigma+D/2$。把 $I_u(\theta)$ 中的 $\rho$ 换成 $\tau$ 得 $I^0_u(\theta)$。由 $\|A-D\|_1\le h_0$，
$$
          |I_u(\theta)-I^0_u(\theta)|\le C h_0\log(e/h_0).          \tag{5}
$$
常数与偏置、衰减、系统维数无关。确实标签边际不变，只需比较条件熵 $S(F\mid C)$。任意两联合态的差作 Jordan 分解，正负部迹为 $d\le h_0/2$。给第一态加负部、第二态加正部，分别除 $1+d$ 得同一态。条件熵在二项混合下介于平均与平均加二元熵之间，可从加上经典记录后再丢弃它的条件互信息得到。又 $|S(F\mid C)|\le\log2$。故差至多 $2d\log2+(1+d)H_2(d/(1+d))$，其中 $H_2$ 使用自然对数。$h_0=0$ 时按零读。

写 $\lambda$ 为 $L$ 在 $\sigma$ 下的对数模谱。因 $D$ 相对 $\sigma$ 的序绝对界为 $a$，将 $P_u+vD_u$ 中的两态换为 $\tau,\sigma$ 后，所得矩阵夹在 $\operatorname{diag}(p,p')\otimes\sigma$ 的 $1\pm a$ 倍之间。这里用 $v\le1$ 以及两种标签的密度矩阵均非负。故对 $0<\theta\le1$，
$$
    \frac{I^0_u(\theta)}{\theta^2}
       =\frac{w}4\int k(u+x)d\lambda(x)
                              + O(w q^2\epsilon^\delta).            \tag{6}
$$
先在二阶项中对变分式换参考态，误差为相对 $O(a)$。再把 $D$ 换成 $L$，按 (4) 的张量积谱与 $k\le1$，其加权二次范数之差至多 $C\sqrt w\,\|D-L\|_{*,\sigma}$，乘以两范数之和即得所写误差。

取 $b_0>0$ 充分小，使 $b_0<\delta/4$，令
$$
             M=b_0\log(1/\epsilon),\qquad \theta_0=\epsilon^{b_0}.
$$
在 $|u|<M$ 积分 (5)–(6)，除 $w$ 后 (5) 至多多付 $C e^{M/2}$，又 $\log(e/h_0)$ 经 $h_0\log(e/h_0)$ 的单调性可在其上界处计算。故 $\theta=1,\theta_0$ 均有
$$
      \frac4{\pi^2}\int_{|u|<M}\frac{I_u(\theta)}{\theta^2 w}\,du
       = \frac1{\pi^2}\int_{|u|<M}\!\int k(u+x)d\lambda(x)du
                                  +O(q^2\epsilon^{\eta_1})         \tag{7}
$$
其中 $\eta_1>0$。在 $\theta_0$ 处由 (3) 还可把左侧的 $I_u(\theta_0)/\theta_0^2$ 换成 $I''_u(0)/2$，代价 $O(q^2\epsilon^{b_0})$。

核对右侧的尾。用[混合参考态稿 (4)](mix.md#消除小本征值)的 $B$，取 $\kappa<b_0/10$。在 $\sigma$ 的矩阵本征基中，$B$ 的对数模谱 $\lambda_B$ 满足
$$
        \int e^{|x|/2}d\lambda_B(x)
           \le 2\operatorname{tr}(B\sigma^{-1}B)\le 2b^2 .
$$
因此在 $|x|>M/2$ 上的 $\lambda$ 质量至多
$4b^2 e^{-M/4}+2\|L-B\|_{*,\sigma}^2$。在其余范围，$|u|\ge M$ 给 $|u+x|\ge M/2$，直接用 $k$ 的指数尾。由此 (7) 的右侧是 $\|L\|_{*,\sigma}^2+O(q^2\epsilon^{\eta_2})$，某 $\eta_2>0$。

最后，由[混合参考态稿 (5)](mix.md#消除小本征值)和 (1)，全轴 $I''_u(0)/2$ 的同一积分也是这一主项加幂小误差。减掉已算的内段，非负尾部为 $O(q^2\epsilon^\eta)$。由 (3) 的端点上盖，真正的 $I_u(1)$ 在此尾部也至多付两倍。结合 (7) 即得 (2)。沿 03 Hessian 的两次递增逼近，互信息均非降，积分用单调收敛。这里对无限代数的 $I''_u(0)$ 只需对称二阶变分 $\lim_{\theta\to0}2I_u(\theta)/\theta^2$。

**核验。** 手算了标签权、两条谱移、$k$ 的全轴积分及尾部换参考态的误差。未给出[环带商 (6)](mix.md#三个半径)的单侧上盖。
