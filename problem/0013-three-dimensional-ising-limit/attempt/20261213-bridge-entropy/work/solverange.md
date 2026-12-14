# 二次求逆的单站形式，弱二次尾与平方重权

## 1　目标和主要结果

仍是题定原格。采用[面上二次求逆](planarrange.md)、[层距 (4)](spacing.md)、[涨落第 1–3 节](axisdet.md)、[热浴比较 (4)](kineticwall.md)、[原格平面重权][mix]、[平均秩一 (1)][ann]及相应候选输入。第 6 节另用 07 的[精确边权][metric]和[远端标定 (1)][cal]。下文为纸面候选。

用 $\eta$ 表整张零面，$\pi$ 为其真边际。$m_\eta,\Gamma_\eta$ 分别是给定该面后上半空间的条件均值、协方差。令 $D=P_3-(P_1+P_2)/2$ 是[涨落稿 (1)](axisdet.md)的原格对称键差，$o=(0,0,1)$，$T$ 为一步真层转移。定义**单站随机变量**
$$
 \begin{split}
   a_n(q)&=[x^{n-2}] (1-qx)^{-2}(1-x^2)^{-1/2},\qquad 0\le q\le1,\ n\ge2,\\
   Z(q,\eta)&=\sum_{n\ge2} a_n(q)
             \sum_{z\in\mathbb Z^2}\Gamma_\eta(\sigma_o,D(z,n)),
   \qquad Z=Z(1,\eta).
 \end{split}                                                       \tag{1}
$$
这里 $q$ 只用作求逆的正则化参数。用 $Z_N$ 表 $Z$ 截在 $n\le N$。内端不作面积平均，不再有外部待选的测试向量。结论如下。

* 在真实面律下，(1) 的绝对值级数由一个共同的 $L^{2,\infty}$ 随机变量控制。特别 $Z$ 几乎处处绝对收敛，在每个 $1\le p<2$ 的 $L^p$ 中也绝对收敛，且
$$
             \boxed{\quad \pi(|Z|>K)\le C K^{-2}.\quad}             \tag{2}
$$
* 记 $H(R)=\frac16\sum_{2\le k\le R}(k^3-k)S(k)$，$S(k)=\sum_z E[D(0,0)D(z,k)]\ge0$。有某个 $\gamma>0$ 使 $K\ge2$ 时
$$
  c H(K^2)-C\ \le\ E_\pi\min(Z^2,K^2)
                      \le C[1+H(K^{1/\gamma})] .
                                                                    \tag{3}
$$
由此在[涨落 (2)–(5)](axisdet.md)的选择等前提下，
$$
                 \boxed{\qquad {\rm C}
                   \quad\Longleftrightarrow\quad Z\in L^2(\pi).\qquad} \tag{4}
$$
* **发散的方向。** 有一个原格平方重权概率 $\nu$，与 $\pi$ 奇异。对每份固定的有界面柱 $F$，
$$
        E_\pi[F Z_N^2]=\nu(F)\, E_\pi Z_N^2+O_F(1).                 \tag{5}
$$
因此若 C 失败，则 $Z_N^2\pi/E_\pi Z_N^2$ 在每组有限站上都趋于同一份 $\nu$。尽管每一份确定的有限面图样都保留正概率，极限测度的典型无限面图样在原面律下概率为零。
* **带精确边权的标定。** 写 $B$ 为高度一处 $D$ 给定零面后的预测，范数 $\|\cdot\|_0$ 如[二次求逆第 2 节](planarrange.md)。用 07 的固定正边权 $U_0$ 及第 4 节的 $k_0$，存在有限常数 $C_*\ge0$ 和 $\epsilon>0$ 使
$$
 E_\pi[U_0 k_0^2 Z(q,\eta)^2]
       =\|(I-qT)^{-2}TB\|_0^2+C_*+O((1-q)^\epsilon)
                    \qquad(q\uparrow1).                            \tag{6}
$$
这里误差本身有极限，不需将每个尺度的一致常数误差相加。$TB$ 与 $B$ 在二次求逆的端点等价。

## 2　带一枚根的半壁振幅

