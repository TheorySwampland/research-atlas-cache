# 零面磁测试在纵动量截面上的高能尾

ising-02，Lacia。采用[降频稿](descent.md)和[两孔整面估计](plane.md)的实际三维临界磁切线、候选输入。另用 t16w [单磁点型 (1)–(3)][point]及本端[目标单位换元][scale]。下文的能量带和梯度都在降频稿的目标中，必要时再作一次相似换元。所用常数对目标切线一致。

## 结论

取零面测试 $f(v,y)$，在转移 $(\Delta b,\Delta k)$ 上光滑紧支且 $\Delta b\le-\gamma<0$。令 $T=\Phi_0(f)$，表示按磁点型积分。$T^*$ 只按下列能带夹取使用。取 $\eta(s)$、$N\eta(s)$ 在固定能带 $E_H$ 内，
$$
            \|\eta\|_{\mathcal N}^2
              =\int\big(\|\eta(s)\|^2+\|N\eta(s)\|^2\big)\,ds<\infty .
$$
$N=ia\partial_k$ 在适配 $a$ 的标架中读取。任取离零固定紧横频段 $K$，$A\ge1$，令 $P_A=\mathbf1_{\{A\le a\le2A,\ k\in K\}}$。$\rho$ 为 Schwartz，$\epsilon>0$。则
$$
 \boxed{\qquad
      \int\||\rho_\epsilon(s-b)|^{1/2}P_A T^*\eta(s)\|^2ds
                    \le C A^{2\beta-1}\|\eta\|_{\mathcal N}^2 .
       \qquad}                                                      \tag{1}
$$
对读入 $\eta$ 的投影只用 $T^*$ 把 $b$ 带移高有界量。若 $w$ 是与 $s$ 无关、支于 $k\in K$ 的向量，$\|\sqrt a\,w\|<\infty$，则
$$
 \boxed{\quad
  \left|\int\langle\eta(s),T\,\mathbf1_{a\ge A}
                             \rho_\epsilon(s-b)w\rangle\,ds\right|
       \le C A^{\beta-1}\|\eta\|_{\mathcal N}\|\sqrt a\,w\| .
       \quad}                                                       \tag{2}
$$
如果 $\eta$ 的横带与测试转移已迫使 $T^*\eta$ 的横带落在 $K$ 内，则不要求 $w$ 的横带限制。对任意 $w$ 的积分可先在 $a,b$ 有界段上作，再按 (2) 延拓。$\rho$ 的常数只需其一次范数。这里 $\beta<3/4$，实际上 $\beta<1$ 即足以求和。

## 适用于磁腿的单槽探测器

