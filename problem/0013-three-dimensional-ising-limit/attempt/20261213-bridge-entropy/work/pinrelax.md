# 任意周期保留集都迫使单向重抽速度在端点归零

## 1　结论

沿用[多步稿](stepflow.md)及其候选输入。取非空周期集 $S\subset\mathbb Z^2$，把 $\eta=P_0$ 的 $S$ 站保留，$U=S^c$ 任意。记
$$
 C_S f=E[E[f(\eta)\mid\eta_S,\xi]\mid\eta],
 \qquad \xi=P_{-1},\qquad L_p=(1-p)T+p C_S .
$$
$T$ 为真实一步转移。本稿另用结果库的
$\texttt{wall-to-height-covariance-bounds}$、
$\texttt{wall-to-outer-spin-factorization}$、
$\texttt{outer-spin-sensitivity-comparison}$
及其前提，以及[位移稿第 2 节](clockplane.md)的两半壁三次方估计。以下为纸面候选。对非空周期集，下文引用的多步稿 (16) 已由[有效速度稿第 5–6 节](stairtime.md)给出，因 $p<1$ 时至少保留比例 $1-p$ 的真实一步。

取 $u=E[X_m\mid\eta]$，$X_m=\sigma_{(0,m)}/g_m$，$g_m^2$ 是轴向二点。它是[位移稿 (10)](clockplane.md)高磁点有界替身的面预测，略去固定的常数。写 $H=m(I-T), J=m(I-C_S)$。有
$$
 \boxed{\quad
 \lim_{p\uparrow1}\limsup_{m\to\infty}
   \left(\|u\|^2-\lambda\langle u,(\lambda+(1-p)H+pJ)^{-1}u\rangle\right)
                     =0,\qquad \lambda>0.
       \quad}                                                       \tag{1}
$$
$p=1$ 也有同样的零极限。这里 $u$ 随 $m$ 改变。对任意 $n\le Bm$，同样有 $\|u\|^2-\langle u,L_p^n u\rangle$ 的上述极限为零，按正压缩的标量谱比较即可。这些结果不要求速度已存在。

因而若采用[多步稿 (16)](stepflow.md)的速度前提于这枚探针，则
$$
                  b(1-)=0,\qquad \nu_S(\{0\})=0 .                 \tag{2}
$$
确实 $\langle u,Hu\rangle\ge c_*>0$、$\|Hu\|\le C$、$\|u\|\le C$，见该稿第 2、7 节。谱在某个固定正紧段的质量有正下盖。由 (1) 得第一式，按该稿 (17) 和有界收敛得第二式。特别若 $S^c$ 也非空，$b$ 在整个 $0\le p<1$ 上严格凹，因 $\nu_S$ 总质量 $2(1-h(S))>0$。这没有给出任意周期下 $(1-p)$ 倍的统一上盖或零点以外的谱隙。

核心是只在 $U$ 中先热浴一段**有限格时间**。若磁预测仍有大量未耗散的梯度，借稠密的已钉站传入一个有固定符号的探针。该探针取高 $r$ 和高 $M$ 的条件磁协方差，$1\ll r\ll M$。自由贴壁臂使它相对于单站梯度至多损失 $r^{1/2-\kappa}$。改变任意其它站的一、二阶差分的二次合成至多花 $r^{-1/2}$。两份幂的严格差用于排除未耗散部分。特别不需要宣布删去任意周期站后，两座相通的临界半空间有统一单站 Poincaré 界。

## 2　两高度协方差的一、二阶差

改用半差 $D_i f=(f(\eta^{i,+})-f(\eta^{i,-}))/2$，不读取第 $i$ 站自身的值。$\Gamma_\eta$ 表给定 $\eta$ 的上半空间协方差。固定水平位置 $j$，写 $X_{r,j}=\sigma_{(j,r)}/g_r$。取 $M\ge 10r$，$r\ge10$。令
$$
 V_j=r^{-3/2}\Gamma_\eta(X_{r,j},X_{M,j}),\qquad
 W_j=\tfrac12(V_j(\eta^{j,+})+V_j(\eta^{j,-})).