设 $\Sigma_s$ 为以零面原点为心、半宽 $s$ 的正侧格半盒的侧顶壁，$\mathcal F_s$ 为半宽 $s$ 的底面方片。令 $g_s^2=E[\sigma_0\sigma_{s e_3}]$，$X_s=\sigma_{s e_3}/g_s$，$b(r,s)=\Gamma_\eta(X_r,X_s)$。只在这一节和有关估计中使用 $b$。设
$$
       W_s=s^{3/2}\operatorname{osc}_{\Sigma_s}
                       m_\eta(\sigma_o\mid\Sigma_s) .
$$
这只读 $\mathcal F_s$。以下半径允许固定倍和取整，小半径用正常数代替。对 $1\le l\le s$ 有
$$
 \begin{aligned}
  &0<W_s\le C s^{1/2},\qquad
   E_\pi W_s^2\asymp1,\qquad W_{2s}\asymp W_s,\\
  &E_\pi[W_s^2\mid\mathcal F_l]\asymp W_l^2,\qquad
   E_\pi[W_s\mid\mathcal F_l]\le C(l/s)^\gamma W_l ,
                     \qquad 0<\gamma<\alpha-1/2 .                  \tag{7}
 \end{aligned}
$$
$\alpha>1/2$ 为磁滑动下指数。常数与图样无关。

详述输入。由[重权 (3) 及中段分解][mix]、[标记 (5)–(6)][mark]和[平均秩一 (1)][ann]，
$$
  W_s\asymp s^{3/2} b(1,s),\qquad
  E_\pi b(r,s)^2\asymp (r/s)^3 \qquad (r\ll s).
$$
第一式的固定倍率变换由同一处清洁 Harnack。上盖 $W_s\le C s^{1/2}$ 用 $b(1,s)\lesssim s^{-1-\kappa}$。对 $s\gg l$，在半径 $A l$ 作中段分解，$A$ 取固定充分大。可把内端振幅用 $l$ 半壁上的振幅作双向比较，保留一个只读 $2Al$ 以外的外端振幅 $V$，因而
$$
        W_s\asymp(s/l)^{3/2} W_l V,\qquad V\asymp b(l,s).
$$
$V$ 给定 $\mathcal F_l$ 后的一、二阶矩与无条件的相应矩双向可比，用[固定倍率分离赔率][bare]。又由整面分隔、反射，
$$
 E_\pi b(l,s)=\frac{g_{s-l}^2-g_{s+l}^2}{g_l g_s}
                     \lesssim (l/s)\,g_s/g_l .
$$
上盖用轴向二点的凸性和固定倍率比较，距比有界的档另以振幅可比处理。乘回 $(s/l)^{3/2}$ 即得 (7)。

## 3　总绝对响应有弱二次尾

写 $L$ 取二幂。按 $L\le n+|z|_\infty<2L$ 分组，另限制 $s\le n<2s$，$s$ 也是二幂。令 $c>0$ 为充分小的常数。对任一这样的组，
$$
 \sum_{n,z} n^{3/2}\,|\Gamma_\eta(\sigma_o,D(z,n))|
             \ \le\ C (s/L)^{1/2+\kappa} W_{\lfloor cL\rfloor} .          \tag{8}
$$
先在 $(z,n)$ 周围半宽 $[n/4]$ 的立方外用[体剪切上盖](elastic.md)把 $D$ 换成模至多 $Cn^{-3}$ 的局部壳读数。$n$ 有界时直接用原模板。只需处理 $L$ 大的情况。若 $L\lesssim s$，给定 $\Sigma_{\lfloor cL\rfloor}$，协方差的第一端可换成该半壁上的预测，振幅至多 $C L^{-3/2}W_{\lfloor cL\rfloor}$。若 $L\gg s$，再把第二端投到以 $(z,0)$ 为心、半宽 $cL$ 的另一张半壁。两张半壁内区互离，端点投影不改协方差。第二端振幅至多
$$
              C n^{-3}(s/L)^{1+\kappa} .
