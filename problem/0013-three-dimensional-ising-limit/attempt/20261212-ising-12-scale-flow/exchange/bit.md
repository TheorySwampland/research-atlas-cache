# 两个磁化阈值的三份事件协方差

Lacia，ising-12。三维最近邻单位键、临界零场无限自由态。采用[有限环带 (1)–(4)](annulus.md)、02 [远点 (1)–(5)](../../20261211-ising-c4-02-entropy/front/remote.md)、[盘缘 (4)](../../20261211-ising-c4-02-entropy/front/rim.md)、t16v [有号图样 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)及其候选上游。以下将两窗改成两个确定的事件。**最后只比较三份普通概率下的协方差。** 其中两份概率仍要由同一有限环带的真空矩阵取正平方根，尚未取得所需的上盖。

## 检验

沿用[环带稿](annulus.md)的 $R,\epsilon,r=\epsilon R,L=R/\epsilon,A,B,C,D,T',H_B,H_C$。按 $\epsilon\to0$ 且 $\epsilon^2 R\ge1$，例如 $\epsilon=R^{-1/3}$。内、外环的自旋平均分别为
$$
      M_r=\operatorname{avg}_{r\le|x|\le 2r}\sigma_x,\qquad
      M_L=\operatorname{avg}_{L\le|y|\le 2L}\sigma_y .