$$
于是 $W_j\ge V_j/2\ge0$，不读 $j$。有
$$
 \begin{aligned}
          E W_j^2&\le C M^{-3},\\
       \sum_i E(D_i W_j)^2+\sum_{i,k} E(D_kD_i W_j)^2
                              &\le C r^{-1} M^{-3}.               \tag{3}
 \end{aligned}
$$
只需证明 $V_j$ 版，因为有限能允许把 $j$ 任意固定，半差对其它站交换。第一行即结果库 $\texttt{vertical-pair-covariance-second-moment}$。第二行可用同一个至多四端的论证。

### 条件累积量的树估计

先取 $a=(j,r), b=(j,M)$ 两端，再取一或两枚互异的第一层站 $c=(i,1),d=(k,1)$。改变底面第 $i$ 站只改 $c$ 的实场。将改变的场在 $[-\beta_c,\beta_c]$ 中积分，$D_i$ 或 $D_kD_i$ 作用于 $\Gamma_\eta(X_{r,j},X_{M,j})$ 所得恰是三端或四端的联合累积量在一或两实场参数下的积分，再除以二或四。$c,d$ 用普通自旋。两站相同则二次半差为零。在这些有限改场下以下估计逐参数一致。

各端的高度记作 $l_x$，水平坐标为 $z_x$，边长取
$$
                   s_{xy}=\max(l_x,l_y,|z_x-z_y|_\infty).
$$
在这些端点上按边长递增作 Kruskal 合并，同长任选固定次序。记树为 $\mathcal T$，最大边长为 $s_*$，相应合并树的叶标签为 $l_x$，每次合并的父标签为该次所用的边长。则联合累积量 $K$ 满足
$$
              E|K|^2\le C\frac{r^3 M^3}
                      {s_*^3\prod_{e\in\mathcal T}s_e^3}.          \tag{4}
$$
这里的平均只对底面真实图样取一次。

证明如下。对合并树的每个非根结点 $A$，以 $l_A$ 和 $L_A$ 表自身标签和父标签。簇内所有端都在以其中一枚的水平投影为心、半宽 $4l_A$ 的贴壁半盒内。簇外任何一端距内端的 $s$ 长度至少 $L_A$。若 $L_A/l_A$ 大于充分大绝对常数，在该心取两张半宽 $8l_A$ 和 $\lfloor L_A/100\rfloor$ 的半壁。可以把倍率门槛取到超过一万，令外壁留有绝对倍数缓冲。不同簇的这些环带要么互隔，要么大环带内孔严格包住小环带。具体地，对两枚不相交且均选壁的簇，两侧高度都小于各自父标签的万分之一，它们间的水平距离至少是两个父标签的较大者。对嵌套簇，内簇外半径至多是外簇自身标签的百分之一，中心偏移至多是其三倍。簇外高站也在所取盒外。故各环带条件在实际底面上所读的记录有固定比例的分隔。

对 $a,b$，先在距各自点固定小比例高度处取完整立方壁，以给定此壁的预测代替归一磁点，一致有界。最近邻分隔使所有含或不含此点的联合矩保持，这两枚壁不碰上述任何环带，且分别位于相应的内端一侧。实场修改只在第一层。若某高度有界，可直接保留点。整个系统此时仅有至多四份有界读数。

给定真实底面图样，按自外到内的次序生成这些壁记录。每个被选环带有一枚从外半壁到内半壁的条件核，核只需固定外壁求内侧边际，半空间分隔保证外部其它资料不改变它。任意两行的全变差至多 $C b_A$，其中 $b_A$ 为该环带的极端对数交叉比。它只读环带下的中面自旋，且
$$
                      E b_A^2\le C(l_A/L_A)^3
$$
由[位移稿 (4)](clockplane.md)。所改的一两根自身落在环带以外，故不变。未选环带的部分只用通常的条件核，同时产生多个子壁时允许它们有任意相关。按分隔，分属互离子盒的内部在给定各自壁后独立。

把任一选中核全部改成同一固定行，该簇的全部内端立即与其它端独立，联合累积量即为零，其他各核是否作此改动均可。所以对每个选中核取原值与固定行之差的交替求和，所得仍是原累积量。按累积量的有限个矩乘积展开，对同一核在多个矩中的出现作望远镜，每个被选环带至少挣到一个 $C b_A$。其余核均为概率核，故 $|K|\le C\prod_A b_A$。这是有限树的条件抽样，既不要求各壁独立，也不要求改变实场后保留原格赔率的下盖。