$$
这是[涨落稿 (6)–(7)](axisdet.md)的贴壁估计，同样适用于改变侧顶壁图样。即先在半宽 $C_0s$ 的贴壁盒处切开，用[任意实场赔率][post]及[自由贴壁臂][arm]，把真面场撤掉后上盖两张壁的相对影响。计入 $O(sL^2)$ 对位置及 $n^{3/2}$ 即得 (8)。有界的各档可调大常数。特别 (8) 允许在每档内任意删项。

由二项展开 $0\le a_n(q)\le a_n(1)\asymp n^{3/2}$。故所有绝对值系列都受 $C\sum_{j\ge0} W_{2^j}$ 支配。由 (7)，各档在 $L^1$ 中按严格幂可和，在 $L^2$ 中一致有界，插值即给 $p<2$ 的结论。此处的绝对收敛可按 Minkowski 逐项理解，因为 (8) 是对组内每项先取同一振幅包络后相加。

下面证明精确的弱二次上盖。简记 $w_j=W_{2^j}$、$\mathcal H_j=\mathcal F_{2^j}$。在 $0\le j\le J$，鞅 $E[w_J^2\mid\mathcal H_j]$ 一致下盖 $c w_j^2$。取最大值再送 $J\to\infty$ 得
$$
                \pi(\sup_j w_j\ge u)\le C/u^2 .
$$
对区间 $[u,2u)$ 记访问次数 $N_u$。任一次访问的停时 $\tau$ 上，条件到 $\mathcal H_\tau$ 后，在 $\tau+m$ 或更晚再次访问的概率至多
$2C\sum_{j\ge m}2^{-\gamma j}$，由 (7) 及按停时值分解。取固定 $m$ 使此数小于 $1/2$。依次选出相隔至少 $m$ 的访问时刻，由每个长度 $m$ 区间最多有 $m$ 次访问，得
$$
                  \pi(N_u\ge k)\le C u^{-2} e^{-c k}.
$$
排除 $\sup w_j>K$ 后，按 $u=K2^{-i-1}$ 分档。若各档均有 $N_u\le 2^{i/2}$，则总和至多 $C K$。违例概率由 $\sum_i C K^{-2}4^i e^{-c2^{i/2}}$ 上盖，故 (2) 成立，甚至是在各项先取绝对值后。这一步只得弱二次，不给二阶一致可积。

## 4　由单站半差算出面积能量

设 $V_n(z)=m_\eta[D(z,n)]$。以 $\partial_i$ 表面自旋置正减置负的半差。给定零面，改其一个符号，在上半空间只改一根竖键的场，故
$$
   \partial_0 V_n(z)=k_0\,\Gamma_\eta(\sigma_o,D(z,n)),
   \qquad k_0=\frac{\sinh(2\beta_c)}
               {2m_\eta[\exp(-2\beta_c\eta_0\sigma_o)]}
               \asymp1 .                                           \tag{9}
$$
这里 $n\ge2$ 保证模板不读底面。对任意实有限表 $(c_n)_{n\ge2}$，以 $Z[c]$ 表示 (1) 改用系数 $c_n$，置
$$
     Y(z)=\sum c_n V_n(z),\qquad
     Y^{[m]}=m^{-1}\sum_{z\in [0,m)^2}Y(z).
$$
面积型为
$$
   \mathcal D(f)=\langle f,(I-T^2)f\rangle,\qquad
   \mathcal E_1(f)=\sum_i E_\pi[v_i(\partial_i f)^2],
   \qquad v_i=\operatorname{Var}_\pi(\eta_i\mid\eta_{\ne i})\asymp1 .
$$
由 (8) 逐项振幅包络及 (7)，$\sum_z\|\partial_0Y(z)\|_2<\infty$。平移后按两点同落入方片的面积比例求和，支配收敛得
$$
       \lim_{m\to\infty}\mathcal E_1(Y^{[m]})
             =E_\pi[v_0 k_0^2 Z[c]^2]\asymp E_\pi Z[c]^2 .
$$
另由 $V_n=T^{n-1}B$（平移下标略）、[层距 (4)](spacing.md) 的谱测度 $\tau$，
$$
  \mathcal D_0[c]:=\lim_{m\to\infty}\mathcal D(Y^{[m]})
      =\int_0^1 (1-x^2)\left|\sum c_n x^{n-1}\right|^2\,d\tau(x).
                                                                    \tag{10}
