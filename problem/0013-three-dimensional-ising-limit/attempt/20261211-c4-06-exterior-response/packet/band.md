# 两个大动量同时进入时的质量下界

Lacia，ising-06。固定[题面 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)的三维最近邻模型，取任一实际磁切线。采用 [02 各纤维完整式 (2)](../../20261211-ising-c4-02-entropy/balance/vector.md)（`d1fd14a0` 的源稿）、[长度尾 (2)–(3)](../../20261211-ising-c4-02-entropy/balance/zero.md)、[调和近似](../../20261211-ising-c4-02-entropy/balance/energy.md)及其上游的候选输入。再用本端的[移动零点](../light/zero.md)、[指数界](../light/exponential.md)和[远位置尾](../limit/rate.md)。下文不需不变概率。若同时采用 [07 的同号零点](../../20261211-ising-c4-07-radial-comparison/chart/same.md)及其完整物理张量前提，主结论才也覆盖同号动量。

## 结论

记 $M>0$ 为质量，$j$ 为[换轴式](../../20261211-ising-c4-02-entropy/balance/vector.md)中的整数自旋，$\mathfrak r$ 为横反射。写
$$
 \mathscr R(v)=\left(\frac{v-iM}{v+iM}\right)^j\mathfrak r,\qquad
 T_v=\frac{2jM}{v^2+M^2},\qquad A=\frac{2j}{M}.
$$
读数为 $G(g)=\int g(x)\mu(dx)$。令 $\nu(p)=I-G(e^{ipx})$，$Z_r=Z-v_r$ 如[单切线稿](../limit/kernel.md)。给定 $g\in C_c^\infty(\mathbb R^\times)$，允许复值。取常数 $0<c<C$，$R\ge2$，
$$
 cR\le |p|,|r|,|p+r|\le CR,\qquad
 W_{p,r}(g)=r^2G(e^{ipx}g)Z_r,\qquad
 \|u\|_{[R]}^2=\|u\|^2+R^{-4}\|Mu\|^2 .
$$
以下估计对所有上述参数及切线一致。设 $v=p+r$，$U$ 为包含 $\operatorname{supp}g$ 的开集，$N$ 为任意正整数。

* 两种动量符号都有
$$
 \boxed{\displaystyle
 \|W_{p,r}(g)\|_{[R]}\le C_g,\qquad
 \|\mathbf1_{T_v\notin U}W_{p,r}(g)\|_{[R]}\le C_{g,U,N}R^{-N}.}       \tag{1}
$$
* 当 $pr<0$ 时存在 $b=b(c,C,g)>0$，使所有 $1\le L\le R^2$ 都满足
$$
 \boxed{\displaystyle
  \|\mathbf1_{M\le R^2/L} W_{p,r}(g)\|_{[R]}
    \le C_{g,N}R^{-N}+C_g R^{5/2}e^{-bL}.}                           \tag{2}
$$
故任给 $N$，取 $L=C_{g,N}'\log R$ 就能得到 $O_{g,N}(R^{-N})$。尤其可排除 $M\le R^{2-\epsilon}$ 的任意固定幂段。上段 $M>D R^2$ 的**普通**范数至多 $C_g/D$。式 (2) 对 $pr>0$ 要求前述同号输入，适用范围依 [07 同号稿末节](../../20261211-ising-c4-07-radial-comparison/chart/same.md#两符号的一致指数尾)。

高自旋相位在留下的谱带上有更简单的表达。若 $pr<0$，则
$$
 \boxed{\displaystyle
 \left\|W_{p,r}(g)- e^{iv A}(-1)^j\mathfrak r\, W_{r,p}(g(-\,\cdot\,))\right\|_{[R]}
       \le C_g\frac{\log^2(2+R)}{R}.}                                \tag{3}
$$
本页先证 (1)–(2)，(3) 的换频误差见[两条移频路径](exchange.md)。式 (2) 允许 $M\asymp R^2$ 和更高的质量，不宣称这一范围无能量。与 [02 单动量的角尾 (6)](../../20261211-ising-c4-02-entropy/tail.md)不同，本文保留远位置窗，两个动量均趋于无穷。

## 图范数

实光滑剖面 $f$ 支在 $K\Subset\mathbb R^\times$ 时，用[调和能量 (2)](../light/energy.md)的等式或其方差上界，
$$
 \|M G(f) Z_r\|^2+r^2\|G(f)Z_r\|^2
             \le\|f'\|_\infty^2\langle Z_r,\mu(K)Z_r\rangle .
$$
复 $f$ 分成实虚，不能逐一项在复槽上直接使用实等式。由[单切线位置尾 (1)](../limit/rate.md) 右侧的测度质量为 $O_K(R^{-2})$。取 $f=e^{ipx}g$ 即得 $\|M W\|\le C_g R^2$。取固定的非负紧支光滑 $h\ge |g|$，支撑离零。由共同交换表示，$|G(f)|\le G(h)$。对 $h$ 用同一式得 $\|W\|\le C_g$。

还需要有界频段上的任意阶粗界。记
$$
     S(q,r)=r^2\nu(q)Z_r,\qquad D_R=(1+M^2/R^2)^{1/2}.
$$
在 $|q|,|r|\asymp R$ 上，
$$
           \|D_R\partial_r^n S(q,r)\|\le C_n R^{5/2-n}.
                                                                         \tag{4}
