# 正反馈的单向跨图代价

取[反向定标 (1)–(8)](feedback.md)的固定水平 $c>0$。本页先在任意两张图 $A,B$ 上比较，各给两组非零非负磁化窗 $V_1,V_2$，下标 $A,B$ 区分所在图。允许各图的站点集、耦合、格距不同，窗内支撑亦可重叠。最后取[临界原格](../../../problem.md)的两个实格距。本文的比较不需要全宽一臂估计、近临界输入或正场混合假设。

## 把一张图选出的方向用到另一张图

写 $N_A(v)=\mathcal N_c(v_1 V_{1,A}+v_2 V_{2,A})$，$v\ge0$。$a_i=N_A(e_i)>0$，$b_i=N_B(e_i)>0$。取 $\rho=(1,e^t)$，$-\infty<t<\infty$。按[反馈对偶 (2)](feedback.md)令
$$
 \begin{aligned}
 D_t(v)&=v_1^2+e^{-t}v_2^2,\\
 \Theta_A(t)&=\max_{v\ge0,v\ne0} N_A(v)^2/D_t(v),\qquad
           r_A(t)=\log\Theta_A(t).
 \end{aligned}
$$
$B$ 同理。取 $v_B(t)$ 为任一可测最优方向，不取其长度。可在 $D_t=1$ 的四分之一椭圆上取角度最小的极大点。把同一对数系数用于另一张图，记
$$
 e_{A\gets B}(t)=r_A(t)-\log\frac{N_A(v_B(t))^2}{D_t(v_B(t))}\ge0 .
$$
实际取样时，图 $B$ 选择两窗的相对剂量，图 $A$ 上只重调这一方向的整体强度。图 $A$ 与 $B$ 各自乘任何整体正磁单位都不影响 $e$。

