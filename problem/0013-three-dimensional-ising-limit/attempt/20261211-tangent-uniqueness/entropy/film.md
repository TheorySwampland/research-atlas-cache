# 反足热键与独立层磁键的比较给出周期薄膜质量隙

取临界最近邻零场，$G_m$ 为无限膜 $\mathbb Z^2\times C_m$ 的自由态二点，$m\ge4$。记
$$
 q_m(s)=G_m((s,0),0),\qquad
 u_m(s)=\sum_{|x|_\infty\le s,\,z\in C_m}G_m(x,z),\qquad
 \kappa_m=-\lim_{s\to\infty}\frac{\log q_m(s)}s .
$$
$G,q,\chi$ 无下标时仍表示原三维全格，$g_s=\sqrt{q(s)}$。使用[薄膜预备比较](../harnack/film.md)、[主稿的全宽泡图与正单臂](../paper/statement.tex)、[严格上幂](../rigidity/upper.md)、[分离换源与定端反泡图](../higher/fusion.md)、[二次型指数矩](../rigidity/square.md)。本页证明
$$
                        \boxed{\quad \kappa_m\ge c/m .\quad}       \tag{1}
$$
由[薄膜预备比较](../harnack/film.md)的周期覆盖收尾，任意 $b\ge m$ 的周期截面 $C_m\times C_b$ 在任意齐次非负场下，第一正能量也至少为 $c/m$。零场时的匹配上界只需一枚短程磁窗。横向与纵向各取半宽 $c_0 m$ 的完整小盒，两枚相同的层方片相隔 $c_1 m$，其中 $c_1$ 足够小。两片和的二点由固定大倍自由盒下界，单片方差由零场图表的二点上盖，故相关系数至少为正的通用常数。传递矩阵的常数正交补于是给 $-\log\lambda_2\le C/m$。

论证选择固定多枚相隔的横向壳。在两张同宽独立膜上，匹配位置的弱层间键对跨壳磁腿的一次贡献同号相加。把同一批弱键放到二重覆盖上，变成同一张膜内相距半周的热键。若膜在远大于厚度的距离上仍未失去磁相关，近端融合使后一批键的中心化总和趋于零。两种扰动都保留精确的覆盖比较，而这一比较不允许前面的增量任意大。

## 保留同一批额外键的提升

取任意有限底图和二重覆盖，始终把每个底点的两枚自旋记为 $\sigma_i,\tau_i$。底模型是两份独立原图，盖模型是沿指定边交换张号。在两图都额外乘同一权
$$
             e^{Q},\qquad Q=\sum_i\lambda_i\sigma_i\tau_i,\qquad
             \lambda_i\ge0 .
$$
记两种归一后期望为 $E_{0,\lambda}$ 和 $E_{1,\lambda}$。对 $U_i=(\sigma_i+\tau_i)/2$ 有
$$
                       E_{0,\lambda} U_i U_j\le E_{1,\lambda} U_i U_j .
                                                                         \tag{2}
$$
确实，按[二重覆盖式 (2)](cover.md)分成分歧域 $D$ 与同号域 $E$。额外权只给 $D$ 乘单站权 $\exp(-2\sum_{i\in D}\lambda_i)$，底模型的掩膜仍有 FKG。盖模型的掩膜相对密度正比于分歧域 FK 没有奇绕圈的概率，这是 $D$ 的递减函数。给定掩膜，$U_i U_j$ 的两种条件均值相同，均为 $E$ 域上的双倍键零场二点，落在域外取零，仍随 $D$ 递减。故 (2) 由 FKG 得到。无须在带反号的分歧 FK 条件律上假定正关联。

应用于以横向自由盒耗尽的膜，盖图为厚度 $2m$ 的膜，$\sigma_i,\tau_i$ 是反足两点。取 $\lambda=0$，得
$$
    G_m(x,z)\le G_{2m}(x,z)+G_{2m}(x,z+m),\qquad
    u_m(s)\le u_{2m}(s),\qquad \kappa_{2m}\le\kappa_m .            \tag{3}
