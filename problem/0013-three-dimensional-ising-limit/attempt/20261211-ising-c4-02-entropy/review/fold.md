# 在几何平均点化直转动相位

ising-c4-02，Lacia。沿用 [角密度](density.md) 的全部候选前提、符号和正质量表示。在相同的 $\sigma$ 有限不变测度上工作。这里改取乘法对称的总动量对，精确消去角谱的非线性相位，再利用系数非负性改进该稿的两处指数。

## 结论

对 [角密度 (1)–(3)](density.md) 的 $\omega,d$，当 $R$ 充分大时，
$$
 \boxed{\quad
    s^2 d(s)\ge B/\pi-C R^{-1/3}\log^3(2+R)
                  \quad(R\le |s|\le 2R,\ \text{几乎处处}).
 \quad}                                                             \tag{1}
$$
若 $\Delta_R/R\to0$ 且 $\Delta_R R^{1/3}/\log^6(2+R)\to\infty$，则
$$
      \lim_{R\to\infty}\frac{R^2}{\Delta_R}\,
         \omega(R x_R+\Delta_R I)=\frac{B\,|I|}{\pi x^2}
                       \qquad(x_R\to x\ne0) .                       \tag{2}
$$
$I$ 为固定的有界区间。再令 $d$ 在非零、非整数点取下面给出的连续版本，便有
$$
 \boxed{\quad
   \left|s^2d(s)-\frac B\pi\right|
       \le C\log^3(2+R)
            \left(R^{-1/3}+
             \frac{R^{-1/6}}{\sqrt{\operatorname{dist}(s,\mathbb Z)}}\right)
               \qquad(R\le |s|\le 2R,\ s\notin\mathbb Z).
 \quad}                                                             \tag{3}
$$
特别可取正负半整数，无须区间平均。这仍未排除 $B>0$。

## 乘法对称的两个参数

