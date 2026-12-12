# 奇奇传递的统一秩一收缩

沿用[两份正锥](cone.md)及[长块严格配对](strict.md)。记 $P_{ij}=P(r_i,r_j)$，$T_{ij}$ 为奇奇空间中的真实条件期望。取标准消息 $a_i,b_i$ 如[正锥稿 (2)](cone.md)。存在常数 $C,\gamma>0$ 与固定初始尺度 $i_0$，使一切 $i_0\le i<j\le N$ 满足
$$
 \boxed{\quad
       \|T_{ij}x-\ell_i^{N}(x)\,T_{ij}a_i\|_2
            \le C P_{ij} e^{-\gamma(j-i)}\|x\|_2,\qquad
       \ell_i^{N}(x)=
             \frac{\langle T_{iN}x,b_N\rangle}
                  {\langle T_{iN}a_i,b_N\rangle}.
       \quad}                                                       \tag{1}
$$
初始尺度只需保证下文有限次选择的精度及固定规格都适用。不对每个极稀有边界图样要求相对下界。

## 兼容的归一化

固定 $N$，下文省略上标。写
$$
   \rho_i=\langle T_{iN}a_i,b_N\rangle,\qquad
   S_{ij}=(\rho_j/\rho_i)T_{ij},\qquad
   \ell_i=T_{iN}^*b_N/\rho_i.
$$
$T_{ii}=S_{ii}=1$，$P_{ii}=1$，以内积认同向量与泛函。由[标准消息与传递上界](cone.md)及[准乘](product.md)，
$$
 \rho_i\asymp P_{iN},\quad \rho_j/\rho_i\asymp P_{ij}^{-1},\quad
 S_{jk}S_{ij}=S_{ik},\quad S_{ij}^*\ell_j=\ell_i,\quad \ell_i(a_i)=1 .
$$
所有 $S_{ij}$ 的二次算子范数、$\|\ell_i\|_2,\|a_i\|_2,\|b_i\|_2$ 都至多为统一的 $C\ge2$，且 $i<j$ 时 $S_{ij}$ 与伴随从二次范数到上确界的界也取 $C$。$\ell_i\in\mathscr C_i^-$，故对正向锥非负。以下范数均取二次范数。

由[严格配对 (1)](strict.md)，给定 $\delta>0$，可取固定长度 $m=m(\delta)$，使 $j=i+m$ 时，
$$
 \begin{gathered}
  x\in\mathscr C_i^+,\quad y\in\mathscr C_j^-,\quad
  \|x\|,\|y\|\le 1,\quad
  \|S_{i,i+2}x\|,\ \|S_{j-2,j}^*y\|\ge\delta\\
                      \Longrightarrow\quad
                 \langle S_{ij}x,y\rangle\ge c_\delta>0.           \tag{2}
 \end{gathered}
$$
先各平滑一步，除去 $C$ 得到有界消息，第二步的真实传递与 $S$ 相差固定因子，再对中间固定长块应用严格配对即可。固定范数上界改成任意常数时可调整 $m,c_\delta$。

一个结果是，对每个 $\epsilon>0$ 存在 $L_\epsilon,C_\epsilon$，使 $N-i\ge L_\epsilon$ 时，
$$
       x\in\mathscr C_i^+
             \quad\Longrightarrow\quad
       \|S_{i,i+2}x\|\le\epsilon\|x\|+C_\epsilon\ell_i(x).           \tag{3}
$$
只须看单位 $x$ 且左边大于 $\epsilon$ 的情形。在 (2) 取 $y=\ell_j/C$，反传两步后范数至少 $1/C^2$，因 $\ell_{j-2}(a_{j-2})=1$。取相应块长即知 $\ell_i(x)$ 有固定正下界。

## 两枚同质量正消息

固定 $K$ 充分大，考虑 $x_1,x_2\in\mathscr C_i^+$，$\ell_i(x_l)=1$，$\|x_l\|\le K$。有
$$
                     \|S_{i,i+2}x_l\|\ge1/C .
$$
任取小的 $0<\delta<1/(4C)$。使用 (2) 的固定范数版本，选块长 $m$，$j=i+m$，使每个单位球内的反向正消息 $y$ 在 $\|S_{j-2,j}^*y\|\ge\delta$ 时对两者的配对都至少为 $c_{K,\delta}>0$。