底面各环读数的联合律相对各自边际积有共同上盖。确实每个最内环带和所有余带隔着该小盒固定倍率的外缓冲，按[位移稿第 2 节](clockplane.md)的两端相对混合依次剥离即可。由此
$$
                         E|K|^2\le C\prod_{A\ne{\rm root}}
                                                 (l_A/L_A)^3 .
$$
未选环带对应的因子以固定常数补回。每个合并结点有两个子结点，约去内标签即可得 (4)。

### 对可动站求和

$s_*\ge M$，故 (4) 乘 $r^{-3}$ 后至多是 $C\prod_{e\in\mathcal T}s_e^{-3}$。树只有有限多种，可逐一取上盖求和。从 $b$ 到 $a$ 的路径中删掉紧接 $b$ 的第一条边，该因子至多 $M^{-3}$。留下的两棵树分别以 $a,b$ 为根。先从非根末端求和，对每条动站连动站的边只支付 $\sum_{z\in\mathbb Z^2}(1\vee|z|_\infty)^{-3}<\infty$，而每条动站直接连到根的边支付至多 $C/l_{\rm root}$。至少一条边直接连到根，故有 $C/r$ 的增益。对参数积分用 Cauchy，即证 (3)。


## 3　稠密保留站上的探针

设 $S$ 的覆盖半径为 $L<\infty$，即每个 $i\in U$ 能指定一个 $j=j(i)\in S$，$|i-j|_\infty\le L$。常数允许依赖 $L$。以下固定一个充分大的 $r$，$m$ 比 $r+L$ 大充分多。对每个 $j\in S$ 在 (3) 取
$$
                         M_j=\lfloor c'(m+|j|_\infty)\rfloor
$$
代 $M$，其中 $c'>0$ 为足够小的固定数。则
$$
 \begin{gathered}
       \sum_{j\in S} E W_j^2\le C/m,\quad
       \sum_{j\in S}\left(\sum_i E(D_i W_j)^2+
                       \sum_{i,k}E(D_kD_i W_j)^2\right)\le C/(mr),\\
              0\le D_i u\le C_L r^{1/2-\kappa} W_{j(i)}
                                      \qquad(i\in U).               \tag{5}
 \end{gathered}
$$
$\kappa>0$ 为自由贴壁臂上盖指数超过一的余量，可缩小至 $<1/2$。首行由 $\sum_j M_j^{-3}\lesssim1/m$。第二行是逐图样估计，说明如下。

以 $y_i=\sigma_{(i,1)}$ 表站面上方第一层。单键全翻号给 $D_i u\asymp\Gamma_\eta(y_i,X_m)$。具体地改变第 $i$ 站时正侧权乘 $e^{-2\beta_c\eta_i y_i}$，均值差正比于和 $y_i$ 的协方差，分母有统一上下盖。令 $a_i^*(s)$ 为给定整面、保留根实场，离第一层根半径 $s$ 的正侧半壁改成全正与全负所产生的磁化差。它随 $s$ 增大非增。按结果库 $\texttt{wall-to-height-covariance-bounds}$，
$$
 \Gamma_\eta(y_i,X_m)
      \lesssim a_i^*(\lfloor c_1(m+|i|_\infty)\rfloor)
      \lesssim \Gamma_\eta(y_i,X_{M_j,j})
      \lesssim_L\Gamma_\eta(y_j,X_{M_j,j}).
$$
中间一步选 $c'$ 小，使第二个目标使用该条的固定横距比下盖时，其根壁半径不大于第一处的根壁半径；此时 $|i-j|\le L\ll M_j$。最后一步是固定距离比较。由 FKG，给定 $y_i$ 作全协方差分解有
$\Gamma_\eta(y_j,X)\ge\Gamma_\eta(y_j,y_i)\Gamma_\eta(y_i,X)/\operatorname{Var}_\eta y_i$
于任何递增 $X$。第一层一条长 $O(L)$ 的路径在给定其余站时有严格正、只依赖 $L$ 的端点协方差下盖，路径场有界，再由 FKG 平均即得。

