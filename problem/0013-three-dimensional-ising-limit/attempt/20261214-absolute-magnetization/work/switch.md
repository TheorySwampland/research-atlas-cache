# 两个远窗间的指数分配与完全换边

取[窗内优化](optimum.md)及其原格前提，另用[两团相对合并 (2)](../../20261211-tangent-uniqueness/defect/merge.md)。以下是实际格上的估计。极限识别再用[最优形状恢复](optimum-limit.md)。所有结论保留所引的候选状态。

取两张非负格表 $v,w$，先放在 $[-AR,AR]^3$ 内，质量为一，且每站至多 $A/R^3$。再允许分别乘任意正数。把第二张平移 $l$ 格，$l/R$ 充分大，记平移为 $\tau_l$，方向取坐标轴。置
$$
   u=\log N(v),\quad v_*=\log N(w),\quad
   \epsilon_{R,l}=\frac{G(l e_1)}{G(\lfloor R\rfloor e_1)},\quad
   F(t)=\log N(v+e^t\tau_l w).
$$
平移方向的选择不影响常数。$\epsilon_{R,l}\lesssim R/l$ 由滑动红外。只用这条上盖已足以看到指数效应。

## 原格上的两个界

简写 $\epsilon=\epsilon_{R,l}$。存在 $0<c<C<\infty$，与 $R,l$ 及所乘的两个正常数无关，使
$$
 \boxed{\quad
  c\epsilon\log(e^{u/(c\epsilon)}+e^{(t+v_*)/(c\epsilon)})
          \le F(t)\le
  C\epsilon\log(e^{u/(C\epsilon)}+e^{(t+v_*)/(C\epsilon)}) .
 \quad}                                                           \tag{1}