取 $v=S_{j-2,j}a_{j-2}$。它属于正向锥，$\ell_j(v)=1$，$\|v\|\le C^2$。选 $0<\alpha\le1/4$ 使 $\alpha C^2\le c_{K,\delta}$。对前述反向消息，$S_{ij}x_l-\alpha v$ 的配对非负。对其余单位球内的反向正消息，原配对非负且 $|\langle v,y\rangle|\le C\delta$，所以
$$
       \operatorname{dist}(S_{ij}x_l-\alpha v,\mathscr C_j^+)
                                              \le C\alpha\delta .    \tag{4}
$$
这是闭凸锥的 Hilbert 投影公式，距离等于与对偶单位球配对的最大负部。

取 (4) 中的最近点 $z_l$。其质量 $\ell_j(z_l)$ 与 $1-\alpha$ 相差至多 $C^2\alpha\delta$。再把 $\delta$ 限制到 $1/(4C^2)$ 以下，向每枚 $z_l$ 加适量 $a_j$，使两者质量同为 $\lambda=1-\alpha+C^2\alpha\delta$。除以 $\lambda$ 得正消息 $z'_l$，满足
$$
  \ell_j(z'_l)=1,\quad \|z'_l\|\le C_1 K,\qquad
  \|S_{ij}(x_1-x_2)-\lambda(z'_1-z'_2)\|\le C_2\alpha\delta,          \tag{5}
$$
其中 $C_1,C_2$ 只依赖 $C$。将二者再传两步，由 (3) 取固定 $\epsilon_0$ 使 $\epsilon_0 C_1<1/2$，一开始要求 $K\ge2C_{\epsilon_0}$，便回到范数至多 $K$、质量一的正消息对。这里只需预留 $N-j\ge L_{\epsilon_0}$。

每轮长度为 $m+2$，参数固定。做 $k$ 轮后，再传到任何有足够余量的终点 $l\le N$，由 (5) 和所有后续乘积范数至多为 $C$，
$$
 \|S_{il}(x_1-x_2)\|
       \le 2CK\lambda^k+ CC_2\alpha\delta\sum_{h=0}^{k-1}\lambda^h
       \le 2CK\lambda^k+2CC_2\delta .                              \tag{6}
$$
先选小 $\delta$，再选足够多但固定的轮数，使右边按需要任意小。$m,\alpha$ 随 $\delta,K$ 选择不影响误差的吸收。所需余量可直接加在总长度末尾。

## 任意有号初值

现取 $\|x\|=1$、$\ell_i(x)=0$。由[开壳磁测试](cone.md)第一点，$S_{i,i+1}x$ 在任意固定小误差 $\zeta$ 内为 $u-v$，$u,v$ 为正向锥消息，范数都至多 $M_\zeta$。归一化因子在一步内统一有界。两者质量差至多 $C\zeta$，向较小者加这个差乘 $a_{i+1}$，即可精确等质量，记共同质量为 $d$。准备误差至多 $(1+C^2)\zeta$，其在终点的贡献可先取 $\zeta$ 使小于 $1/8$。令 $M$ 为修正后统一的范数上界。

若 $d\le d_0$，用 (3) 分别处理 $u,v$。先取小 $\epsilon$ 使 $2C\epsilon M<1/8$，再取小 $d_0>0$ 使 $2CC_\epsilon d_0<1/8$。两者之差传到任意足够远终点的范数小于 $1/4$。若 $d>d_0$，两者先除以 $d$，取 $K\ge M/d_0$ 并满足前节的固定下界，再用 (6) 使终点差小于 $1/(4CM)$。乘回 $d\le CM$ 即可。

因此有固定整数 $L$，只要 $i\ge i_0$ 且 $N\ge j\ge i+L$，就有
$$
                         \|S_{ij}|_{\ker\ell_i}\|\le1/2 .
$$
上述参数只作了有限次固定精度的选择，故有共同的 $i_0$。$\ker\ell_i$ 在传递后进入相应的核空间。按长度 $L$ 分块迭代，余段用统一范数界，得到指数收缩。对 $x-\ell_i(x)a_i$ 使用此结论并乘回 $\rho_i/\rho_j$，即得 (1)。