**跨图定理。** 记 $D(t)=r_B(t)-r_A(t)$。对任意区间 $I$（允许无界），
$$
 \boxed{\qquad
 \frac14\left(\int_I (D')_+\,dt\right)^2
       \le\int_{I\cap\{D'>0\}} e_{A\gets B}(t)\,dt .
 \qquad}                                                           \tag{1}
$$
负部及 $D'<0$ 同样成立。因此
$$
 \begin{aligned}
  \left|\log\frac{a_2/a_1}{b_2/b_1}\right|^2
       &\le\int_\mathbb R e_{A\gets B}(t)\,dt,\\
  \left(\int_I |D'(t)|\,dt\right)^2
       &\le 8\int_I e_{A\gets B}(t)\,dt.                             \tag{2}
 \end{aligned}
$$
第一式中常数一最优。没有在右边加入反方向的试取代价。

## 证明

只用 $N_A$ 在正锥上正齐次、凸、保序，$N_B$ 同理。可把 $N_A(v)$ 写成非负支撑线性型的上确界，具体在内点取支撑梯度并利用保序给各分量非负，再闭包至边界。因此 $\Theta_A(t)$ 是 $l_1^2+e^t l_2^2$ 的上确界，$l$ 遍历这些梯度。$r_A$ 凸，斜率在 $[0,1]$ 内，且
$$
 \max(\log a_1^2,t+\log a_2^2)\le r_A(t)
                  \le L_A(t)=\log(a_1^2+e^t a_2^2).               \tag{3}
$$
上界也可用三角不等式。两端 $r_A-L_A\to0$，导数几乎处处有定义，单调代表从零增加到一。对 $B$，在 $r_B$ 可微的每点，固定最优方向取导数，得
$$
 s_B(t)=r'_B(t)=\frac{e^{-t}v_{B,2}(t)^2}{D_t(v_B(t))}.
$$
这一步不需假定最优方向唯一。对任意实 $z$，在 $A$ 图的参数 $t+z$ 上仍用 $B$ 图在 $t$ 选出的方向，有
$$
 r_A(t+z)-r_A(t)\ \ge\ -e_{A\gets B}(t)-\log(1-s_B(t)+s_B(t)e^{-z}).
$$
置 $k_z(s)=\log(1-s+s e^{-z})+zs$，它在 $[0,1]$ 非负、凹，两端为零。把上式写成
$$
 zD'(t)\le e_{A\gets B}(t)+k_z(s_B(t))
                 +[r_A(t+z)-r_A(t)-zr_A'(t)].                       \tag{4}
$$
两个余项都非负，而且各自全线积分至多 $z^2/2$。方括号项恰好积分为 $z^2/2$，因为 $r_A''$ 是总质量一的正测度，余项是斜率差的三角核积分。另一项用凹函数的切线界，
$$
 \begin{aligned}
 \int_{\mathbb R}[k_z(s_B)-k_z(L'_B)]
 &\le \int_{\mathbb R} k_z'(L'_B)(r_B-L_B)'\\
 &=-\int_{\mathbb R} k_z''(L'_B)L_B''(r_B-L_B)\le0.
 \end{aligned}
$$
边界项由 (3) 消掉。$k_z(L'_B(t))=L_B(t-z)-L_B(t)+zL'_B(t)$，故同样积分为 $z^2/2$。可先在有限区间用切线界再取极限。

将 (4) 限制在 $I\cap\{D'>0\}$，固定 $z>0$，积分后得到 $z\int_I(D')_+\le\int_{I\cap\{D'>0\}}e+z^2$。优化 $z$ 得 (1)，用负 $z$ 得另一半。由两端 $D(+\infty)-D(-\infty)=2\log[(b_2/b_1)/(a_2/a_1)]$ 给 (2)。

若每张图内部两窗均只是同一磁化的正倍数，则 $N_A(v)=a_1v_1+a_2v_2$、$N_B(v)=b_1v_1+b_2v_2$。此时最优方向为 $(b_1,e^t b_2)$，代价等于
$$
 \log(a_1^2+e^t a_2^2)+\log(b_1^2+e^t b_2^2)
        -2\log(a_1 b_1+e^t a_2 b_2).
$$
这是同一 $\log(1+e^t)$ 的中心二阶差，步长为 $|\log[(b_2/b_1)/(a_2/a_1)]|$。全线积分是步长平方，故常数最优。

## 真实两格距的可积检验

对固定 $p,f\in C_c^\infty(\mathbb R^3)_+\setminus\{0\}$，取 $V_{1,R}=M_{1/R}(p),V_{2,R}=M_{1/R}(f)$。图 $A$ 对应实宽 $R$、图 $B$ 对应 $S$。由[反馈单位的可比性和反演](feedback-limit.md)，
$$
 \boxed{\quad
 \mathrm C\quad\Longleftrightarrow\quad
   \forall f,\quad\lim_{R,S\to\infty}
        \int_\mathbb R e_{R\gets S}(t)\,dt=0 .
       \quad}                                                       \tag{5}
$$
参照 $p$ 只定一次。右向左用 (2) 得每个 $N_R(e_2)/N_R(e_1)$ 全尾 Cauchy，再按[反馈极限稿](feedback-limit.md)的独立副本恢复。只需检验 $R/S\to\infty$ 且 $S\to\infty$ 的单向代价，因为任意两枚子列极限的实现列可交错抽取。

反向，若 C 成立，则对任何固定紧 $t$ 区间，归一后的两份 $N$ 在 $D_t(v)=1$、$v\ge0$ 上一致趋于同一正函数。确实每个固定 $v$ 的收敛用[实轴上确界的传递](feedback-limit.md#上确界的传递)，方向上的一致性用三角不等式和窗间可比性。故 $e_{R\gets S}$ 在该区间一致趋零。两端还有可积的共同上盖，甚至无需 C。令 $a_1=b_1=1$，两窗间单位可比给 $a_2,b_2$ 位于固定正紧区间，$r'_B(t)\le r_B(t+1)-r_B(t)\le C e^t$。故在负端
$$
 0\le e_{R\gets S}(t)\le\log(1+a_2^2 e^t)-\log(1-s_B(t))\le C' e^t .
$$
正端交换两窗。中间紧段的上盖由 $N_A(v)\ge\max(v_1,a_2v_2)$ 得到。支配收敛完成证明。

由共同尾界，(5) 还可以取任意事先固定、在整条实轴上几乎处处正且可积有界的密度，对单向代价求均值。该均值趋零等价于 (5)，因为紧区间上代价有界，Lebesgue 测度对带权测度绝对连续。单独舍去整个开区间没有从这里得到等价性。


## 单个反馈比与四次交叉试取

因 $f$ 遍历所有正窗，系数 $e^{t/2}$ 可以吸入第二张窗，故另有
$$
  \mathrm C\quad\Longleftrightarrow\quad
      \forall f,\quad e_{R\gets S}^{p,f}(0)\to0.                    \tag{6}
$$
在选择方向时可取对 $v_2/v_1$ 最小的最优方向，保持缩放相容。于是单个参数的条件逐点给出每个 $t$ 的条件，再用共同可积上盖。若允许两边各自多做一次交叉试取，代价之和为
$$
 e_{R\gets S}(t)+e_{S\gets R}(t)
 =2\log\frac{N_R(v_R) N_S(v_S)}{N_R(v_S) N_S(v_R)}\ge0 .
$$
所以只需检验两窗反馈对换后的这个无量纲比值是否趋一。

## 同图与跨图的熵等式

这里回到有限多组磁化读数 $V_i$，写 $P(h)=\log E_0e^{h\cdot V}$。在正解 $h=\rho m$ 和 $k=\nu n$ 处令 $m=\nabla P(h)$、$n=\nabla P(k)$、$p=\rho m^2$、$q=\nu n^2$，乘方按分量。记 $D_\Phi(\nu,\rho)=\Phi(\nu)-\Phi(\rho)-\frac12(\nu-\rho)\cdot m^2$。$\mu_h$ 表实磁源倾斜的自旋律，$Q_h$ 表各色鬼边计数律，$d(p,q)=\sum_i[p_i\log(p_i/q_i)-p_i+q_i]$。由[端点稿的配分恒等式](endpoint.md)和[自洽对偶](feedback.md)，
$$
 \begin{aligned}
 D_{\rm KL}(\mu_h\Vert\mu_k)
    &=\tfrac12\sum_i\nu_i(n_i-m_i)^2+D_\Phi(\nu,\rho),\\
 D_{\rm KL}(Q_h\Vert Q_k)
    &=\tfrac12 d(p,q)+\tfrac12\sum_i m_i^2 d(\rho_i,\nu_i)
                         +D_\Phi(\nu,\rho).
 \end{aligned}                                                      \tag{7}
$$
第一式直接用 $P(k)-P(h)-m\cdot(k-h)$；第二式用 $P(k)-P(h)+\sum p_i\log(h_i/k_i)$。$D_\Phi\ge0$ 来自 $\Phi$ 的凸性。特别由[端点熵的上盖 (2)](endpoint.md)得 $\sum_i m_i^2 d(\rho_i,\nu_i)\le d(p,q)$。若两图有相同反馈系数 $\rho$，分别有正解 $h=\rho m$、$k=\rho n$，写 $\Delta P=P_B-P_A$，不用比较两图样本本身的相对熵，就有
$$
 \begin{aligned}
 0\le\Delta P(k)-\Delta P(h)
  &=\sum_i\rho_i(n_i-m_i)^2
     -D_{\rm KL}(\mu^B_k\Vert\mu^B_h)
     -D_{\rm KL}(\mu^A_h\Vert\mu^A_k).
 \end{aligned}                                                      \tag{8}
$$
等式由直接相加，不等式由 $\Delta P(h)\le \Phi_B(\rho)-\Phi_A(\rho)\le\Delta P(k)$。每个相对熵内部均只改变同图的外场，故格点数、底边集都可不同。

以上给出了跨图方向代价对所有窗间单位差的定量控制，仍缺使两格距间最优方向可以低代价互换的估计。

## 单向代价精确等于一族二色相对熵

对有限非零的两行磁化，另用源的对数比 $w$，令
$$
 \begin{aligned}
  K_A(w)&=\log N_A(1,e^w),\\
  p_A(w)&=K_A'(w)
     =\frac{e^w E_{h_A} V_{2,A}}
            {E_{h_A}(V_{1,A}+e^w V_{2,A})},\qquad
    h_A=\tau_A(w)\,(1,e^w).
 \end{aligned}                                                       \tag{9}
$$
$\tau_A(w)$ 是[反馈稿 (5)](feedback.md)在这一射线上的唯一最优剂量，由 $P(h_A)-\frac12 h_A\cdot m(h_A)=c$ 定出。沿射线的严格导数保证光滑性，(9) 由包络公式。$p_A$ 正是按总端点数重权后抽一个端点属于第二行的概率。两行若在原格上重合，仍可用两种鬼边颜色区分。

有精确等式
$$
 \boxed{\quad
 \int_\mathbb R e_{A\gets B}(t)\,dt
     =2\int_\mathbb R
       D_{\rm KL}(\operatorname{Bern}(p_A(w))\Vert
                        \operatorname{Bern}(p_B(w)))\,dw .
 \quad}                                                             \tag{10}
$$
左边允许 $B$ 独自做最优方向选择再送给 $A$，右边则是两张图各自施加相同颜色比，只调各自总剂量。结合 (2)，颜色的对数比整个半轴积分能以尖锐常数控制跨图两窗的单位比。

### 系数坐标的曲率

有
$$
     p_A(1-p_A)\le p_A'\le2p_A(1-p_A),\qquad
             0<p_A<1 .                                             \tag{11}
$$
第一式左侧为 $r\mapsto N_A(1,r)$ 凸的对数坐标形式，右侧来自 $r\mapsto N_A(1,\sqrt r)^2$ 的凹性。后者用[反馈对偶 (2)](feedback.md)写成正仿射函数的下确界。该对偶对汇总成行的 $V_i$ 仍成立，因为行内外场系数非负，GHS、FKG 与严格射线凹性用于 $P(h_1,h_2)$ 的证明不变。由 (11)，$p_A$ 严格递增，从零到一且 $2w-\log(p_A/(1-p_A))$ 非减。

### 交换最优方向和源比

令 $l(z)=1/(1+e^{-z})$，$a(p)=\log(p/(1-p))$。按方向 $v=(1,e^w)$，图 $A$ 的待最大化函数为
$$
          2K_A(w)-\log(1+e^{2w-t}),
$$
沿 $w$ 求导得 $2[p_A(w)-l(2w-t)]$，其符号即 $t-T_A(w)$ 的符号，$T_A(w)=2w-a(p_A(w))$。故在 $t$ 上选出的最优方向 $w_A(t)$ 是非减函数 $T_A$ 的广义逆，端点允许 $\pm\infty$。有平台时只需忽略至多可数个 $t$。把 $e_{A\gets B}$ 写成上述导数从 $w_B(t)$ 到 $w_A(t)$ 的有向积分。其被积量连同方向非负，可用 Tonelli。交换后得
$$
 \begin{aligned}
 \tfrac12\int e_{A\gets B}(t)\,dt
    &=\int dw \int_{T_A(w)}^{T_B(w)}
                         [p_A(w)-l(2w-t)]\,dt\\
    &=\int dw \int_{a(p_B(w))}^{a(p_A(w))}
                         [p_A(w)-l(z)]\,dz .
 \end{aligned}
$$
内层正是 Bernoulli 相对熵，证明 (10)。

### 颜色的单一提问

固定 $p$，则
$$
 \boxed{\quad \mathrm C\ \Longleftrightarrow\
      \forall f,\quad
      \lim_{R\to\infty} p_R^{\,p,f}(0)\ \text{存在} .\quad}            \tag{12}
$$
每次只施加两种颜色等系数的实场，总量由同一个 $c$ 自洽定出。

若右侧成立，则把 $f$ 换为 $e^w f$ 得全部 $w$ 的收敛。因为 $K_R(-\infty)=\log N_R(1,0)$，$K_R(w)-w\to\log N_R(0,1)$ 于正端，直接有
$$
 \log\frac{N_R(0,1)}{N_R(1,0)}
       =\int_{\mathbb R} [p_R(w)-1_{\{w>0\}}]\,dw .                 \tag{13}
$$
两端一致尾界同 (3)，用 $K_R$ 的凸性和 $\max(a_1,a_2e^w)\le N_R(1,e^w)\le a_1+a_2 e^w$ 得 $O(e^{-|w|})$。于是单位比收敛。反向 C 及 (5)、(10) 给两列在所有 $w$ 上的颜色概率差的平方积分趋零，因为 Bernoulli 相对熵至少为概率差平方的两倍。由 (11) 的统一 Lipschitz 界，概率差的上确界也趋零。证明中不要求先判定切线的最优标量剂量是否有限。

## 两个方向的总损失与阈值宽度的运输

由 (3)，$\mu_A=r_A''$ 是实线上的概率测度，导数按分布理解，允许有原子。可视作两份反馈权之间转移的对数位置分布。其两尾至多指数衰减，均值为 $2\log(a_1/a_2)$。后者把分布函数 $r_A'$ 与 $1_{\{t>0\}}$ 之差在实线上积分即得。则
$$
 \boxed{\quad \tfrac12 W_2(\mu_A,\mu_B)^2
   \ \le\ \int_{\mathbb R}[e_{A\gets B}+e_{B\gets A}]\,dt
   \ \le\ W_2(\mu_A,\mu_B)^2 .\quad}                               \tag{14}
$$
两个常数都不能改进。

为证，令 $x_A(s)=p_A^{-1}(s)$，$0<s<1$。由 (11)，$x_A$ 转为 logit 坐标后斜率在 $[1/2,1]$ 内。由 (10) 的换序证明，$\mu_A$ 的分位函数为 $q_A(s)=2x_A(s)-a(s)$，其中 $a(s)=\log(s/(1-s))$。确实最优方向 $w$ 使 $t=T_A(w)$，$r_A'(t)=p_A(w)$；平台沿分位次序映成同一点。两图的分位差为 $2(x_A-x_B)$，故单调运输给
$$
 W_2^2=4\int_0^1 (x_A(s)-x_B(s))^2\,ds .
$$
另一方面，两个 Bernoulli 相对熵之和为
$$
      (p_A-p_B)[a(p_A)-a(p_B)] .
$$
把第一个因子写成两概率之间的有向积分，再按 $s$ 交换次序。对每个 $w$ 位于 $x_A(s),x_B(s)$ 之间，因 $a(p_A(w))$ 和 $a(p_B(w))$ 的斜率都在 $[1,2]$ 内，且各自在对应端点等于 $a(s)$，
$$
       |x_A(s)-x_B(s)|
       \le |a(p_A(w))-a(p_B(w))|
       \le 2|x_A(s)-x_B(s)|.
$$
对 $w$ 和 $s$ 积分，用 (10) 即得 (14)。顺带得到 $W_1=2\int_{\mathbb R}|p_A(w)-p_B(w)|\,dw$。

两图内各自成比例的两窗给下沿。两个独立高斯窗的二范数使 logit 斜率为二，给上沿。该极限可在有限图类中用两组不交的独立公平自旋和除以各自个数的平方根、再乘固定不同系数实现。中心极限定理和共同指数矩上盖给各方向的 $\mathcal N_c$ 收敛；由 (11) 得导数收敛；两端的指数尾由 (3) 统一控制。因此两端常数在铁磁图上同样尖锐。

另有不求最优方向导数的局部形式。对任意可测 $I\subset(0,1)$，若两图的 $q_A,q_B$ 在 $I$ 上都落在某个区间 $J$ 内，(10) 的 Tonelli 积分在这些 $s$ 上只用 $J$ 中的代价。具体地，同一 $s$ 上 $w$ 介于 $x_A(s)$ 与 $x_B(s)$ 之间，由 $T_A,T_B$ 各自非减且 $T_A(w),T_B(w)$ 的次序，二者均介于 $q_A(s),q_B(s)$ 之间。故
$$
 \tfrac12\int_I |q_A-q_B|^2\,ds
    \le\int_J(e_{A\gets B}+e_{B\gets A})\,dt .
$$
这里可直接在 (10) 交换积分前观察，固定 $w$ 时合并两个方向的被积函数，所得为 $2|p_A(w)-p_B(w)|$ 乘 $t$ 落在两张 $T$ 图之间的指示。再将该概率差展开为 $s$ 的积分即可。

## 最优剂量下的可逆 Markov 核

沿任意多行正源剂量 $v_i=e^{x_i}$，置 $K(x)=\log\mathcal N_c(\sum_i v_i V_i)$，$h=e^a v$ 是最优源。$m_i=E_h V_i$，$\Gamma_{ij}=\operatorname{Cov}_h(V_i,V_j)$。定义
$$
 D=\operatorname{diag}(h_i m_i),\quad
 B_{ij}=h_i h_j\Gamma_{ij},\quad r=(D-B)\mathbf1,\quad
 P=\mathbf1^\top D\mathbf1,\quad \pi=D\mathbf1/P .
$$
此节 $P$ 是平均总端点数。正源 GHS 严格割线界给 $r_i>0$。有
$$
 \begin{aligned}
 Q&=D^{-1}\left(B+\frac{rr^\top}{\mathbf1^\top r}\right),\\
 \nabla K&=\pi,\qquad
 \nabla^2 K=D_\pi(I+Q)-2\pi\pi^\top .                              \tag{15}
 \end{aligned}
$$
确实极大化
$\frac12\log[2(\log E e^{h\cdot V}-c)]-a$，在最优点对 $x$ 的 Hessian 为 $(D+B)/P-2\pi\pi^\top$。同 $a$ 的混合列是 $-r/P$，$a,a$ 项为 $-\sum r_i/P$。取 Schur 补即得 (15)。$Q$ 逐项非负，$Q\mathbf1=\mathbf1$，按 $\pi$ 可逆，谱在 $[0,1]$ 内。这里可逆指详细平衡，容许零特征值。它先从 $h_i\Gamma_{ij}/m_j$ 的响应得到一份有损失的转移（以 $j$ 为出发站），再按与出发站无关的 $r/\sum r_i$ 补回流失质量。

给这些行分两色，同一物理站的两份权也可单列。第二色指示为 $I$，给第二色再加对数剂量 $w$。另取一条参数路径 $\tau$，各行的对数速度为 $A_i$，不含极值所用的公共 $a$。记 $p=\pi(I)$，对实函数 $g$ 写
$$
 \Delta_\pi g=E_\pi[g\mid I=1]-E_\pi[g\mid I=0].
$$
由 (15) 得
$$
 \begin{aligned}
 \partial_w p &= p(1-p)(1+\Delta_\pi QI),\\
 \partial_\tau p &= p(1-p)\Delta_\pi (I_{\rm op}+Q)A,\qquad
                     0\le\Delta_\pi QI\le1 .
 \end{aligned}                                                      \tag{16}
$$
$I_{\rm op}$ 是恒等算子。因而若 $A_i\in[a_-,a_+]$，有 $|\partial_\tau p|\le2(a_+-a_-)p(1-p)$。沿每个转移分位 $s$，取 $w=x_\tau(s)$ 使第二色概率等于 $s$，由上节 $q_\tau(s)=2x_\tau(s)-a(s)$ 得
$$
   \partial_\tau q_\tau(s)
    =-2\,\frac{\Delta_\pi (I_{\rm op}+Q)A}{1+\Delta_\pi QI} ,
       \qquad |\partial_\tau q_\tau(s)|\le4(a_+-a_-).               \tag{17}
$$
故即使最优反馈比有平台，对应的分位坐标仍然可微。由 (14)，同一光滑路径任意两时刻的距离可用 (17) 的带号积分控制，具体为
$$
 W_2^2(\mu_{\tau_1},\mu_{\tau_2})
   =4\int_0^1
      \left|\int_{\tau_1}^{\tau_2}
          \frac{\Delta_\pi(I_{\rm op}+Q)A}{1+\Delta_\pi QI}\,d\tau
      \right|^2 ds .                                               \tag{18}
$$
这里只固定一枚分位，所用 $w$ 由该分位决定，内积分宜保留符号。

回到原格，可取 $V_i$ 为两份站点表中各个站的自旋，$\tau=\log R$，物理窗 $g$ 的对数速度是 $-3-x\cdot\nabla\log g$。举例，以 $(1+|x|^2)^{-4}$ 为参照窗，另一窗取任一非负紧支光滑窗加任意小的正常数倍参照窗。两份速度均有界，窗的幅度和导数在紧参数段按格站绝对可和，故可先作有限截断再逐站求和，最优剂量导数由隐式方程传递。这些带尾窗也足以检验 C。由[零场半范数界](absolute.md#格点输入与紧性)，截去其远尾对固定参考单位下的 $\mathcal N_c$ 影响一致趋零。反过来将添加的尾系数送零，得到每个紧支正窗的单位比，便可用 (5) 的反演。

于是只须在每份这样的窗对上，让 (18) 右侧在任意两晚时刻趋零，便等价于 C。这里的速度只含一枚端点的颜色与位置，以及一次由有场截断二点补完的可逆转移。各项的一致有界性并不保证长期积分的尾部消失。