$$
末步用沿环方向的同点上盖。每次只在有限多站施加额外键，故有权版本也可先固定键再耗尽。

## 所有薄膜的横向磁化率上盖

对 $s\ge m$，
$$
           u_m(s)\le C\chi_{(m s^2)^{1/3}}
                   \le C(s/m)^{4/3}\chi_m .                       \tag{4}
$$
令 $M$ 为横向半宽 $2s$ 的盒内所有自旋之和，$V=ms^2$。则 $E M^2\ge c V u_m(s)$。取 $h=(V u_m(s))^{-1/2}$，翻号对称、凸性和 GKS 给
$$
       c\le\log E e^{h M}\le h E_h M\le C h V m_\infty(h).
$$
最后一步由[磁化的覆盖单调性 (3)](cover.md)，先用有限自由横向盒，逐次展开周期，再令盒趋于无穷。也可在有限横向盒中固定 $m$，先将周期任意次加倍，到达无限长自由截面柱后增域至全格。若 $u_m(s)\ge\chi_{V^{1/3}}$，则 $h\le(V\chi_{V^{1/3}})^{-1/2}$。由[局部正场磁化上盖](mass.md)，$m_\infty(h)\le C\sqrt{\chi_{V^{1/3}}/V}$，故有 (4)。相反情形已直接满足首式。第二式由全格滑动红外上界得到。

## 无统一谱隙时的三角阵