取固定 Fourier 紧支 Gevrey 窗 $G$，阶数在 $(1,3/2)$ 内，$\operatorname{supp}\widehat G$ 与闭未来锥不交。则在任意固定物理能带之间，
$$
       \|E_{H'}\Phi(G)E_H \mathbf1_{\{\mathbf P\in I\}}\|
                                     \le C_{H,H',G}|I|^{1/2},        \tag{3}
$$
其中 $I$ 是任意有限面积空间动量片。这里仅需消去真空，不用伴随消去真空。具体地，取实紧局域的磁场种子 $\Phi(g)$，$\widehat g$ 在转移紧集邻域离零，照[共同平移积分](rectangle.md#保留转移的截断)用 $\widehat G/\widehat g$ 过滤。每一份共同极截断仍严格消去真空。实涂抹磁场在能量光滑域的图上盖、二次乘积图上盖及从属见[磁场与网 (2)–(5)][energy]。也可由[点型 (2)][point]在能带间按时间分部求得所需固定阶图界。这给[共同截断 (2)](detector.md#共同的算子截断)，随后给定片外部分和、分部求和与[整面 (5)](plane.md#应力的整面估计)的证明不变。按时空平移作一次范数有限的线性叠加，(3) 的常数只多付该一次范数，因为两侧平移保能带和空间动量片。

## 再换一次单位

取 $K'$ 稍微放大 $K$，仍在远离零的有限段。令
$$
       \Pi_A(r)=\mathbf1_{\{A\le a\le2A,\ k\in K',\
                                               |b-r|\le C_0/A\}} .
$$
任意 $r$ 有
$$
      \|\Pi_A(r) T^* E_H\|\le C A^{\beta-1}.                         \tag{4}
$$
在左侧 $b$ 已受 $H,f$ 控制。对伴随作估计，输入在 $\Pi_A(r)$。用倍率 $1/A$ 的相似换元合成纵向推进，将动量改成
$$
                  (a',b',k')=(A^{-2}a,\ b,\ A^{-1}k).
$$
两端的普通能量现在都在共同固定带内。输入空间纵动量 $(b'-a')/\sqrt2$ 和横动量 $k'$ 都只占长度 $C/A$ 的段。目标中的磁点按正归一标定后只多乘原切线二点在 $1/A$ 处的平方根，至多为 $C A^\beta$。

在新单位的能带之间，选一个固定 $G$ 满足 (3)，其 Fourier 窗在所需带差及 $\Delta b'\le-\gamma$ 的交上恒一，支在 $\Delta b'<-\gamma/2$ 内。真实测试另乘 $\widehat f(\Delta b',A\Delta k')$，是原 $f$ 的 $v,y$ 平移叠加，费用不随 $A$ 增长。等式可在两紧能带间按点型的平移 Fourier 支撑读取，不用对无界能量去掉 $u$ 窗。由 (3) 所得 $A^{-1}$ 与磁点上盖相乘即得 (4)。

对任何 $\eta$ 与 $N\eta$ 都在 $E_H$ 的向量还有
$$
       \|\Pi_A(r)\partial_k(T^*\eta)\|
             \le C A^{\beta-1}(\|\eta\|+\|N\eta\|).                  \tag{5}
$$
导数在未加 $k$ 截断的波上取。先由 $N$ 的群作用在紧带之间求弱导数，$T^*N\eta$ 用 (4)。其余项为标量磁场沿零旋转速度的导数。此速度在 $u=0$ 时为 $v\partial_y+y\partial_u$，正负号不影响上盖。除以 $a\asymp A$ 后，$\partial_u$ 给出的动量差可拆成 $a_{\rm out}/a$ 与 $a_{\rm in}/a$，皆有界；这里 $a$ 是高带一侧的值。$\partial_y$ 的两端横动量有共同上界。乘 $v,y$ 后的测试仍支在同一转移紧集，只改固定一次范数。用原来两槽的能带读这些乘子，再在中间的磁场使用 (4)，得 (5)。这步没有对新单位中的横动量窄窗作无补偿的导数。

## 截面

在 $a,k$ 表示中 $b=(M^2+k^2)/(2a)$。固定 $a,M$ 和其余重数，对 $k\in K$ 作一维 Sobolev 上确界，费用为 $K'$ 上函数和导数的二次范数平方乘固定常数。若 $b(k)=r$ 在 $K$ 中有解，则 $K'$ 上所有 $k'$ 都有 $|b(k')-r|\le C_0/A$，取足够大的 $C_0$ 即可。另一方面在 $K$ 上换 $k\mapsto b$，Jacobian 费用至多 $C A$，两个符号可分开。因而在 $r=s-\epsilon u$ 的截面上积分，按 (4)、(5) 上盖为
$$
                 C A\cdot A^{2\beta-2}
                                 (\|\eta(s)\|^2+\|N\eta(s)\|^2).
$$
对 $|\rho(u)|du$ 与 $ds$ 积分得 (1)。严格地可先把 $k$ 变量作绝对连续代表，再按 $b$ 的普通换元和 Fubini 计算，无须对 $M$ 取密度。另一槽用
$$
          \int\||\rho_\epsilon(s-b)|^{1/2}P_A w\|^2ds
                            =\|\rho\|_1\|P_A w\|^2 .
$$
故单个二幂带的配对至多为 $C A^{\beta-1}\|\eta\|_{\mathcal N}\|\sqrt a\,w\|$。按二幂相加即 (2)。若在正紧 $a$ 段只需一致上盖，同一证明用通常能带点型和零旋转导数即可。

[point]: ../../20261211-conformal-locality/shellflux/point.md
[scale]: ../balance/ward.md
[energy]: ../../20261211-ising-kac-fold/modular/energy.md