$$
这次可用所有格站。按真实边际 $\pi_{BC}$，在事件 $E=\{M_r>t\},F=\{M_L>u\}$ 中选一对使 $p=\operatorname{Cov}(\mathbf1_E,\mathbf1_F)$ 最大。只需比较两张有限阈值表，平手任取。再令
$$
     d_B=\operatorname{Cov}_{|H_B(b,b')|^2}
                 (\mathbf1_E(b),\mathbf1_E(b')),\qquad
     d_C=\operatorname{Cov}_{|H_C(c,c')|^2}
                 (\mathbf1_F(c),\mathbf1_F(c')) .
$$
两份新表都是概率，两个边际分别为真实的 $B$ 律和 $C$ 律。则对某个固定 $\delta>0$ 一致有
$$
 \boxed{\quad p\asymp g_L/g_r,\qquad
         1\le \frac{d_B d_C}{p^2}
                     =\Gamma_R\Xi_R+O(\epsilon^\delta) .\quad}       \tag{1}
$$
特别，完整 Comparator C 等价于 $\limsup_R d_B d_C/p^2\le1$。式中 $g_s=\sqrt{G(\lfloor s\rfloor e_0)}$，实际执行事件检验不需要以 $g_s$ 定标。也可以不选最大一对，只要求协方差不低于最大值的某个预定正比例。有限下盖一来自中心化后两矩阵的 Schmidt 配对，正如环带稿 (2)。

## 内外有界读数的秩一估计

写 $g=g_R$。对有界实中心化读数 $U,V$，分别只用半径 $2r$ 以内及距原点至少 $L$ 处的零层站，$\|U\|_\infty,\|V\|_\infty\le1$。记 $m=\sigma_0$，$a=\ell(U)$ 为无穷远磁荷，$b=E[mV]$。有 $|a|\le C/g_r, |b|\le C g_L$。用完整原格盘内外各自的半范数
$$
   N_{\rm in}(U)=\|\rho^{1/4}U\rho^{1/4}\|_2,\qquad
   N_{\rm out}(V)=\|V_R(V)\|_2,
$$
其中 $V_R(V)=\rho^{-1/4}T V T^*\rho^{-1/4}$，$2$ 表 Hilbert–Schmidt 范数。则
$$
  \boxed{\begin{aligned}
     N_{\rm in}(U-a m)&\le C(g/g_r)(r/R)^\delta,\\
     \|V_R(V)-(b/g)Z_R\|_2&\le C(g_L/g)(R/L)^\delta .
  \end{aligned}}                                                   \tag{2}
$$
$Z_R$ 是 02 的原格远磁荷矩阵。这里投影到完整盘矩阵，未只测试经典对角相关。

先说明两向的鞅差估计。内端给定 $I_R\setminus I_s$，$s\le cR$，对任一条件均值为零的盘内读数 $J$，有
$$
     N_{\rm in}(J)\le C\|J\|_\infty\sqrt{p_0(s,R)},\qquad
                     p_0(s,R)=(s/R)g_R/g_s .                     \tag{3}
$$
这与 02 远点稿 (3) 的内外任务相反。写 $z$ 为给定环，$x$ 为 $I_s$ 图样。由[环带稿 (3)](annulus.md#两侧远记录的等距替换)第一步所用的赔率界，条件于 $z,x$ 的外律相对只给 $z$ 时的外律的对数密度模至多 $d_z$，$d_z\le C, E d_z\le C p_0(s,R)$。对两份外律的密度平方根向量取秩一投影，差的迹范数至多 $C d_z$。在 $T^*JT$ 中减去只给 $z$ 的投影项，故迹范数至多 $C\|J\|_\infty E d_z$。夹持另一槽用 $\|J\|_\infty$ 得 (3)。外端给定 $Q_s\setminus I_R$，$s\ge C_0 R$，同一式用 $N_{\rm out}$ 与 $p_0(R,s)$ 即是 02 远点稿 (3)。

内端记 $U_s,m_s$ 为给定上述内环的条件均值。单臂上盖给 $\|m_s\|_\infty\le Cg_s$。对 $s\ge C_0 r$，有号图样首项给
$$
          \|U_s-a m_s\|_\infty
                         \le C (g_s/g_r)(r/s)^\eta .              \tag{4}
$$
先取 $s_0\asymp r$ 足够大以使用 (4)。$U-U_{s_0}$ 用 (3) 一次，$m-m_{s_0}$ 从单站开始按二幂逐层用 (3)。每相邻档 $s,2s$ 的差在给定较窄的剩余环时均值为零，费用系数取 $\sqrt{p_0(2s,R)}$。因
$$
       g_s\sqrt{p_0(s,R)}\le C g (s/R)^\omega,
                      \qquad \omega=(1-\beta)/2>0 ,
$$
前段总代价至多 $C(g/g_r)(r/R)^\omega$，已经给 $m$ 的差乘 $|a|$。此后把两者合并，$s$ 至 $2s$ 用 (4) 再乘上式，得至多 $C(g/g_r)(s/R)^\omega(r/s)^\eta$。到固定小倍 $R$ 后直接用 (4)。求和可取 $0<\delta<\min(\eta,\omega)$，证首式。

外端记 $V_s$ 为给定外环的条件均值，$H_s$ 为 02 远点稿末节该环的无穷远磁荷密度。由同一有号图样首项，
$$
        \|V_s-bH_s\|_\infty
              \le C(g_L/g_s)(s/L)^\eta
                         \qquad(C_0R\le s\le cL).
$$
两份条件量随环增长均为鞅，第二份用 $\ell$ 的线性和相容性。首档直接用上盖，随后按二幂给相邻差乘 $\sqrt{p_0(R,s)}$，利用
$$
      g_s^{-1}\sqrt{p_0(R,s)}\le C g^{-1}(R/s)^\omega .
$$
在 $s\asymp L$ 的末档，$V-V_s$ 由外端 (3) 一次支付，费用至多 $C(g_L/g)(R/L)^\omega$。余下 $bH_s$ 由 02 远点稿 (5) 后的 $\|gV_R(H_s)-Z_R\|_2\le C(R/s)^\omega$ 处理。得 (2) 第二式。各次二幂求和末档允许相差固定倍率。

## 阈值选择和误差

任意阈值的中心化指标满足上述有界性。普通有号图样首项给
$$
              p=ab+O((g_L/g_r)(r/L)^\eta).                       \tag{5}
$$
说明最大值的统一下盖。先用未截断的 $M_r/g_r,M_L/g_L$。第一份磁荷为 $1/g_r$，因各单站无穷远磁荷为一。第二份与 $m$ 的配对可比于 $g_L$。两变量的二次矩一致有界，由面二点及分环求和。各自在 $[-K,K]$ 截断，磁荷与配对的改变量分别至多 $C/(Kg_r)$ 与 $Cg_L/K$，由有号图样稿对每份图样给的 $L,H$ 上盖。固定 $K$ 充分大，仍保有各自的正下盖，且由翻号对称均值仍为零。故由 (5) 的有界读数版本，截断后协方差至少为 $c g_L/g_r$。两份截断变量各是阈值事件指标在长度 $2K$ 的区间上的积分减常数，故某对阈值满足同阶下盖。于是最大化后 $|a|\asymp1/g_r, |b|\asymp g_L$。

用 (2) 及两范数的共同界，在原全层的两端分别得
$$
      N_{\rm in}(U)^2=a^2 g^2\Gamma_R+O((g/g_r)^2\epsilon^\delta),
      \qquad
      N_{\rm out}(V)^2=(b/g)^2\Xi_R+O((g_L/g)^2\epsilon^\delta).
$$
按[有限环带 (3)–(4)](annulus.md)把两份半范数换成实际 $d_B,d_C$ 时，读数有界，每项绝对误差至多 $C\epsilon^{1+\alpha}$。而 $(g/g_r)^2,(g_L/g)^2$ 各至少 $c\epsilon^{2\beta}$，故可再要求 $\delta<1+\alpha-2\beta$。与 (5) 合并得 (1)。

**边界。** 两份单侧概率各自先对真实联合律的幅矩阵作部分迹、再取正平方根、最后将各矩阵元取模平方。三份协方差未从同一三元概率的条件独立性导出。上盖一仍缺，未用事件边际相同替代它。

## 三个二值互信息

同一对阈值事件还给一个等价的熵比较。分别以 $I_B,I_C,I_{BC}$ 表两份内比特、两份外比特、原来的内外各一比特的经典互信息。对达到协方差最大值固定正比例的任意阈值对，有
$$
   \boxed{\quad
       \frac{\sqrt{I_B I_C}}{I_{BC}}
                    =\Gamma_R\Xi_R+O(\epsilon^\delta).
      \quad}                                                       \tag{6}
$$
这里可再减小 $\delta$。确实 $|a|\le C E|U|/g_r$，$|b|\le C g_L E|V|$，故由前节的下盖，两个比特的边际正概率 $x,y$ 都在共同内紧区间。对两个 Bernoulli 量，四格表与边际积的差为协方差 $d$ 乘 $\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)$。相对熵展开给
$$
       I=\frac{d^2}{2x(1-x)y(1-y)}(1+O(|d|)).
$$
用在 $I_B,I_C$ 时边际分别为 $x,x$ 和 $y,y$。由 (1) 的证明，$p,d_B,d_C$ 均至多为 $C\epsilon^{2\alpha}$，故相除即得 (6)。这三项只测两个比特。

## 只用概率表的版本

若不指定磁化阈值，可令 $p_*$ 为分别只读 $r$ 和 $L$ 所在的两枚观测环的任意事件间协方差的最大值，$d_{B,*}$ 为内环事件的同名两份协方差最大值，$d_{C,*}$ 对外环同样定义。三次取最大可各自独立。则仍有
$$
           1\le \frac{d_{B,*}d_{C,*}}{p_*^2}
                          =\Gamma_R\Xi_R+O(\epsilon^\delta).       \tag{7}
$$
由 (2)、(5) 的误差对每个有界指标一致，三次最大的一阶量分别为 $a_* b_*$、$a_*^2 g^2\Gamma_R$ 和 $(b_*/g)^2\Xi_R$，其中 $a_* =\max|a|$，$b_* =\max|b|$。对指标取补可独立改变符号。磁化阈值已经给出所需的最大值下盖，故相对误差阶不变。有限下界一只须把达到 $p_*$ 的一对事件代入两份同侧配对。

每个最大值还等于相应的两份记录联合律与边际积之差在矩形事件上的最大绝对值。对同侧，双线性协方差型为半正定，由 Cauchy 知两份各用不同事件也不会超过同名最大值。未把这种矩形检验换成任意联合事件上的总变差。