接着用结果库 $\texttt{wall-to-outer-spin-factorization}$ 及 $\texttt{outer-spin-sensitivity-comparison}$，在同一竖线 $j$ 上取中介尺度 $r$，
$$
       \Gamma_\eta(y_j,X_{M_j,j})
          \lesssim a_j^*(\lfloor c_2 r\rfloor)
                           \Gamma_\eta(X_{r,j},X_{M_j,j}).
$$
由[方差稿第 3 节](cap.md)的共同实场及自由贴壁臂上盖，根振荡至多 $C r^{-1-\kappa}$。再用 $W_j\ge V_j/2$ 即得 (5)。

## 4　对保留站作分部

在整张面真实律下，记 $m_i=E[\eta_i\mid\eta_{\ne i}]$，$a_i=1-m_i^2$。$\bar f^{\,i}$ 表对第 $i$ 站两个值作等权平均。由有限能及原格赔率，
$$
   a_i\ge c>0,\qquad 0<D_i m_j\le C(1+|i-j|)^{-2-2\kappa}
                       =:K_{ij}\quad(i\ne j).
$$
对 $|i-j|\le L$ 还有严格下盖 $c_L$，因为面内最近邻有直接耦合，其他位置用给定整面的半空间在第一层作固定长度的连接，比较实场协方差，如第 3 节末。对上盖，给定面上其余站后，两站对数交叉比由上下两半空间相加，用[方差稿 (11)](cap.md)中的两端贴壁比较。

若 $t_j$ 不读 $\eta_j$，定义
$$
                Z(t)=\sum_j (\eta_j-m_j)t_j .
$$
先对有限和有
$$
          \|Z(t)\|_2^2
             \le C\sum_j E|t_j|^2 + C\sum_{i,j}E|D_i t_j|^2 .       \tag{6}
$$
这是离散梯度分部式。为完整起见，令 $K_{ii}=0$。用 $E[(\eta_i-m_i)v]=E[a_iD_i v]$，展开
$$
 D_i Z(t)=t_i+\sum_{j\ne i}
       \big((\eta_j-\bar m_j^{\,i})D_i t_j
                          -(D_i m_j)\bar t_j^{\,i}\big).
$$
与 $a_i t_i$ 配对后求和。在权 $a_i\,d\mu$ 下，给定除 $i,j$ 外的记录后，$\eta_j$ 的均值与 $\bar m_j^{\,i}$ 相差至多 $C K_{ij}$。确实 $a_i$ 在 $j$ 改动时变化至多 $C K_{ij}$，且未乘权的对应均值介于 $m_j$ 的两个值之间。$D_i t_j$ 不读 $i,j$，$t_i$ 不读 $i$，故去掉此均值后，剩余配对按另一站的一维分部由 $C E|D_j t_i D_i t_j|$ 控制。换均值误差及最后一项用 $K$ 的行列和、有界翻号密度比及 Cauchy 上盖，即得 (6)。

取 $t_j=W_j$ 于 $j\in S$，其余为零，记 $Z=Z(t)$。由 (5)、(6) 此和在二次下收敛且
$$
 \begin{aligned}
         \|Z\|_2&\le C m^{-1/2},\\
        D_i Z&=-\sum_{j\in S}(D_i m_j)\bar W_j^{\,i}+E_i,\qquad i\in U,\\
        \sum_{i\in U}\|E_i\|_2^2&\le C/(mr).                       \tag{7}
 \end{aligned}
$$
这里 $E_i$ 是余项，不是条件期望。确实在
$E_i=\sum_{j\in S}(\eta_j-\bar m_j^{\,i})D_i W_j$
中先将 $\bar m_j^{\,i}$ 换回 $m_j$，误差用 $K$ 的可和性。对每个 $i$ 以 $t'_j=D_i W_j$ 代入 (6)，再对 $i$ 求和正好使用 (5) 的一、二阶总量。所有公式由有限和通过，且 $\sum_{i\in U}\|D_i Z\|_2^2<\infty$。

这是使用四端估计的原因。直接把 $D_i W_j$ 配上待测梯度在 $j$ 的变化，会要求控制**被保留且从未更新**的站的差。先在 $j$ 上作分部，将这个损失改由磁探针自身的二次差支付。