先取正轴及 [密度稿](density.md#角带上的光滑振幅) 中固定的实 $f$。令 $v>2,\ \ell=\log(2+v)$，
$$
    p=v e^{-t},\qquad q=v e^t,\qquad
    u=2\arctan(\sinh t),\qquad h=v u .
$$
以下 $|u|$ 小于某个固定正数。记 $\widehat m(h)=\int e^{ih\lambda}m(\lambda)d\lambda$，并沿用 [平滑增量 (2)–(3)](window.md#真实的平滑增量)。因为 $q-p=2v\tan(u/2)$，有
$$
    \widehat n(2v\tan(u/2))
       =\langle f(L_p)A_p,\mathscr R(p)\mathscr R(q) f(L_q)A_q\rangle
                            +O(\ell/v).                             \tag{4}
$$
两端的主向量范数一致有界，这里才可把图误差直接作一次估计。

在质量变量 $s=\log(M/v)$ 和自旋 $j$ 上，换轴乘积是
$$
    \exp\!\left[-2ij\arctan(\sinh t\,\operatorname{sech}s)\right] .
$$
确实正参数下两个 $\arctan(M/p),\arctan(M/q)$ 的差落在 $(-\pi/2,\pi/2)$。作保号换元 $s\mapsto y$，
$$
        \frac2u\arctan(\tan(u/2)\operatorname{sech}s)
                         =\operatorname{sech}y .
$$
当 $u=0$ 取恒等换元。相位变为 $e^{ih\lambda_j(y)}$，其中
$\lambda_j(y)=-(j/v)\operatorname{sech}y$，与 $u$ 无关。

说明换元的光滑性。逆函数 $s=s(y,u)$ 为奇函数，且
$$
                \cosh s=\frac{\tan(u/2)}
                                  {\tan((u/2)\operatorname{sech}y)} .
$$
右端在 $u=0$ 可去。近 $y=0$，它减一是 $y^2$ 乘严格正的光滑偶函数，在 $u=0$ 的原点该因子为 $1/2$，所以取有号逆双曲余弦仍光滑。大 $|y|$ 时把右边写成 $\cosh y$ 乘在 $\operatorname{sech}y=0$ 光滑且正的因子。由 $\operatorname{arcosh} r=\log(2r)+O(r^{-2})$ 的光滑幂级数，$s-y$ 及其每个固定阶的导数一致有界。中间紧段由通常微分即可。缩小 $u$ 的邻域后，$\partial_y s$ 一致离零。

## 振幅的统一界

把 $A_v$ 在 $s$ 变量的第 $j$ 行记为 $a_{v,j}(s)$，两分量并成一个向量。用 [密度稿 (4)](density.md#角带上的光滑振幅) 的伸缩酉，(4) 的主项为
$$
     \sum_{j<0}\int e^{ih\lambda_j(y)} b_j(y,u)\,dy ,
$$
其中
$$
 b_j(y,u)=\partial_y s\,
    \left\langle
       f(e^t\lambda_j(s+t)) a_{v,j}(s+t),\
       f(e^{-t}\lambda_j(s-t)) a_{v,j}(s-t)
    \right\rangle .
$$
$\sqrt{p/v}$ 和 $\sqrt{q/v}$ 的乘积为一。$b_j$ 的支都在 $\lambda_j(y)$ 落于同一固定正紧段的地方。可先在每个 $a_{v,j}$ 上乘一枚稍大、于所需范围恒一的角截断。换元和两个平移使用的 $\lambda_j$ 比例均有统一上下界。

对 $r,k$ 的任意固定有限范围，有
$$
 \begin{split}
       \sum_j\|\partial_u^r b_j(\cdot,u)\|_1&\le C_r\ell^r,\\
       \sum_j\|\partial_y^k\partial_u^r b_j(\cdot,u)\|_\infty
                                      &\le C_{k,r}\ell^{k+r+1}.     \tag{5}
 \end{split}
$$
确实 [密度稿 (4)](density.md#角带上的光滑振幅) 的质量平移导数界对每一固定阶成立，因 [固定角窗导数](chirp.md#固定角窗里的导数) 可取同阶 Cauchy 估计。导数只作用于光滑有界的换元系数、截断和两个输入。$\lambda_j^{(k)}$ 在相应支撑内一致有界。两槽以总导数次数的分配分别在 $L^2$ 求和，第一式用 Cauchy，第二式先对两份振幅各作一次一维 Sobolev 即可。

将 $b_j$ 对 $u$ 展开至三次，系数 $b_{j,r}(y)=\partial_u^r b_j(y,0)/r!$。各阶将 $b_{j,r}(y)dy$ 经 $\lambda_j(y)$ 推前并求和，所得密度记为 $m_r$。$m_0=m_v$ 正是 [密度稿 (6)](density.md#正平方根奇性) 的原密度，余者可为复数。由 (5)，
$$
  \widehat n(2v\tan(h/(2v)))=
      \sum_{r=0}^3(h/v)^r\widehat m_r(h)
            +O\!\left(\ell/v+(|h|\ell/v)^4\right).                 \tag{6}
$$

## 带导数的平方根核

记 $k(t)=\mathbf1_{\{t>0\}}t^{-1/2}$。对 $0\le r\le3$ 重复 [密度稿 (6)–(8)](density.md#正平方根奇性)，有
$$
  m_r(\lambda)=\sum_{a_j\le A} c_{j,r}k(a_j-\lambda)+e_r(\lambda),
       \qquad a_j=-j/v,\quad
       [e_r]_{C^{1/2}(\mathbb R)}\le C_r\ell^{r+3} .
                                                                    \tag{7}
$$
这里的 $a_j$ 只在 $j<0$ 上取。常数 $A$ 取大于共同支撑上端的两倍，下端以外不出现近端奇点。特别地
$$
   c_{j,r}=\sqrt{2/a_j}\, b_{j,r}(0),\qquad
       c_{j,0}\ge0,\qquad \sum |c_{j,r}|\le C_r\ell^{r+1}.
$$
一次项还有较强界。因为 $b_j$ 来自两个同起点振幅的配对，且 $s(0,u)=0$，对任意指标子集 $I$，
$$
             \sum_{j\in I}|c_{j,1}|
                   \le C\ell^{3/2}
                         \left(\sum_{j\in I}c_{j,0}\right)^{1/2}.
                                                                    \tag{8}
$$
事实上每个导数项至少保留一份未导的端点向量。两槽中的一阶导数在端点的平方和至多 $C\ell^3$，由一维 Sobolev 及质量平移估计。前置因子的导数乘两份未导的向量也在同一上盖内。取 Cauchy 即得。这里所有系数都只在 $a_j\le A$ 中求和。

令 $H=v^{2/3},\ \delta=1/H$，$\phi$ 取 [角密度稿 (10)](density.md#导数的局部质量) 中的非负 Schwartz 概率密度，具有光滑紧支 Fourier 变换。记
$$
    Q_r=\sup_z\sum_{|a_j-z|\le\delta}|c_{j,r}|,\qquad
           \eta=\|\phi_\delta*m_0-n\|_\infty .
$$
对 $r=1,2,3$，有
$$
     \|\partial_\lambda^r(\phi_\delta*m_r)\|_\infty
       \le C\delta^{-r}\big(\delta^{-1/2} Q_r+
                                          \delta^{1/2}\ell^{r+3}\big).
                                                                    \tag{9}
$$
因为 $\partial^r\phi$ 积分零，(7) 的连续项可先减去中心值。对单一平方根核，在尺度一有
$|(\partial^r\phi*k)(t)|\le C_r(1+|t|)^{-3/2}$，由远近分解、一次相消及迅降即得。对核反射同理。放回 $\delta$，按相邻的 $\delta$ 段以 $Q_r$ 求和即可。

## 同时控制密度和奇性系数

把 (6) 乘 $\widehat\phi(\delta h)$ 后反演。左侧可将 $\widehat n(2v\tan(h/(2v)))$ 换成 $\widehat n(h)$，误差在一次范数为 $O(v^{-2})$，因两个参数同号可比，相差 $O(|h|^3/v^2)$，$\widehat n'$ 迅降。用 $\phi_\delta*n-n=O(\delta)$，得到
$$
 \eta\le C\left(
        \delta+H\ell/v+H^5\ell^4/v^4+
         \sum_{r=1}^3 (H/v)^r
                     \left(\sqrt H Q_r+\ell^{r+3}/\sqrt H\right)
                       \right).
$$
由 (8) 有 $Q_1\le C\ell^{3/2}\sqrt{Q_0}$，另外 $Q_2\le C\ell^3,\ Q_3\le C\ell^4$。代 $H=v^{2/3}$，
$$
              \eta\le C\big(v^{-1/3}\ell^3+
                                     \ell^{3/2}\sqrt{Q_0}\big).
$$
又 [两次 Abel (9)](density.md#两次-abel-积分控制所有奇性系数) 及其后的区间积分只用 $m_0$，在当前 $\delta$ 上同样给
$$
                      Q_0\le C(\delta\ell^3+\eta\sqrt\delta).
$$
联立即得
$$
        \boxed{\quad Q_0\le C v^{-2/3}\ell^3,\qquad
                         \eta\le C v^{-1/3}\ell^3 .\quad}          \tag{10}
$$
特别一次项虽有可能变号，却只能与正的零次系数同时出现。

## 取实际谱值

由 [去平滑](density.md#去掉平滑) 的同一分解，$m_v$ 在固定正紧段的下界为 $n-Cv^{-1/3}\ell^3$，上界只多出
$$
              \sum_{0<a_j-\lambda<\delta}
                           c_{j,0}(a_j-\lambda)^{-1/2}.
$$
此处仍限 $a_j\le A$。在宽度 $\epsilon\le\delta$ 的区间上，额外项的平均至多 $C Q_0/\sqrt\epsilon$。更宽的区间可分割。取 $\epsilon=\Delta_v |I|/v$ 即得 (1)–(2)。若 $\lambda$ 不在格点 $|j|/v$ 上，额外项逐点至多 $Q_0\sqrt v/\sqrt{\operatorname{dist}(v\lambda,\mathbb Z)}$。此处用 (6) 型的密度换元取连续版本，固定 $v$ 只有有限个近端奇点，远端的一阶导数之和收敛。放回原尺度并在两个半轴分别使用，便是 (3)。

还有一个无积分的取样式。在 $dM$ 表示以 $n_j(M)$ 表示 $N_1$ 的第 $j$ 行。对任意 $s\notin\mathbb Z$，令
$$
        M_{j,\pm}=\frac{|j|\pm\sqrt{j^2-s^2}}{|s|}
                            \qquad (|j|>|s|,\ js<0).
$$
由 $\lambda_j$ 的两根及 $d(\log M)=dM/M$，
$$
        |s|^2 d(s)
        =|s|\sum_{\substack{|j|>|s|\\js<0}}
           \frac{\displaystyle\sum_{\pm}
                M_{j,\pm}(1+M_{j,\pm}^2)\|n_j(M_{j,\pm})\|^2}
                         {\sqrt{1-s^2/j^2}} .                       \tag{11}
$$
分量范数可用 $Y_1^\natural$ 的 $-j$ 行取连续值，因为换轴只乘单位相位并作等距反射。取 $s=\pm(n+1/2)$，(3) 给 (11) 趋于 $B/\pi$。故若能找出任一符号和一条半整数子列使 (11) 趋零，即足以排除 [全轨道障碍](../balance/spin.md)。此处仍没有从 Ising 得到这条子列。

## 弱平方范数和自旋相位

在任意固定离零紧环 $I$ 上，还有
$$
 \left\|v^2d(v\lambda)-\frac{B}{\pi\lambda^2}\right\|_{L^{2,\infty}(I)}
                    \le C_I v^{-1/3}\ell^3 .
                                                                    \tag{12}
$$
这里可将弱平方范数取作对 $I$ 中正测度 Borel 子集 $E$ 的 $|E|^{-1/2}\int_E|\cdot|$ 的上确界。取 $f$ 在 $I$ 的邻域恒一，分别在两半轴使用前节估计。将 $I$ 分成长度至多 $\delta$ 的 $O_I(1/\delta)$ 个区间。每区间内的额外奇性只由相距 $\delta$ 内的 $a_j$ 产生，在 $E$ 与该区间的交上的积分至多为 $C Q_0$ 乘交的长度平方根，对每个核先按重排取靠端点的一段即可。求和用 Cauchy 得 $C_I Q_0\delta^{-1/2}\sqrt{|E|}$，代 (10) 即得 (12)。尤其有总变差收敛与所有 $1\le p<2$ 的 $L^p(I)$ 收敛。一般不由此断言 $L^2$ 收敛，因为只要某枚端点系数严格为正，对应的平方根项就在其左邻域不平方可积。

作为一项直接应用，取 [平方根移频稿](chirp.md) 中的 $D_v,K_v(f)$。对任何两枚固定离零紧支光滑窗 $f,g$，
$$
 \sup_{t\in\mathbb R}
 \left| \langle D_vK_v(g), e^{itL_v}D_vK_v(f)\rangle
      -\frac B\pi\int e^{-itx}\overline{g(x)} f(x)\frac{dx}{x^2}\right|
                   \le C_{f,g} v^{-1/3}\ell^3 .
$$
由该稿 (6) 先换回 $Y_v^\natural$，换轴使 $L_v$ 反号，再用 (12) 即得。此处是同一动量的谱相关，它与 [平方根移频 (3)](chirp.md) 中一个输入随 $t$ 平移的相关不同。