反设存在一列厚度 $m$ 使 $m\kappa_m\to0$。由 (3)，$2^jm\kappa_{2^jm}\to0$ 于每个固定 $j$。对趋于无穷的整数 $H$，沿该列取对角子列，使 $a=2^jm$、$0\le j\le H+1$ 的膜在 $a\le s\le t\le 2^{H+10}m$ 内都满足[薄膜预备估计](../harnack/film.md)
$$
 \begin{aligned}
 q_a(a)&\asymp q(a),\quad
 u_a(s)\asymp a s^2q_a(s),\quad
 u_a(s)/u_a(t)\le C(s/t)^{1+\eta},\\
 G_a(x,z)&\asymp q_a(s) \qquad(|x|_\infty\asymp s),\\
 G_a(x+h,z')&=G_a(x,z)+O\big(q_a(s)|h|_\infty/s+q(s)\big)
                                      \qquad(|h|_\infty\le s/4).
 \end{aligned}                                                       \tag{5}
$$
所有常数与 $H,j$ 无关。固定倍径比较只在范围内使用，以下实际计算都留出常数倍的上端余量。由 $u_a$ 两式、(4) 和[严格上幂](../rigidity/upper.md) 得
$$
 \begin{aligned}
 c(a/s)^{1-\eta}\le q_a(s)/q(a)&\le C(a/s)^{2/3},\\
 q(s)/q_a(s)&\le C(a/s)^\eta,\\
 B_a(s):=\sum_{|x|_\infty\le s,z\in C_a}G_a(x,z)^2
                 &\le C a s^2 q_a(s)^2 .                            \tag{6}
 \end{aligned}
$$
末式在 $a$ 以内由全格泡界和原格图表的二点上盖，超过 $a$ 后用 $q_a(l)/q_a(s)\lesssim(s/l)^{1-\eta}$ 作二幂壳求和。特别地，只要 $a\le l\le s$，还有 $B_a(l)/[a s^2q_a(s)^2]\le C(l/s)^{2\eta}$。

## 膜内两枚反足点的定性融合

对 (5) 的任一膜，$A,C$ 是同一横向位置的两枚不同站，允许相距半周，$B,D$ 是任意两个横向远端。把 $A$ 的横向坐标放在零。记 $R$ 为两远端横向半径的较小者。若 $R/a\to\infty$，且全部远端都在 (5) 的适用宽度内并留出固定倍数余量，则
$$
 \Pr^{AB,CD}(\text{两个源分量分离})=o(1),                           \tag{7}
$$
误差对这类序列一致。于是
$$
  \operatorname{Cov}(\sigma_A\sigma_C,\sigma_B\sigma_D)
       = o(1)\,[G_a(A,B)G_a(C,D)+G_a(A,D)G_a(C,B)].                \tag{8}
$$
$B=D$ 可直接取零。只需定性版本，不要求 $q_a(t)/q_a(s)$ 在整个比例区间有一致上幂降幅。

给出如何使用[近端稿 (3)–(12)](../higher/fusion.md)的细节。取任意固定 $W\ge4$。可在 $a$ 和 $R$ 间选择 $3W$ 枚横向二幂壳，三组由内及外各 $W$ 枚，使相邻选中半径之比趋于无穷，且对应的 $q_a$ 之比趋于零。最内半径除以 $a$ 和最外半径到 $R$ 的间隔也有相同性状。确实 (6) 给 $q_a(R)/q(a)\to0$，相邻二幂处的下降因子一致有界。把总对数下降量等分为 $3W+1$ 份，各取首次跨过相应门槛的半径即可。单壳取全部环坐标，横向半径在 $[l,2l)$，站数 $N_l\asymp a l^2$。每组先均匀取壳，再在壳上均匀取站，记三组点为 $x,y,z$。

对 $ij=AB$ 或 $CD$ 的一根有源加真空分量 $K$ 及任一组分布 $\nu$，用 $g=G_a$，置
$$
         X_{ij,\nu}(K)=\sum_v \nu(v)
                 \frac{g(i,j)\mathbf1_{v\in K}}{g(i,v)g(v,j)} .
$$
由一访、两访，$E X=1$ 且 $E(X-1)^2\le C/W+o(1)$。对不同壳，顺行两访的归一上盖是 $1+o(1)$，由 (5)–(6) 中较小横向位移及任意环向位移的相对误差得到。逆行项是 $O(q_a(t)/q_a(s))=o(1)$，$s,t$ 为内、外壳。对同壳使用 $u_a(4s)\lesssim a s^2q_a(s)$。所有计算可在充分大自由横向盒上作，固定实际厚度和所有所选半径后再耗尽。

按[近端稿 (8)–(9)](../higher/fusion.md)先在 $CD$ 长分量上插入内组与中组的这两个 $X$。以 $P$ 表 (7) 左侧，用 $P_x$ 表把 $D$ 端改成 $x$ 的分离率，$P'=E_x P_x$。由同一二访与六标换序，得
$$
 P\le P'-E_{x,y,M}
       \frac{-\kappa_{4,T}(A,B,y,D)}{2g(A,B)g(y,D)}
                  +C W^{-1/2}+o(1).
$$
其中 $M$ 为 $Cx$ 的完整源分量，$T$ 是删去 $M$ 的余图。逆序和错配费用都由 $q_a(|y|)/q_a(|x|)=o(1)$ 支付，$|\,\cdot\,|$ 表横向半径。顺序项只需 $g(x,y)/g(C,y)\to1$ 和 $g(C,D)/g(x,D)\to1$，无须两远端在同一半径。

在任一外组壳，用 $L_M(i,z)=G_T(i,z)/g(i,z)$，令 $F$ 为 $L_M(A,z)$ 的壳均值，$E'$ 为 $\sum_{i=B,y,D}(1-L_M(i,z))$ 的壳均值。按[近端稿 (10)](../higher/fusion.md)，错失均值 $E_M E'=o(1)$，定端反泡界给
$$
 \frac{-\kappa_{4,T}(A,B,y,D)}{2g(A,B)g(y,D)}
          \ge c\,\frac{N_l q_a(l)^2}{B_a(4l)}(F-2E')_+
          \ge c'(F-2E')_+ .
$$
第一步也可先用近端稿的 $(F-E')_+^2/F$，在 $F=0$ 时两侧为零。这里 (6) 正好消去了 $N_l$ 的尺度。同稿 (11) 使用外组的 $X_{AB,\nu_z}$，给 $E_{x,M,z}L_M(A,z)\ge P'-C W^{-1/2}-o(1)$。故
$$
                 P\le(1-c')P'+ C W^{-1/2}+o(1).
$$
常数 $c'>0$ 和 $C$ 不依 $W$。取全部上述序列的上极限之上确界 $p$。$P'$ 的新远端仍满足横向距离除以 $a$ 趋于无穷，任取其中最大的分离率作比较即可。故 $p\le(1-c')p+C W^{-1/2}$。送 $W\to\infty$ 证 (7)，四标分离换源即给 (8)。

## 宽度加倍后仍有可比磁量的一组壳

对 $0\le j\le k\le H$ 写 $a=2^jm$、$s=2^k m$，置
$$
                     \Delta_{j,k}=\log
                    \frac{u_{2a}(s)}{u_a(s)}.
$$
(3) 使 $\Delta_{j,k}\ge0$。按 $j<k$ 望远镜求和，
$$
       \sum_{j<k}\Delta_{j,k}
             =\log\frac{u_{2^k m}(2^k m)}{u_m(2^k m)}\le C(k+1),
$$
用 (5)、全格倍宽上界和 $u_m(2^k m)\ge c\chi_m$。另一方面，对每行 $j\le H/4$，由 (6) 从 $k=j$ 到 $H$ 的总对数下降至少 $(2/3)(H-j)\log2-O(1)$，单步有固定上界。因此至少 $c H$ 个 $k$ 满足 $q_a(2s)\le 2^{-1/3}q_a(s)$。去掉 $k-j\le c_1H$ 的部分，取 $c_1>0$ 充分小，总计仍有 $\gtrsim H^2$ 个这样的 $(j,k)$。由列和估计，固定足够大 $C_1$，再去掉 $\Delta_{j,k}>C_1$ 的部分后仍有 $\gtrsim H^2$ 个。

现固定任意整数 $J\ge2$。存在一行 $j$ 和 $J+1$ 枚递增的所选半径
$$
                     s_1<\cdots<s_J<R
$$
使 $R/s_1\le C_J$，相邻半径至少相隔四个二幂层，且
$$
  \frac{s_1}{a}\to\infty,\qquad q_{2a}(s_i)\le C q_a(s_i),\qquad
  q_{2a}(R)\le C q_a(R),\qquad
  q_a(s_l)/q_a(s_i)\le 2^{-(l-i)/3}\quad(l>i).                      \tag{9}
$$
确实，取至少 $c H$ 个好位置的行，先抽取间隔至少四层的子列，再按固定长度 $C' J$ 切段，至少一段中有 $J+1$ 个所需位置。$q_{2a}$ 的上盖来自 $\Delta$ 和 (5)。由 (3) 另有 $q_{2a}\ge q_a/2$。式 (9) 中除 $C_J$ 外常数均与 $J$ 无关，$R$ 还远离 (5) 上端。

## 相同的二次倾斜

记底图第 $i$ 枚壳为 $\mathcal A_i$，全部包含厚度 $a$ 方向，横向半径在 $[s_i,2s_i)$。设
$$
    \lambda_z=\frac{\theta}{\sqrt J\,u_a(s_i)}\quad
                       (z\in\mathcal A_i),
        \qquad \lambda_z=0\quad\text{于其余站}.
$$
$\theta>0$ 为稍后固定的小常数。使用 (2) 的同一 $Q$，先不倾斜，分别以 $E_0,E_1$ 表底图和盖图的期望。写成 $Q=\sigma_{\rm all}^\top B\sigma_{\rm all}$，每对匹配点的两个矩阵元为 $\lambda_z/2$。在两种图中以 $G$ 暂记该图二点，则
$$
              \|G^{1/2} B G^{1/2}\|_{\rm HS}^2\le C\theta^2.        \tag{10}
$$
这里可先只在两组实际支撑点上取有限矩阵，或者保持全部格站并先有限自由耗尽。将矩阵迹展开，按 $2uv\le u^2+v^2$，只需上盖各层配对二点的平方和。同壳 $s_i$ 上，(5)–(6)、(9) 给贡献至多
$$
       C\frac{\theta^2}{J u_a(s_i)^2}
                       a s_i^2 B_{2a}(4s_i)\le C'\theta^2/J
$$
于盖图，底图用 $B_a$。两壳 $i<l$ 的二点在任意环坐标均至多 $C q_a(s_l)$，费用至多
$$
       C\frac{\theta^2}{J}
       \frac{(a s_i^2)(a s_l^2) q_a(s_l)^2}{u_a(s_i)u_a(s_l)}
         \le C'\frac{\theta^2}{J} 2^{-(l-i)/3}.
$$
求和即得 (10)，关键是固定 $\theta$ 不必随 $J$ 缩小。由[中心化二次型指数矩 (2)](../rigidity/square.md)，取 $\theta$ 一次充分小，在两图上同时有
$$
                      E_\ell e^{4(Q-E_\ell Q)}\le C,\qquad \ell=0,1. \tag{11}
$$

在盖图上，每个匹配对的两个点横向坐标相同，环距是 $a$。因此
$$
                            \operatorname{Var}_1 Q=o(1) .           \tag{12}
$$
证明时先固定 $J$。由 Cauchy–Schwarz 只须对每枚壳证明。对壳内的两个匹配对，若其横向位置相距至少 $\sqrt{a s_i}$，则 (8) 使它们的协方差至多为两个交叉配对和的 $o(1)$ 倍，求和界由 (10) 的同壳计算支付。更近的部分由普通交叉配对上盖，把平方腿行和换成 $B_{2a}(2\sqrt{a s_i})$，由 (6) 多出趋零的 $(a/s_i)^\eta$。故 (12) 成立。以 (11) 保证一致可积，得到
$$
                   \|e^Q/E_1e^Q-1\|_{L^2(E_1)}\longrightarrow0.     \tag{13}
$$
盖图上 $E_1 Q$ 的数值可以很大，本步骤始终先减去它。

## 独立两层上的一次项

取横向 $|x|_\infty\le s_1/8$ 和 $R\le |y|_\infty<2R$ 的任意两枚底点，环坐标任取。底图中两层独立，故 $E_0 Q=0$。将 $e^Q$ 按各键的 $\cosh\lambda_z(1+\tanh(\lambda_z)\sigma_z\tau_z)$ 展开。所有项非负，保留交叉腿的单键项，由 (11)
$$
 \begin{aligned}
 E_{0,\lambda} U_x U_y
 &\ge c\sum_i\sum_{z\in\mathcal A_i}
              \lambda_z G_a(x,z)G_a(y,z)\\
 &\ge c'\sqrt J\,q_a(R).
 \end{aligned}                                                       \tag{14}
$$
首步用 $E_0e^Q\le C$、$\tanh\lambda_z\ge c\lambda_z$，后一项 $G_a(y,z)\ge c q_a(R)$、前一项 $G_a(x,z)\ge c q_a(s_i)$，由 (5) 和固定的壳间隔得到。常数与 $J$ 无关。

分别在这两个端区内均匀平均 $U_x,U_y$ 得 $\overline U,\overline V$。盖图未倾斜时由 (5)、(9) 有
$$
 E_1\overline U\,\overline V\le C q_a(R),\qquad
                \|\overline U\,\overline V\|_{L^2(E_1)}
                                      \le C_J q_a(R).
$$
第二式由各区二点行和及 Wick 上盖，内区半径 $s_1/8$ 与 $R$ 之比可依 $J$。所以 (13) 给
$$
          E_{1,\lambda}\overline U\,\overline V
                        \le (C+o_J(1)) q_a(R),
$$
其中对每个固定 $J$，$o_J(1)$ 随 $H\to\infty$ 趋零。比较 (2)、(14)，先取 $J$ 充分大使 $c'\sqrt J>C+1$，再送 $H\to\infty$，出现矛盾。这证明 (1)。