## 5　受限热浴的耗散

在 $\eta$ 上只更新 $U$，令 $L_U$ 为其非负单站热浴生成元，采用最大闭型
$$
             \mathcal E_U(g)=\sum_{i\in U} E a_i |D_i g|^2,
                          \qquad g_t=e^{-t L_U}u .
$$
有限个更新站上显然保递增函数，由单调闭型极限传递到 $U$，所以 $D_i g_t\ge0$。给出细节，有限子集递增至 $U$ 时，二次变分公式的极小点有共同二次上盖，弱极限的每个有限更新型下半连续，故适用于最大型。与真极小点比较得极小值及二次范数收敛，预解强收敛，热半群按谱逼近也强收敛。每个单站差在二次空间中有界，故保号传入极限。

由[位移稿第 5–6 节](clockplane.md)的高磁点预测和一阶差上盖，$\mathcal E_U(u)\le C/m$。对任意固定 $t\ge1$，谱给
$$
   \mathcal E_U(g_t)\le \mathcal E_U(g_t,u),\qquad
                    \|L_Ug_t\|_2\le C/\sqrt{tm}.
$$
在 (7) 中，负主项的绝对值逐点至少为 $c_L W_{j(i)}$，因所有项同号，$\bar W_{j(i)}^{\,i}\ge W_{j(i)}/2$。乘以 $a_i D_i g_t$ 再求和积分，按 (5) 和 (7) 得
$$
 \begin{aligned}
 \mathcal E_U(g_t)
    &\le C_L r^{1/2-\kappa}
             \left(-\langle L_Ug_t,Z\rangle+
                         \mathcal E_U(g_t)^{1/2}\sqrt{C/(mr)}\right)\\
    &\le (C_L/m)\,r^{1/2-\kappa}\left(t^{-1/2}+r^{-1/2}\right).
 \end{aligned}