$$
用[热浴 (4)](kineticwall.md)，$\mathcal E_1(Y^{[m]})$ 下界为常数倍的 $\mathcal D(Y^{[m]})$，上界为常数倍的 $\mathcal D$ 作用在各高度减一的和上，后者只把 (10) 中 $x^{n-1}$ 换成 $x^{n-2}$。

取 $c_n=a_n(1)\mathbf1_{n\le N}$。在 $0\le x\le1/2$，上述两个积分核一致有界。在 $1/2\le x<1$，它们均与 $(1-x)\min(N^5,(1-x)^{-5})$ 双向可比，由几何截和即得。而 $H(N)$ 对应的积分核为
$$
           \sum_{k=2}^N (k^3-k)x^{k-2}/6\asymp
                         \min(N^4,(1-x)^{-4}) .
$$
在 $x>1-1/N$，该核的积分由 $C N^4 S(N+2)\le C'$ 控制。因此
$$
                  c H(N)-C\le E_\pi Z_N^2\le C(1+H(N)).             \tag{11}
$$

还需排除截和二次矩逃到无穷而终值仍属 $L^2$ 的可能性。以 $Z^{[s]}$ 记高度 $s\le n<2s$ 的任意部分和，允许任意 $|c_n|\le C n^{3/2}$。下列上界均可先取逐项绝对值。减小 $\gamma$ 至 $0<\gamma<1/2$。由 (7)–(8) 得
$$
   \|Z^{[s]}\|_\infty\le C\sqrt s,\qquad
   \|Z^{[s]}\|_1\le C s^{-\gamma},\qquad
   E_\pi |Z^{[s]} Z^{[t]}|\le C(s/t)^\gamma
                            \qquad(s\le t).                        \tag{12}