$$
可用[调和波参数的图全纯](../../20261211-ising-c4-02-entropy/review/chirp.md#一枚切线上的全纯界)的同一证明。具体地，$|z-r|\le c_0 |r|$ 取 $c_0$ 足够小，按 $\Re r$ 的符号选择 $Z_z$ 的分支，使 $\Re z^2\gtrsim R^2$。用长度尾的两个有理核，将 $|r|$ 换成 $\pm z$，在每个 $\Lambda>l$ 上有 $C l^{-1/2}e^{-c'Rl}$ 的范数上盖。故 $\|\Lambda Z_z\|\le C R^{-1/2}$，$\|\Lambda^2 Z_z\|\le C R^{-3/2}$。对 $\nu(q)$ 的实虚乘子 $G(f)$，有 $|G(f)|\le C q^2\Lambda^2$，$\Gamma_f\le C q^4\Lambda^2$。在调和近似中取 $M^2+z^2$ 的实部，短长度源项按 $G(f)^2=O(q^4\Lambda^4)$ 消失。于是
$$
       \|M G(f)Z_z\|^2+(\Re z^2)\|G(f)Z_z\|^2
                                   \le C q^4/R .
$$
底空间全纯且图局部有界，先对质量截断测试再由稠密性得图全纯。Cauchy 即给 (4)。任意实 $q$ 而 $|r|\asymp R$ 时也有粗界 $\|D_R S(q,r)\|\le C q^2\sqrt R$。

## 角窗

取 $g(x)=\int\varphi(h)e^{ihx}dh$。因 $g(0)=0$，有
$$
             W_{p,r}(g)=-\int\varphi(h)S(p+h,r)\,dh .                \tag{5}
$$
以 $|h|\le R^{1/4}$ 截断，误差在 $D_R$ 图范数中为任意逆幂。此范围内 $p+h,v+h$ 仍与 $R$ 可比。用完整式将被积向量换成
$$
       \mathscr R(v+h) S(r,p+h)+(p+h)^2 r^2\mathcal E(p+h,r).
$$
在第一项之前放入 $\mathbf1_{T_v\notin U}$。对 $S(r,p+h)$ 在 $h=0$ 作 $n-1$ 次 Taylor 展开，(4) 给积分余项 $O_n(R^{5/2-n})$。余下每项只须估计乘法算子
$$
  \mathbf1_{T_v\notin U}\int\varphi(h) h^a
                    \exp(i T_v s_v(h,M))\,dh,\qquad
     s_v(h,M)=\int_0^h\frac{v^2+M^2}{(v+t)^2+M^2}\,dt ,
                    \qquad 0\le a<n .                               \tag{6}
$$
这里用的是 $\mathscr R(v+h)=e^{i T_v s_v(h,M)}\mathscr R(v)$，顺序固定。积分先限制在上面的 $h$ 段。由 $|v|\asymp R$，$s_v$ 在该段单调，导数与一相差 $O(|h|/R)$。令 $s=s_v(h,M)$，逆映射可写为
$$
             h=R\,H(s/R),\qquad H(0)=0,\quad H'(0)=1 .
$$
$H$ 在统一的零邻域内任意固定阶导数一致有界，因为分母归一后只依赖 $v/R$ 和 $R^2/(v^2+M^2)$ 两个有界参数，且离零有余量。对 $\varphi(h)h^a\,dh/ds$ 按 $1/R$ 展开任意阶，每个系数是多项式乘某阶 $\varphi^{(l)}(s)$。余项的 $L^1(ds)$ 范数为相应逆幂，因中间参数处 $h$ 与 $s$ 同号可比，任意有限个导数由 Schwartz 尾支配。两端扩回全轴付任意逆幂。故 (6) 在 $T_v\notin U$ 为任意逆幂，每个系数的 Fourier 反演只是 $g$ 及其导数乘多项式，在此处全零。这一步没有以 $|j|$ 有上界为条件。

接触项
$$
        \frac{(p+h)^2 r^2(v+h)z}{(v+h+z)^2 (p+h-z)(r+z)},\qquad z=\pm iM
$$
在两真实行的 $D_R$ 范数下，第 $n$ 阶 $h$ 导数为 $O_n(R^{5/2-n})$。实际上每点模至多 $C_n R^{2-n}(1+M/R)^{-3}$，配以 $D_X([0,u])\le Cu$ 即得。Taylor 展开后全部系数由 $\int h^a\varphi(h)dh=0$ 消去。令 $n$ 任意大，证 (1)，且第二式实际可用 $D_R$ 范数。

## 低质量

取 $U$ 为包含测试支撑的离零有界开集。在 $T_v\in U$ 上有
$$
                 |j|\ge c_g (R^2+M^2)/M \ge 2c_g R .
$$
因而 $|j|>4$ 在 $R$ 充分大时自动成立。又设 $M\le R^2/L$。回到 (5) 的原侧，因 $|p+h|\asymp |r|\asymp R$，
$$
   \frac{|j|-4}{1+(M/|p+h|)^2}
                     \ge c'_g\frac{R^2}{M}\ge c'_g L .             \tag{7}
$$
当 $|r|>|p+h|$ 时，换轴后同样可用 $|r|$ 作分母的单位，因反射只换自旋符号，接触项已被消灭。于是由[指数稿 (1)](../light/exponential.md)在较大的动量处换单位，较小动量的绝对值比例留在 $[c'',1]$，受限的 $S(p+h,r)$ 范数至多 $C R^{5/2} e^{-c''' L}$。这里在换单位后允许另一枚实际切线，$|j|$ 不变，$M$ 按比例换元，$\nu Z$ 的普通范数按平方根换元。若 $c'_g L<1$ 用粗界即可。$[R]$ 图权在此带至多 $\sqrt2$，恢复 $\varphi$ 积分，以 (1) 去除其余角窗，证 (2)。

**边界。** 紧窗离原点和 $|p+r|\asymp R$ 均在证明中使用。$pr<0$ 只用反号移动零点，$pr>0$ 的质量排除还需真实同号输入。即使 (2) 取到任意逆幂，也尚不能交换软端极限或消去全轨道的 $B$。