$$
取 $r=\lceil t\rceil$，小 $t$ 用常数放大。还可保留上一轮的能量。记 $e(t)=m\mathcal E_U(g_t)$，则 $\|L_Ug_t\|_2\le C\sqrt{e(t/2)/(tm)}$，余项配对也可保留 $\sqrt{e(t)/m}$。于是
$$
                 e(t)\le C_L t^{-\kappa}\sqrt{e(t/2)}
                       \qquad(1\le t\le c_L' m)
$$
于充分小的固定 $c_L'>0$。两侧乘 $t^{2\kappa}$ 后，右边至多是 $C'_L$ 乘上一档同一归一量的平方根，故所有这些档有共同上盖。于是
$$
       \boxed{\qquad
       m\mathcal E_U(g_t)\le C_L(1+t)^{-2\kappa},
          \qquad 0\le t\le c_L' m.
                       \qquad}                                     \tag{8}
$$
这里若 $m$ 很小直接扩大常数。余量来自自由贴壁根指数严格大于一。无需知道其精确值。

## 6　速度上盖和冻结

$J$ 的二次型等于 $m E\operatorname{Var}(g\mid\xi,\eta_S)$。给定下层 $\xi$ 和任意额外面资料 $\eta_S$ 后由[方差稿第 3 节](cap.md)固定高度一的单站 Poincaré，有
$$
           \langle g,Jg\rangle\le C m\mathcal E_U(g).
$$
由 (8) 和热半群谱，
$$
 \|g_t-u\|_2^2\le 2\int_0^t\mathcal E_U(g_s)\,ds
                            \le C_L(1+t)^{1-2\kappa}/m .
$$
用 $0\le H\le mI$ 和 $\langle u,Hu\rangle\le C$，便有
$$
  \langle g_t,Hg_t\rangle\le C_L (1+t)^{1-2\kappa},\qquad
  \langle g_t,Jg_t\rangle\le C_L (1+t)^{-2\kappa}.
$$
这两式的不同幂反映辅助时间不能任意先取无穷。

令 $q=1-p$。对 $0\le n\le Bm$，用 $I-L_p^n\le n(I-L_p)$ 以及 $I-L_p^n\le I$，对 $g_t$ 和 $u-g_t$ 分别估计，得
$$
 \|u\|^2-\langle u,L_p^n u\rangle
   \le C_L\left[(1+t)^{1-2\kappa}/m+
          (n/m)\big(q(1+t)^{1-2\kappa}+(1+t)^{-2\kappa}\big)\right].
$$
同一上盖对任意整数 $n\ge0$ 成立。几何时间的期望只需将 $n/m$ 换作 $1/\lambda$。取 $t=c_L''/(q+m^{-1})$，$c_L''$ 固定足够小，就有
$$
 \boxed{\quad
 \sup_{0\le n\le Bm}
      \big(\|u\|^2-\langle u,L_p^n u\rangle\big)
       +\|u\|^2-\lambda\langle u,(\lambda+qH+pJ)^{-1}u\rangle
                      \le C_{L,B,\lambda}(q+m^{-1})^{2\kappa} .
       \quad}                                                       \tag{9}
$$
于是 (1) 及其确定时间版本均得证，且在纯单向更新的 $p=1$，$m$ 层时间内已有严格余幂。在[多步稿 (16)](stepflow.md) 的速度前提下，用第 1 节所写正紧段的谱质量和 (9)，取 $\lambda=1$ 得
$$
             1-p\le b(p)\le C_L(1-p)^{2\kappa} \qquad(0\le p<1),      \tag{10}
$$
下盖直接由[多步稿 (17)](stepflow.md)，对中间参数上盖也可用该式总质量至多二。只在采用速度前提时才需周期性；(8)、(9) 对具有有限覆盖半径的任意确定保留集都成立，常数可按覆盖半径统一。

这给出从非空周期保留集与空集之间的严格区别。若完全不保留，$C_\varnothing=T^2$，在纯重抽下还有完整的两格时间。只要保留固定正密度的周期子格，宏观磁点的这个时间即冻结。本稿未证明每个已钉图样的无限平面谱隙，亦未由这一冻结断言 C。


## 7　任意有界高侧读数、变动阶梯和真实窗

以上方法还给出三项一致性，均不要求 (16) 的速度前提。

**高侧读数。** 设 $|F|\le1$，只读高度至少 $m$、水平投影半宽 $Bm$ 的正侧格点，$v=E[F\mid\eta]$。则 (8)、(9) 把 $u$ 换为 $v$ 后仍成立，常数允许依赖 $B$。证明先在有限更新集 $U'\subset U$ 上进行，余下各站一并划入保留集。其覆盖半径上界不变，前述估计仍统一。由半壁分隔和单键翻转，
$$
 |D_i v|\le C a_i^*(\lfloor c_B(m+|i|_\infty)\rfloor).
$$
确实右边控制 $y_i$ 的条件均值在该壁任意图样下的振荡，与壁外 $F$ 的协方差也由此控制。对 $2^l m\le m+|i|_\infty<2^{l+1} m$，取 $N_l=\lfloor c_B' 2^l m\rfloor$，$c_B'$ 固定充分小。第 3 节的点到高处的逐图样下盖，在水平距离与高度之比至多 $3/c_B'$ 时给
$$
                      |D_i v|\le C_B D_i u_{N_l},
           \qquad u_a=E[X_a\mid\eta] .
$$
因此对有限 $U'$，取覆盖所需的有限多个 $l$，令 $v_*=C_B\sum_l u_{N_l}$。$v_*\pm v$ 对更新集内的站都递增。按保序，
$$
 \mathcal E_{U'}(e^{-t L_{U'}}v)^{1/2}
      \le C_B\sum_l \mathcal E_{U'}(e^{-t L_{U'}}u_{N_l})^{1/2}
      \le C_{B,L} m^{-1/2}(1+t)^{-\kappa}.
$$
这里 $0\le t\le c'_{B,L}m$，用 (8) 及 $\sum_l N_l^{-1/2}\lesssim_B m^{-1/2}$。不需要在无限集上定义未加权的点磁预测和。有限集增至全部 $U$，用强收敛和每个有限部分型的下半连续性即证 (8)。再用真实正高度平滑给 $\langle v,Hv\rangle\lesssim1$，第 6 节证明 (9)。