$$
第一式对 $L\ge s$ 求和时用到额外的 $(s/L)^\kappa$。最后一式由
$E_\pi W_L W_{L'}\le C(\min(L,L')/\max(L,L'))^\gamma$
及两次几何求和。故 $E_\pi|(Z-Z_N) Z_N|\le C$，包括切在同一档的两部分。令 $N=\lfloor K^2\rfloor$，则
$$
 E_\pi Z_N^2\le \tfrac12 E_\pi\min(Z^2,K^2)+\tfrac12 E_\pi Z_N^2
           + C\sqrt N\, E_\pi[|Z|\mathbf1_{|Z|>K}]+C .
$$
由 (2) 右边末两项共为 $O(1)$。反向取 $N=\lceil K^{1/\gamma}\rceil$，用
$E_\pi\min(Z^2,K^2)\le E_\pi Z_N^2+2K E_\pi|Z-Z_N|$。
末项由 (12) 有界，代入 (11) 得 (3)，其中取整差由 $S(k)\le C k^{-4}$ 控制。由 (3)、单调收敛和[涨落稿](axisdet.md)的谱判据即得 (4)。

## 5　观察二次发散时的局部极限

令
$$
      d\nu_R=\frac{\Gamma_\eta(\sigma_o,X_R)^2}
                     {E_\pi\Gamma_\eta(\sigma_o,X_R)^2}\,d\pi.
$$
注意这里没有 (9) 的 $k_0^2$，与按半差定义的重权相差一个局部端因子。取 $F$ 为固定有界面柱，支撑在底面半宽 $r$ 内，$r\ge2$。对 $Q_{MR}$ 以外、闭上半空间有界读数 $G,G'$，由[平均秩一 (1)][ann] 取两内端 $F\sigma_o,\sigma_o$，减去 $F=1$ 版本乘 $\nu_R(F)$，主项精确相消。于是
$$
  \left|E_\pi[(F-\nu_R(F))\Gamma_\eta(\sigma_o,G)
                             \Gamma_\eta(\sigma_o,G')]\right|
       \le C \|F\|_\infty(r/R)^{3+\epsilon}\|G\|_\infty\|G'\|_\infty .
                                                                    \tag{13}
$$
比较 $R\le R'\le2R$，在两式里都用 $G=G'=X_{\lceil4MR\rceil}$。按清洁盒条件化后该读数有一致上盖，支撑仍在两外区，协方差不变。两协方差乘积的期望至少 $c R^{-3}$。故 $\nu_R(F)$ 有极限 $\nu(F)$，误差 $O_F(R^{-\epsilon})$。有限维相容性给概率测度。由 (7) 及 $W_s\asymp s^{3/2} b(1,s)$，
$$
               \frac{d\nu|_{\mathcal F_l}}{d\pi|_{\mathcal F_l}}
                                  \asymp W_l^2 .                    \tag{14}
$$
在 $\pi$ 下，$W_{2^j}\le 1/j$ 终究成立，由 (7) 的一阶矩。在 $\nu$ 下，该事件的概率至多 $C/j^2$，终究不成立。两律奇异。式 (13) 中可以把 $\nu_R$ 换为 $\nu$，右端改为 $C_F R^{-3-\epsilon}\|G\|_\infty\|G'\|_\infty$，用[同一秩一稿 (2)][ann] 或 (7) 的根振幅控制余项。

证明 (5)。仍用 (12) 的任意系数，先假定高度支撑有限。取充分小的 $\delta>0$。将 $Z[c]^2$ 按高度二幂 $s\le t$ 配对。对 $t>s^{1+\delta}$，由 (12) 乘 $\|F-\nu(F)\|_\infty$ 对两指标可和。对 $s\le t\le s^{1+\delta}$，先截水平半径为 $s^{1+\delta},t^{1+\delta}$。由 (8) 和 $E W_L^2\le C$，该步在每对档次上产生的期望误差至多 $C_F s^{-\delta/2}$，每个 $s$ 至多配 $O(1+\log s)$ 个 $t$。余下取 $R$ 为 $s$ 的充分小固定倍。由第 3 节的清洁小壳替换，每份第二端剪切的上确界至多 $Cn^{-3}$，仍在 $Q_{MR}$ 外。对两份分别替换不要求两壳互离，因为这里相乘的是两个条件协方差。式 (13) 给每对档次的总上盖
$$
                 C_F s^{-3-\epsilon}
                    s^{3/2+2\delta} t^{3/2+2\delta}.
$$
取 $(3/2+2\delta)(2+\delta)<3+\epsilon$ 即可和。有界小档用 (12)。由此得 (5)，并且当对一列系数逐项取极限且保留共同上盖 $C n^{3/2}$ 时，**中心化后的二次误差本身有极限**，按各档支配收敛即可。

## 6　从比较到有限的标定误差

令 $U_i$ 为 [07 边权 (2)–(3)][metric]。由该稿的统一矩及 (7)、(9) 作用到高度 $s$ 的单自旋，
$$
         \sup_s E_\pi[(U_0+U_0^{-1})^p W_s^2]<\infty
                                            \qquad(1\le p<\infty).
$$
事实上该稿使用的 $\rho_{2,0}^s$ 对 $\pi$ 的密度正比于 $(\partial_0 T^s\eta_0)^2$，归一后与 $W_s^2$ 一致可比。置
$$
    \mathcal E_U(f)=\sum_i E_\pi[U_i(\partial_i f)^2],\qquad
    \mathcal Q=\mathcal E_U-\mathcal D .
$$
用[远端标定 (1)][cal]，若 $f$ 为有限支撑的上方读数 $G$ 对零面的预测，支撑最低高度至少 $h\ge1$，水平半宽至多 $m$，则有某个 $\delta_0>0$ 使
$$
       0\le\mathcal Q(f)\le C(1+m/h)^4 h^{-1-\delta_0}\|G\|_\infty^2.
$$
第 4 节的面积极限也适用于 $\mathcal E_U$，因 $\sqrt{U_0}$ 加权后的梯度由同一包络在 $L^2$ 中控制。故对有限表有
$$
       0\le\mathcal Q_0[c]:=\lim_{m\to\infty}\mathcal Q(Y^{[m]})
                   = E_\pi[U_0 k_0^2 Z[c]^2]-\mathcal D_0[c].
$$

**每档的增益。** 若表限在 $s\le n<2s$ 且 $|c_n|\le n^{3/2}$，则有
$$
                         \mathcal Q_0[c]\le C s^{-\epsilon_0}        \tag{15}
$$
对某个 $\epsilon_0>0$ 成立。取 $m\ge s$。将 $Y^{[m]}$ 中的剪切全换成第 3 节的清洁小壳读数，和在给定零面后均值不变。和本身上确界
$\le C m\sum_{n\asymp s} n^{3/2} n^{-3}\le C m s^{-1/2}$，支撑高度至少 $c s$，水平半宽 $O(m)$。代入上式得
$\mathcal Q(Y^{[m]})\le C(m/s)^6 s^{-\delta_0}$。

核对方片误差。由 (8) 的逐项上盖，对 $0<a<1/2$，
$$
  \sum_z (1+|z|/s)^a
    \left(\|\sqrt{U_0}\partial_0Y(z)\|_2+\|\partial_0 Y(z)\|_2\right)
                 \le C_a .
$$
这使 $\mathcal E_U$ 从边长 $m$ 方片到极限的误差至多 $C(s/m)^a$，因两点在片内的面积比例与一相差至多 $C(|z-z'|/m)^a$。对 $\mathcal D$，用[梯度核 (1)–(3)](stairkernel.md) 的 $S=\varnothing$，即
$\mathcal D(f)=\sum_i\|(P_\varnothing\partial f)_i\|_2^2$。行核与水平平移相容，且
$$
   \|(P_\varnothing\partial Y(z))_0\|_2
       \le C\sum_j (1+|j|)^{-2-2\kappa}\|\partial_j Y(z)\|_2 .
$$
取 $a<\min(1/2,2\kappa)$，同一带权和仍有界，故方片误差相同。再取 $m=\lceil s^{1+\theta}\rceil$、$0<6\theta<\delta_0$，得 (15)。

**无限表。** $\sqrt{\mathcal Q_0}$ 是半范数。由 (15)，各表 $a(q)$ 在此半范数的完备化中均有极限，记 $C_*=\mathcal Q_0[a(1)]$。又
$$
         0\le a_n(1)-a_n(q)\le C n^{3/2}\min(1,n(1-q)).
$$
逐档用 (15) 及三角不等式得
$\mathcal Q_0[a(q)]=C_*+O((1-q)^\epsilon)$，其中 $0<\epsilon<\min(1,\epsilon_0/2)$。对固定 $q<1$，卷积展开给 $a_n(q)\le C_q n^{-1/2}$，将 $(1-qx)^{-2}$ 的指标按是否超过 $n/2$ 分开即可。因此由 (8) 逐档在 $L^2(U_0\pi)$ 可和。又 $\tau$ 在一处无原子，(10) 用单调收敛及
$$
       (1-x^2)\left|\sum_{n\ge2} a_n(q)x^{n-1}\right|^2
                                    = x^2(1-qx)^{-4}\quad(x<1)
$$
即给 (6)。无须给 $\mathcal Q_0$ 的完备化元素另行指定点态代表。

## 7　尚缺的消去

(2) 恰好允许每个对数高度贡献常数。由 (7) 二次量所在的面图样日渐偏离通常图样，故在典型底面上证明对远端剪切的快速衰减仍可能无效。(5) 也表明，在任何固定邻域按局部图样删去若干有正概率的事件，只要还留有一种图样，就无法改变二次量是否发散。一个可能的入口是利用有号的 $D$ 在 (14) 所对应的条件环境中消去整档贡献。本文未证这一点，也没有从弱二次推出 C。

[mix]: ../../20261211-ising-c4-03-even-channel/mixing.md
[mark]: ../../20261211-ising-c4-03-even-channel/mark.md
[ann]: ../../20261211-ising-c4-03-even-channel/annealed.md
[bare]: ../../20261211-tangent-uniqueness/fk/mixing.md
[post]: ../../20261211-tangent-uniqueness/box/posterior.md
[arm]: ../../20261211-conformal-locality/surface/arm.md
[metric]: ../../20261211-ising-c4-07-radial-comparison/shell/metric.md
[cal]: ../../20261211-ising-c4-07-radial-comparison/shell/calibration.md