$$
由[有限表内点与唯一性](chain.md#有限站的二阶导数)，$F'(t)$ 正是最优概率分到第二窗的质量。写 $t_*=u-v_*$，$m(t)$ 为两个单独读数中较小一边分到的质量。同大时可取任一边。则
$$
     \boxed{\quad
          c_1\exp(-C_1|t-t_*|/\epsilon)\le m(t)
                       \le e\exp(-|t-t_*|/(C\epsilon)).
     \quad}                                                        \tag{2}
$$
在单独读数相等处，两边都至少占固定比例。偏离固定正量时，弱边总质量至多 $C_2\exp(-c_2 l/R)$。这是关于优化后的确定权重，不是自旋配置的稀有事件概率。

## 为什么是二元熵

把任一试探概率写为 $(1-x)p+x\tau_l q$，$p,q$ 分别是两个支撑上的概率。为避免与磁荷混淆，本节把远端磁荷写为 $L$，熵写为 $E$。因支撑分离，优化目标精确等于
$$
      (1-x)F_v(p)+x(F_w(q)+t)+
               D_L((1-x)p,x\tau_l q).                             \tag{3}
$$
Shannon 熵的混合项在磁荷熵中也出现一次，抵消后只剩[合并损失 (5)](entropy.md)。对任意两张试探表都有
$$
            D_L((1-x)p,x\tau_l q)\le C\epsilon\,\mathcal H_2(x).
                                                                    \tag{4}
$$
若取各自的单窗最优表，反向也有 $c\epsilon\,\mathcal H_2(x)$ 的下盖。

证明如下。写 $g_R^2=G(\lfloor R\rfloor e_1)$。令 $a=1-x$、$b=x$，不妨 $0<b\le a$。场强 $s=y/g_R$。任意概率表的局部一次范数上盖及 GHS 给
$$
       g_R L(s a p)\le C\min(ay,1).
$$
单窗最优表逐站由 $C v/\sum v$ 上盖，故零场方差至多 $C g_R^2$。利用线性项下盖和单调性，在该表上有 $g_R L(s a p)\ge c\min(ay,1)$。另一边同样。两团相对合并的余项与强度及其比值无关，取 $l/R$ 充分大后，上述两式把合并积分控制到 $\epsilon$ 乘
$$
      \int_0^\infty \min(ay,1)\min(by,1)
              [\min(ay,1)+\min(by,1)]\,\frac{dy}{y^2}
                   \asymp b(1+\log(a/b))\asymp\mathcal H_2(x).
$$
按 $1/a,1/b$ 切成三段，首末两段各是 $b$ 的常数倍，中段给对数。端点 $x=0,1$ 取零。这就证明 (4) 和所述下盖。

## 指数和的来源

在 (3) 对两边分别代入单窗最优表给下盖。对所有表用单窗最优值给上盖。剩下的都是在 $x\in[0,1]$ 上极大化
$$
          (1-x)u+x(t+v_*)+\lambda\mathcal H_2(x),
$$
取 $\lambda=c\epsilon,C\epsilon$ 即得 (1)。写 $s=|t-t_*|$。令 $m$ 是实际弱边质量。必须有 $sm\le C\epsilon\mathcal H_2(m)$，否则不如只取强边。用 $\mathcal H_2(m)\le m\log(e/m)$ 得 (2) 上盖。另一方面
$$
     \tfrac12 c\epsilon e^{-s/(c\epsilon)}
       \le F(t)-\max(u,t+v_*)
       \le C\epsilon\mathcal H_2(m)
       \le C'\epsilon\sqrt{\min(m,1-m)} .
$$
第一步由 (1) 及 $\log(1+y)\ge y/2$ 于 $y\le1$。平方整理即得下盖。

## 概率形式

在整条横轴上 $F'(t)$ 是一份分布函数。因为 $F$ 是关于 $t$ 的仿射函数的上确界，二阶导非负，(2) 给出两端零和一。若 $T$ 按该分布取值，则
$$
        E T=t_*,\qquad
        \Pr(|T-t_*|\ge s)\le 2e\exp(-s/(C\epsilon)),\qquad
                 c'\epsilon^2\le\operatorname{Var} T\le C'\epsilon^2 .
                                                                    \tag{5}
$$
首式由 $F(t)=u+E(t-T)_+$ 和右端渐近线给出，尾部上下界由 (2) 分别向两边积分。故两个单窗的对数振幅差正是同一份联合实验的平均过渡位置。

## 完全换边

取 $Q=[-1,1]^3$ 上光滑实函数 $h$，两张格表分别用
$$
       R^{-3} e^{h(i/R)}\mathbf1_Q(i/R),\qquad
       R^{-3}\mathbf1_Q(i/R)
$$
作 $v,w$。给第二张表乘 $e^t$，平移 $l=\lfloor D R\rfloor$。记最优概率落在第二张表上的质量为 $m_R(D,h,t)$。若 C 失败，存在一张固定的 $h$、一个固定有理 $t$、两列 $R_j,S_j\to\infty$ 和 $c,C,D_0>0$ 使
$$
   \boxed{\qquad
     m_{R_j}(D,h,t)\le C e^{-c D},\qquad
     1-m_{S_j}(D,h,t)\le C e^{-c D}
            \quad(D\ge D_0,\ j\ge j_0).
   \qquad}                                                        \tag{6}
$$
$D$ 可以任意增大，也可依赖 $j$，而单窗高度表与相对权一次固定。采用更强的严格滑动红外上盖时，指数中的 $D$ 可改为 $D^{1+\eta}$。

事实上由[最优窗极限的第 4 项](optimum-limit.md)，有一个 $h$ 使 $u-v_*$ 沿两列保持正间隔。可取光滑 $h$，因为对数最优值对 $h$ 在上确界范数下是一步 Lipschitz。在间隔中取 $t$，(2) 直接给 (6)。反过来，若 C 成立，则对每个充分大的**固定** $D$，最优概率的两窗质量收敛，故不可能发生 (6)。这里可直接将[格胞极限 (3)](optimum-limit.md)用在两个不交闭盒的并上。逼近时按两盒分别取格胞平均，第二盒整体有 $O(1/R)$ 的取整位移，极限时两盒之间留有开间隙，故每一盒的质量都收敛。若只要求 (6) 对一个随 $j$ 发散的 $D_j$ 成立，这个反向证明会失效。

等价地，若 C 失败，对某个 $h,t$，固定间距下的振荡会满足
$$
             \lim_{D\to\infty}
        [\limsup_R m_R(D,h,t)-\liminf_R m_R(D,h,t)]=1.              \tag{7}
$$
这是从任意小的场律差放大到几乎全部质量的分离。还没有在原格上排除 (6)。上界 $0\le m_R\le1$ 本身不产生矛盾。

## 临界过渡区的首项

在 (1) 的原格条件下，分别记两个单窗极大概率为 $p^*,q^*$，定义
$$
     Q_1(y)=g_R L(y p^*/g_R),\qquad Q_2(y)=g_R L(y q^*/g_R),
$$
以及
$$
 \begin{aligned}
    B_R(a,b)&=\int_0^\infty Q_1(ay)Q_2(by)
                   [Q_1(ay)+Q_2(by)]\,\frac{dy}{y^2},\\
    C_R(x)&=B_R(1-x,x).
 \end{aligned}
$$
置 $\lambda=l/R$。有归一化的轮廓估计
$$
 \boxed{\quad
  \frac{F(t_*+\epsilon z)-u}{\epsilon}
           =\max_{0\le x\le1}\{z x+C_R(x)\}
                        +O_K(\lambda^{-\eta'}),\qquad |z|\le K .
 \quad}                                                            \tag{8}
$$
$\eta'>0$ 与 $R,l$ 无关。这里没有把未知的两份局部窗律替换成同一份。

下界在 (3) 直接用两份单窗极大表。两团合并的相对误差给 $O(\lambda^{-\eta})$。为证上界，按联合最优表的两个条件概率 $p,q$ 和实际质量 $x$ 分解。(2) 使 $x,1-x$ 都远离零，常数可依赖 $K$。两张表仍有统一的单站上盖 $C_K/R^3$。确实，两个输入的总质量之比在平衡时有正上、下界，因为各自的单位质量最优值都与 $g_R$ 可比。两盒联合单位表的 $G$ 卷积至多 $C g_R^2$，而联合最优值至少 $c g_R$。用[窗内优化](optimum.md#精确迭代余量)的平方根上盖，再除以各自质量即可。

由 (3)–(4)，两张条件表的单窗目标值距离极大值至多 $C_K\epsilon$。由[核稿 (3)](kernel.md)的强凹性与 Pinsker，
$$
                \|p-p^*\|_1+\|q-q^*\|_1\le C_K\sqrt\epsilon .
$$
将 $Q_1,Q_2$ 改成这两张条件表计算时，每一项的改变量至多 $C_K\min(y\sqrt\epsilon,1)$，由磁荷一次范数 Lipschitz 与局部上盖。积分中另外两项各至多 $C\min(y,1)$，故轮廓改变至多 $C_K\sqrt\epsilon\log(e/\epsilon)$。再用两团合并的相对误差及 $\epsilon\lesssim1/\lambda$，略减指数得 (8)。

首项最大点唯一。事实上对 $a,b>0$，
$$
    B_{R,ab}=2\int_0^\infty Q_1'(ay)Q_2'(by)
                                  [Q_1(ay)+Q_2(by)]\,dy ,
\qquad
    -C_R''(x)=\frac{B_{R,ab}(1-x,x)}{x(1-x)} .                      \tag{9}
$$
第二式用一次齐次性。微分可在任意内紧段直接做，因 $Q_j$ 凹，$0\le Q_j'(y)\le C\min(1,1/y)$。在 $a+b=1$ 上，混合导数有一致正上、下界。下界在固定小正段用 $Q'_j(0)=1$、凹性及零端线性下盖。上界用 $a,b$ 中较大者至少 $1/2$，其导数可积且积分至多固定常数，另一导数至多一。因而 $z x+C_R(x)$ 的最大点 $x_R(z)$ 在开区间内，满足 $z=-C_R'(x_R(z))$，且
$$
          c x_R(1-x_R)\le x_R'(z)\le C x_R(1-x_R).
$$
由 (8) 的证明，实际 $x$ 在该目标上的损失也至多 $C_K\lambda^{-\eta'}$，故质量误差至多 $C_K\lambda^{-\eta'/2}$。最后，当 $x\downarrow0$ 时，(9) 的分子趋于 $Q_1(\infty)^2$，固定一张表用 $Q_1'(y/2)$ 支配即可；右端对称。因此过渡区还保留了两张表各自的饱和磁荷。

## 只增大一格时的换边

可以把 (6) 中间距很远的两列半径换成相邻的 $n,n+1$。代价是两个窗本身的中心要离得更远。仍然只选一张固定光滑 $h$，相对权重一经选定不再随 $n$ 调整。

在自然数 $n\ge2$，两份实验都把第一窗中心固定在零，第二窗中心固定在 $n^3 e_1$。先对半径 $n$ 用上述 $v,w$，再只改为半径 $n+1$。两个实验第二窗都乘 $e^t$。令第二窗的最优质量分别为 $a_n(h,t)$、$b_n(h,t)$。则
$$
 \boxed{\begin{aligned}
   \mathrm C&\Longrightarrow
      \text{对每个 }h\text{，除至多一个 }t\text{ 外，}
          \quad |a_n-b_n|\longrightarrow0,\\
   \neg\mathrm C&\Longrightarrow
      \text{存在一个 }h\text{ 和非空开区间 }I,\text{ 对几乎每个固定 }t\in I,\\[-2pt]
    &\hspace{24mm}
       a_n-b_n\ge1-e^{-\sqrt n}\quad\text{和}\quad
       a_n-b_n\le-1+e^{-\sqrt n}
                        \quad\text{分别在无穷多个 }n\text{ 成立}.
 \end{aligned}}                                                    \tag{10}
$$
因此只要对每个 $h$、几乎每个 $t$，能在原格证明 $\limsup_n|a_n-b_n|<1$，就有 C。此处特意不要求最优质量对所有 $t$ 一致连续。

证明如下。写 $r_R=\log N(v_R)-\log N(w_R)$，这里都在单窗自身的支撑上。对光滑 $h$，有
$$
           \sup_{n\le R\le n+1}|r_R-r_n|=O_h(1/n).                 \tag{11}
$$
窗权的绝对差总和至多 $C_h/n$。内部每站权差 $O_h(n^{-4})$，边带至多 $O(n^2)$ 站且每站 $O_h(n^{-3})$。单窗最优表有 $p_i^*\lesssim_h n^{-3}$，故按[单站上盖 (3)](optimum.md)有 $d_i(p^*)\lesssim_h g_n$。在[对偶式 (6)](optimum.md)中取较大读数的极大表，另一窗也可只在此支撑上取值给下盖。因此最优值的差至多 $C_h g_n/n$，而各自至少 $c_h g_n$，得 (11)。相同估计给两份联合最优值的相对差为 $O_{h,t}(1/n)$，因为在相同远距下联合最优表仍逐站有 $C_{h,t}n^{-3}$ 上盖，由 (8) 证明中除以两侧质量之前的估计得到。这个上盖不要求处于过渡区，只须固定 $t$。

若 C 成立，$r_n$ 有极限。除 $t=\lim r_n$ 外，两次比较最终有相同方向及正间隔。两份实验均有 $\epsilon\lesssim n^{-2}$，故 (2) 使同一个弱边质量趋零。若 C 失败，(11) 和[最优窗反演](optimum-limit.md)给光滑 $h$，使
$$
                   I=(\liminf r_n,\limsup r_n)\ne\varnothing .
$$
在 $I$ 内，除零测集外每个固定 $t$ 都最终满足 $|r_n-t|\ge n^{-5/4}$，因为删去的邻域总长度可和。对这样的 $t$，$r_n-t$ 在尾部不取零且无限次双向变号。在每一次变号处，(2) 给两次的弱边质量都至多 $e\exp(-c_h n^{3/4})$。充分大时它们的和至多 $e^{-\sqrt n}$，得 (10)。

所以若 C 失败，即使相邻两张输入表的总变动为 $O(1/n)$、两个联合最优值的相对变化同阶，**极大点本身**仍须出现上述两种近乎完全的跳变。固定盒的收缩率不能直接排除这一行为，因为 (10) 中的间距与窗宽之比发散。

幂次 $3$ 只是一个方便取值。改用 $\lfloor n^{2+\eta}\rfloor$，$\eta>0$，删去半径 $n^{-1-\eta/4}$ 的权重邻域，同证可把 $\sqrt n$ 换成 $n^{\eta/2}$。