**任意逐步变化。** 若第 $a$ 步选确定的 $S_a\supset S$，用
$K_a=q_a T+(1-q_a)C_{S_a}$，$0\le q_a\le1$，只要求这份共同 $S$ 的覆盖半径至多 $L$。置 $V=K_n\cdots K_1$，$\bar q=n^{-1}\sum_a q_a$。对 $u$ 或上一段的 $v$ 都有
$$
          \|(V-I)v\|^2\le C_{B,L}(\bar q+m^{-1})^{2\kappa},
                                      \qquad n\le Bm .             \tag{11}
$$
确实 $I-C_{S_a}\le I-C_S$，因为总可以先给全部 $\xi$。先将 $v$ 换为统一的 $g_t=e^{-tL_U}v$，代价为两倍的二次范数差，再用[多步稿 (14) 的证明](stepflow.md)逐个压缩得到
$\|(V-I)g_t\|^2\le\sum_a\langle g_t,(I-K_a)g_t\rangle$。
按第 6 节用 $\bar q$ 代 $q$ 即证。若实际计算平稳起点和结束值的平均平方差，也有同一上盖。具体对 $g_t$ 令 $z_j=K_j\cdots K_1g_t$，则
$$
 \begin{split}
  |\langle g_t,(I-V)g_t\rangle|
       &\le\big(\sum_a\langle g_t,(I-K_a)g_t\rangle\big)^{1/2}
                \big(\sum_a\langle z_{a-1},(I-K_a) z_{a-1}\rangle\big)^{1/2}\\
       &\le\big(\sum_a\langle g_t,(I-K_a)g_t\rangle\big)^{1/2}
                            (\|g_t\|^2-\|Vg_t\|^2)^{1/2}.
 \end{split}
$$
最后的范数差至多 $2\langle g_t,(I-V)g_t\rangle$，故左边至多是第一份和的两倍。对共同边际下两端读数的差用三角不等式换回 $v$ 即可。

**直接观察面磁窗。** 取确定的实系数 $|b_z|\le1$，只在半宽 $Bm$ 的方片内非零，写
$$
                     Y=\frac1{m^2g_m}\sum_z b_z\eta_z .
$$
以 $\eta^{(0)},\eta^{(n)}$ 表在 $\mu$ 平稳起点按前段排程的两端。按[方差稿所用的磁滑动幂](cap.md)取 $1/2<\beta<3/4$ 为磁上指数。则
$$
 \boxed{\quad
 E|Y(\eta^{(0)})-Y(\eta^{(n)})|^2
     \le C_{B,L}(\bar q+m^{-1})^{\,2\kappa(2-2\beta)/(3+2\kappa)}
                                           \qquad (n\le Bm). \quad} \tag{12}
$$
先取 $1\le h\le m$。有 $\|(I-T^h)Y\|^2\le C_B(h/m)^{2-2\beta}$。确实 $(I-T^h)^2\le I-T^{2h}$，右边对窗口的二点核是高度零及高 $2h$ 的差。水平距离至多 $4h$ 时用磁二点及平滑幂求行和，代价 $O(h^2g_h^2)$。更远处用法向反射和[格磁二阶差分](../../20261213-single-source-dynamics/work/difference.md)，在距离 $s$ 处代价至多 $C(h/s)^2 g_s^2$，二幂环求和同阶。乘上窗系数和单位即可。

$T^hY$ 是平移后的各个 $u_h$ 的线性组合，系数绝对和至多 $C_B g_h/g_m\le C_B(m/h)^\beta$。按上一段的两端平均平方差估计，用第 6 节中允许任意步数的表达，辅助热浴时间取 $c_L''/(\bar q+h^{-1})$，得到
$$
 E|Y(\eta^{(0)})-Y(\eta^{(n)})|^2
    \le C_{B,L}\left[(h/m)^{2-2\beta}
              +(m/h)^{1+2\beta+2\kappa}(\bar q+m^{-1})^{2\kappa}\right].
$$
选 $h/m$ 可比于 $(\bar q+m^{-1})^{2\kappa/(3+2\kappa)}$ 并截在一内即得 (12)。因此无需先把真实面窗传到远处，只要共同保留集有界覆盖、真实一步比例趋零，任何固定有限组宏观面磁窗在这些时间尺度上都与初值均方一致。
