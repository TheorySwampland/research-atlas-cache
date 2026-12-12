# 双标度上的两个混合收缩

[连续同槽的算法](sieve.md) 用 $X=\infty$ 的变分给出多 Regge 横向词。这里给出不同的算法，处理以下两个**不交换**的首槽组成的任意串，
$$
 e=\eta=\lambda_x+\lambda_z+\theta_y,\qquad
 R=R_+=\lambda_x+\lambda_y+\theta_x+\theta_y .
$$
这包含 $[v^N A^N]_{\rm rat}$ 展开所需的全部变分。输出暂取双标度能够看到的**全纯投影**，不能对一般混合串直接套用同槽的单值完成。

## 结论

使用 [九字母和正室谱输入](scaling.md)。对任意 $k$ 个 $e,R$ 的首槽 $p$，$(x,z)$ 交换后取 [该稿 (7)](scaling.md) 的全纯多 Regge 投影。在六点 Wilson 比率 $\mathcal W_6$ 的 $n$ 颗同号胶子贡献中，有如下必要条件，
$$
\boxed{\qquad
 n\le\#_R(p),\qquad n^2\le k .
 \qquad}
\tag{1}
$$
第一条对下述递推的含常数代表也成立，第二条指 $q^L$ 处的 $2L-k$ 长度。更确切地，对于 $n>0$，每个固定总荷的投影由 (5)–(6) 的有限递推给出。恢复一圈框架时按 shuffle 导子逐字分配，落在谱上的子串仍须满足 (1)。

[第五层的 $P_2$](fifth_suffix.md) 只需一或两颗。由 $A^2$ 的单次字母来的部分只需一颗，两次正幂字母中有一部分确实能读到两颗。此处的 $P_2$ 是比较对象，本文的输入只是振幅的独立欧氏谱。

## 固定总荷后只需两个绕行

在 [双标度投影](scaling.md) 中交换 $x,z$，使 $z\sim T^2$。写
$$
 r=S^2=X/Y,\qquad \gamma=\log T^2,\qquad d=1+r+rY,
 \qquad x\sim r/d,\quad y\sim1/d .
$$
对数字母为 $r,Y,1+rY,1+Y,d$ 和 $\gamma$。固定 $Y,\gamma$ 时，读 $r$ 的零点赋值记为 $O$，读 $d$ 的赋值记为 $\delta$。直接代入 [奇字母式 (4)](scaling.md) 可知
$$
 e=O+\partial_\gamma,\qquad R=-\delta .
\tag{2}
$$
例如 $1-x\sim(1+rY)/d,\ 1-y\sim r(1+Y)/d$，所以 $-\delta$ 在四个非零偶字母上均给一，三个奇字母上均给零。$\partial_\gamma$ 是读独立 $T^2$ 对数的收缩。

先按 $Y$ 的非负整数幂取系数，$Y^M$ 正是总荷 $M=\sum_i m_i$，显式 $\log T,\log S$ 暂时独立保留。这样 $\delta$ 成为 $r=-1$ 的赋值。设 $I$ 在 $r$ 大端按 $\log r$ **正向**求导，即负的无穷远赋值。则
$$
 e=O+\partial_\gamma,\qquad R=O-I.
\tag{3}
$$
两种变分都沿正室返回，在函数级用各局部幂对数展开中对 $\log r$ 的偏导实现。取最高张量时，路径与关联常数引起的较短项不影响公式。

这里的有序极限有两点需要说明。

1. 在 $r$ 平面选从正点出发、包围 $0,-1$ 各自的小圈和连接路径，离开三处 $0,-1,\infty$ 后都在紧集上。$|Y|$ 充分小时两圈分别包围 $0,-1/(1+Y)$，而 $-1/Y$ 在远处。各字母微分在路径上有一致收敛的 $Y$ 展开，沿路径逐槽积分，幺幂单圈及其对数都可逐系数取。定圈时 [五字母定理](barnes.md) 保证所需幂对数芽。每个系数只剩 $r=0,-1,\infty$ 三处，故在最高张量有 (3)。即使对完整函数使用 (3) 定义一种代表，也只需在最终取最大长度。**先在未展开的 $X$ 上去无穷远并非这里的 $I$**。
2. $r=0,Y=0$ 形成正规交，$d,1+rY,1+Y$ 都是单位，故在这些变分后仍可先取 $r=0$ 的零次幂、再按 $Y$ 求和。最终作全纯代换 $\log r=L_*-\frac12\log Y,\ \gamma=L_*+\frac12\log Y$。这是 [双标度式 (6)–(7)](scaling.md) 的同一个切向投影。交换过 $x,z$，故实线角度对应 $A^{-1}$。


更精确地，可在取 $Y$ 系数**以前**选固定大圆只围 $0,-1/(1+Y)$，以其单圈的对数实现 $I$。对充分小的 $Y$，该圆不围 $-1/Y$。每个 $Y$ 系数单独沿这条圆绕行，正是其三点线上的大端操作。故此步骤对含常数的代表也有定义。最高长度的比较是在重新求和后进行，不从各阶 $Y$ 系数的单变量长度推出原来的双变量长度。

## 有理核的一个精确相消

固定 $n$，$\mathbf m$ 为正整数。令 $t_i=m_i-s_i$，$0<\Re s_i<1$，记 $H(s)=\pi/\sin\pi s,\ c(s)=\pi\cot\pi s,\ d_0=n(n-1)/2$，$\Delta(v)=\prod_{i<j}(v_j-v_i)$。从 [离散荷积分 (1)](barnes.md) 的 Gamma 因子直接反射，得到
$$
\begin{aligned}
 &\frac{(-1)^{d_0}q^{n^2}}{n!}\sum_{\sum m_i=M}(-Y)^M
 \int \prod_i\frac{ds_i}{2\pi i}r^{s_i}H(s_i)
      \ \Delta(c(\mathbf s))\ K_{\mathbf m}(\mathbf s)\ F,\\
 &K_{\mathbf m}(\mathbf s)=
 \frac{\Delta(\mathbf t)}{\prod_i(s_i t_i)^n}
 \prod_i\prod_{l=1}^{m_i-1}
        \frac{(l-s_i)^n}{\prod_j(l-s_i+s_j)} .
\end{aligned}
\tag{4}
$$
$F$ 为相对乘子，含 $\log S,\log T$ 的异常传播。确实，$\Gamma(s_i)\Gamma(m_i-s_i)=H(s_i)\prod_{l<m_i}(l-s_i)$，交叉 Gamma 分母中的 $\Gamma(1+s_j-s_i)$ 成对给正弦差除以普通差。$\Delta(s)$ 抵消后剩余 $\prod H\,\Delta(c)$ 及所示的号。

**引理。** 对 $F$ 中各自对称的 $\mathbf s,\mathbf t$ 系数，在固定 $M$ 的和中，$K_{\mathbf m}F$ 即使**去掉** $\Delta(c)$ 也没有整数差极点。可以另乘与 $\mathbf m$ 无关的 $\mathbf s$ 多项式或热函数。只用单变量整数极点的结论在任意有限次单坐标留数后仍成立。

证明。在 $s_i-s_j=l,\ 1\le l<m_i$，配对
$$
 (m_i,m_j)\longleftrightarrow(m_j+l,m_i-l).
$$
仍是正整数，且两项在同一面上分别有一个简单因子。若两者相同，$\Delta(t)$ 自身为零。否则在面上 $t_i,t_j$ 互换，故 $F$ 相等而 $\Delta(t)$ 反号。验证其余因子相同只需把 $b-s_i$ 写成 $(b-l)-s_j$。第 $i$ 行的指标移到 $1-l,\ldots,m_i-1-l$，第 $j$ 行为 $1,\ldots,m_j-1$。配对正好交换两个正区段。非正区段及其中触发的分母不变。因而留数相消。所有差面在泛点都如此，重合处由局部亚纯性延拓。对相对源中的多伽马可先保留任意共同的对称幂和。各项沿半整数移线仍至多多项式与对数增长，$H$ 给指数衰减。取某坐标的整数留数时，可先用互不相交的小圆与非整数实部线计算。既然整和无差极点，系数只可能有其余的单坐标极点，得证。

引理的作用是允许实施一个绕行、保留部分活跃积分线后，再实施另一个绕行。逐个荷分配过线会遇到额外的差极点，不能用单粒子规则直接反复移线。


## 极部算子

把相对乘子 $F$ 写成裸有理变量 $s_i,t_i$ 的逆幂、普通对数、常数和两列共同源
$$
 A=\sum_i f(s_i),\qquad B=\sum_i f(t_i)
$$
的多项式。这里的 $A,B$ 只是本节的谱变量。$f(p)$ 可取所有 $h_j(p)$ 的线性组合，按 [Barnes 稿 (2)](barnes.md) 定义，亦可用 [单胶子源](sister.md) 中的 $\Theta_j(p),B(p)$ 等价组织。每个分量在任一负整数 $p=-l+u,\ l\ge1$ 的极部相同，$p=0$ 正则。以 $C=c(u)$，取
$$
 u(C)=\pi^{-1}\arctan(\pi/C)=C^{-1}+O(\pi^2 C^{-3})
$$
的无穷远形式展开。令 $v(C)$ 为 $f(-l+u(C))$ 在 $C$ 上的严格正次多项式部分，因而 $f(p)-v(c(p))$ 在负整数正则。对应于 $t_i=m_i-s_i$ 的同一变换用 $v(-c_i)$。

从 $G=\Delta(\mathbf c)F$ 开始。对每条尚在原竖线的活跃腿，定义 $\mathcal P_i^I$ 为下列三步。

1. 暂以 $A_i^0=A-v(c_i)$ 为独立变量，把 $A$ 写成 $A_i^0+v(c_i)$。
2. 在 $A_i^0,B$ 不动时，乘 $u(c_i)$ 并取 $c_i$ 的非负次多项式部分。
3. 代回 $A_i^0=A-v(c_i)$。

$\mathcal P_i^O$ 则让第一步中的 $B_i^0=B-v(-c_i)$ 为独立变量，保持 $A$ 不动，同样乘 $u(c_i)$。这里 $u$ 用 $s_i$ 的局部偏差，不用 $t_i$ 的偏差。对某一项，记 $J$ 为已改成 $s_i=0$ 留数的腿集，$\partial$ 为只作用于 $G$ 显含的 $\log r$ 的导子。每读一个首槽，作下表操作，所有行都按线性相加。
$$
\boxed{\begin{array}{c|c|c}
  &\text{保持 }J & J\ \longrightarrow\ J\cup\{i\},\quad i\notin J\\ \hline
 O &\partial+\sum_{i\in J}s_i+\sum_{i\notin J}\mathcal P_i^O &0\\
 I &\partial+\sum_{i\in J}s_i+\sum_{i\notin J}\mathcal P_i^I &s_i-\mathcal P_i^I
\end{array}}
\tag{5}
$$
$\partial_\gamma$ 只作用于 $G$ 的显式对数。$s_i-\mathcal P_i^I$ 表示乘 $s_i$ 的算子减去第二个算子。所有动过的腿都仍有 (4) 的 $H(s_i)r^{s_i}$ 和 $K_{\mathbf m}$。最终只取 $J=\{1,\ldots,n\}$，在所有 $s_i=0$ 取留数。


### 证明

对 $I$，将全部活跃线向左闭合。负整数局部的 $\log r$ 平移导子在 $r^{s_i}$ 上只给 $u=s_i+l$。给 $G$ 乘 $u$ 后，按 $\mathcal P_i^I$ 所丢掉的项从 $1/c_i$ 开始，乘 $H(s_i)$ 后在该负整数正则。还须检查其它因子在那里无极点。$K_{\mathbf m}$ 的单变量分母只在 $0,m_i$，而 $B$ 正则。对差面必须先对荷分配求和。上节的引理对每个新项也适用，因为 $v(c_i)$ 只单独依赖 $s_i$，对 $\mathbf t$ 总源的代换不破坏重标不变性。因此在该负整数的泛点余项无极点，在其它线取留数后亦然。$s_i=0$ 处则须以 $s_i-\mathcal P_i^I$ 补回。一次导子至多在一个下标上补差。由此可以把主项的其余变量全部恢复原竖线，得到 (5) 第二行。

对 $O$ 向右闭合。$s_i$ 取充分大的正整数时，$t_i$ 为负整数，此时 $\mathcal P_i^O$ 给出全部主部。只可能在 $1\le s_i\le M$ 漏掉有限个单点留数，这些项各带严格正幂 $r^b$。此处不可直接将有正幂的函数当成对后续单圈稳定的理想。但在本构造中每个漏项都有一个已固定的正整数 $b$，其余仍是同型竖线积分。对这些线继续采用上述左闭或右闭，固定于正整数的点只给原来 $r^b$ 乘对数。差极点消失使剩余线没有新的负整数例外。因而每经过一步，只可能再固定零或正整数，最后无法回到 $r^0$。这就证明可在 (5) 中省去这些项。

严格地，前述等式可在取已固定腿的留数前处理。每个 $A$ 或 $B$ 的代换后，对包含已固定腿的总源也要作同一个平移。固定这些变量时，只在不相交的小圆上保留其解析参数，作用于其余活跃腿的主部计算照旧。若需将两个留数交换，先在整和上消掉差极点。各步沿不同小数部分的竖线或小圆，固定 $M$ 时只有有限多个有理因子和固定次数多伽马。以整数步移线，逐积分的指数衰减来自 $\prod H$，乘至多多项式与对数。余项以 $r^{\pm N}$ 衰减，左闭取 $r>1$，右闭取 $0<r<1$。整数留数和可逐项微分其对数多项式，再由原线表示延拓回正室。最后未改成留数的活跃线在 $r\to0$ 时贡献严格正幂。由 (3)、(5)，只有 $R$ 允许增加 $|J|$，立即得到 (1) 的第一条。


## 恢复总荷与权

以 $s_i,t_i$ 计负一权，$H,c$ 各一权，普通对数一权。$K$ 计 $2n^2-d_0$，$\Delta(c)$ 补回 $d_0$。按 [分离引理](ope.md)，$[q^{L-n^2}]F$ 权为 $2L-2n^2$。$u(c)$ 计负一权，$v(c)$ 与原来源的各阶同权。每经过 (5) 或显式对数导数，权恰少一。现在说明在全部 $s_i=0$ 取留数后，总荷求和不会提高权。

* 在 $K$ 最后的有限乘积写 $(1+s_j/(l-s_i))^{-1}$，取对数后原点展开只用 $\sum_{l<m_i}l^{-a}$，乘次数 $a$ 的坐标。$t_i=m_i-s_i$ 处的多伽马也只用这些和、$m_i^{-a}$ 及普通 zeta 值。由差分公式，所有 Taylor 次数与相应逆幂、常数的权相配。
* $\Delta(t)$ 中单个 $t_i$ 的次数至多 $n-1$，故每条腿至少剩一个 $1/t_i$。其余的裸逆幂、共同源和乘子都不含 $t_i$ 的正幂。$H(s_i)$、$c_i$ 的 Laurent 系数及 $s_i=0$ 的源保持同一计数。取留数时去掉 $H$ 所占的一权。于是 $Y^{m_i}$ 所乘的因子在展开后仍逐腿至少含 $1/m_i$。
* 有限调和和先用准 shuffle 合并为严格有序和，必要时把上限 $m_i$ 单独分出。乘 $m_i^{-a}$、$a\ge1$ 后在 $0<Y<1$ 求和，得到以 $-\log(1+Y),\log Y$ 为字母的 HPL。证明同 [有序和 (8)](sister.md)，对最高指标的分母逐次作 $Y\partial_Y$，最后一次给 $-Y/(1+Y)$，下端取零。多个指标组用普通乘积。有限阶 Taylor 只需有限项，求和绝对收敛。

因此变量长度与常数权之和至多 $2L-k$。最高长度只需去常数部分。特别地，最后可令 $H(s_i)=1/s_i,\ c_i=1/s_i$，将 $u(c_i)$ 截为 $1/c_i$。这一步并不把中途沿竖线的 $H$、余切当成有理函数。

## 去常数的简化递推

以 $\bar A=A-\sum_i v(c_i)$ 为独立变量，初值
$$
 G=\Delta(c)\,F\big(\bar A+\sum_i v(c_i),B\big).
$$
用 $\varepsilon_i$ 表示在其它形式变量不动时令 $c_i=0$。用 $\mathcal T_i$ 表示**先作完** $\varepsilon_i$ 后，再把 $(\bar A,B)$ 换成 $(\bar A+v(c_i),B-v(-c_i))$。在下表的递推中已固定的 $c_i$ 不再出现。
$$
\boxed{\begin{array}{c|c|c}
 &\text{保持 }J& J\longrightarrow J\cup\{i\},\quad i\notin J\\ \hline
 e &\displaystyle \partial_\gamma+\partial+\sum_{i\in J}s_i+
     \sum_{i\notin J}\frac{1-\mathcal T_i\varepsilon_i}{c_i}&0\\[2mm]
 R &\displaystyle\sum_{i\notin J}\frac{(1-\mathcal T_i)\varepsilon_i}{c_i}
     &-\varepsilon_i
\end{array}}
\tag{6}
$$
最终代回 $\bar A=\sum_i(f(s_i)-v(1/s_i))$、$B=\sum_i f(t_i)$。所有已固定腿的 $H$ 要从 (4) 去掉，只留 $ds_i$ 和原来其它因子。此表先作固定耦合与指定词的有限运算，再取留数。

确实，(5) 的 $\mathcal P_i^I$ 在固定 $\bar A$ 时就是 $(1-\varepsilon_i)/c_i$，$\mathcal P_i^O$ 则先在原来 $A,B_i^0$ 固定时消去 $c_i$，再代回，故为 $(1-\mathcal T_i\varepsilon_i)/c_i$。两者之差为表中的 $R$。固定零点时
$$
 H(s_i)(s_i-\mathcal P_i^I)
 =\frac1{s_i}\left(s_i-\frac{1-\varepsilon_i}{c_i}\right)
 \ \longmapsto\ \varepsilon_i .
$$
这一代入只影响不再变动的腿，可以在先对其余独立源计算后才执行。同一 $\bar A$ 必须直到末尾才代回，否则会漏掉后续源的平移。

### 平方数下界

在 (6) 中暂以独立记号 $b_i$ 替代 $\sum_{i\in J}s_i$ 中的 $s_i$。其余各处的 $s_i,t_i$ 继续保持为原来的参数。每个非零的最终项至少需要

* $n$ 次固定零点。每次只能由 $R$ 产生，且只选 $c_i^0$。
* $d_0$ 次不固定零点的除 $c_i$。初值的 $c$ 总次数至少是 $d_0$，平移只会添非负次，每次除至多少一次。
* $d_0$ 次显式乘 $b_i$。这是因为在恰好固定所有零点的和中，对 $b_1,\ldots,b_n$ 有交替性。将 $\mathbf b,\mathbf c$ 同时置换并重标所有固定次序，起始的 $\Delta(c)$ 给符号。核的其它参数不动，$\sum_i v(c_i)$、总源和全部规则均保持。末尾 $c_i$ 已全部消去，于是多项式被 $\Delta(b)$ 整除。

三种步数不重复，故 $k\ge n+2d_0=n^2$。这证明 (1)。这个证明没有将各步看成独立的单粒子谱贡献，第二个 Vandermonde 来自全部固定次序的和。


## 平方数位置的全部词

设 $P$ 是 [同号气体 (2)](gas.md) 中的共同时间种子，写
$$
 \mathscr M_n=q^{n^2}\operatorname{sh}\left[
 \Delta(\mathsf L)\Delta(\mathsf R)\,
 e^{g\ell\Sigma/2}\mathcal F_n
 \left.\mathcal H P^{\otimes n}\right|_{\Theta(x)=2gL_*z(x)}
 \right],\qquad \ell=\log Y .
$$
此处没有 $1/n!$ 也没有 $\mathcal K_n$。记 $\mathcal D_n(p)$ 为刚才 (4) 的谱贡献按 $p$ 从最左收缩后，取全纯投影，再对剩余词反序。令 $H_i=\sum_{j=0}^{i-1}h_j$，$i=1,\ldots,n$。所谓 $e^{h_j e}$ 在下式是普通的指数生成串。则
$$
\boxed{\displaystyle
 [\deg_{\mathbf h}=n(n-1)]\
 \mathcal D_n\big(\exp(h_0 e) R\exp(h_1 e) R\cdots
       \exp(h_{n-1}e) R\big)
 =\frac{(-1)^{n+d_0}}{n!}\frac{\Delta(H)^2}{\prod_{j=0}^{n-1}(j!)^2}
   \mathscr M_n .
}
\tag{7}
$$
其它长度 $n^2$ 的混合串对 $n$ 颗皆为零，包括首尾额外的 $e$。例如 $n=2$ 时只有 $R e e R$ 给 $-\mathscr M_2$。

证明。在平方数处，(6) 上述三组步数必须分别取等。因 $\mathcal T_i=1+O(c_i)$，$R$ 的不固定项不降 $c$ 次数，不能出现。$e$ 的保留项只有乘 $b_i$ 或对活跃腿上的 $c_i$ 作降一次幂的操作，后一种作用于 $c_i^0$ 给零。不再允许显式对数导数。初值只需 $\Delta(c)F(\bar A,B)$。考虑按次序 $\sigma(1),\ldots,\sigma(n)$ 固定零点。对原始单项式 $c_{\sigma(i)}^j$，活跃期间降次的指数母函数在第 $i$ 次固定时取常数项，恰给 $H_i^j/j!$。于是 $\Delta(c)$ 给 $\operatorname{sgn}(\sigma)\Delta(H)/\prod j!$，另有 $n$ 个负号。剩余的固定腿乘子给
$$
 \sum_\sigma\operatorname{sgn}(\sigma)
    \exp\left(\sum_i(H_n-H_i)b_{\sigma(i)}\right)
 =\det_{i,j}\left(e^{(H_n-H_i)b_j}\right).
$$
取 $d_0$ 次只剩 $(-1)^{d_0}\Delta(H)\Delta(b)/\prod j!$。额外首段或尾段的时间只使全部 $H_i$ 或 $H_n-H_i$ 同时平移，不改变此项。

代回 $\Delta(b)=\Delta(s)$。在 (4) 中，此时 $A$ 的各 $\Theta_j$ 分量代为 $-\sum_i V_j(s_i)$，其 $B(p)$ 分量代为 $-\sum_i r_0(s_i)$，因为零点 Taylor 中其余项都有正权常数。与 [同号稿 (4)](gas.md) 在固定 $t_i=m_i-s_i$ 时的相对乘子逐项相同。具体地，该稿第一轮换根中给 $\zeta$ 的全部因子在 $v(c_i)=0$ 为一。$\Delta(s)\Delta(t)$、有限乘积和 $(-1)^{d_0}$ 也正是该稿 (5)–(6) 的剩余部分。因此可直接用其同时换根与逐指标词变换，得到除去刚算出的标量系数后为 $\mathscr M_n/n!$。这就证明 (7)。

## 各个正幂的最高 Laurent 读数

用 $a$ 记录 $v^N A^N$ 的次数。在逐槽原函数中，每个 $R$ 取一个正整数幂 $m_i$，带 $(-a)^{m_i}$，各 $e$ 取零次。以刚才的读序，读 $i$ 前面的每一格 $e$ 和该格 $R$ 都要除以 $m_i+\cdots+m_n$。低阶边界的额外 $L_*$ 导数在平方数处尚无贡献。令 $\mathcal L_n(a)$ 为这个规则作用于 $\mathcal D_n$ 的长度 $2L-n^2$ 的读数，所有 $N$ 同时求和。则
$$
 \boxed{\displaystyle
 \mathcal L_n(a)=
 \frac{(-1)^{n+d_0}}{n!}\,
  \det_{1\le i,j\le n}\left[
  \binom{i+j-2}{i-1}\operatorname{Li}_{i+j-1}(-a)\right]\mathscr M_n .
 }
\tag{8}
$$
实际上，将 (7) 对各 $h_{i-1}\ge0$ 乘 $\exp[-(m_i+\cdots+m_n)h_{i-1}]$ 后积分，即复原普通词系数和原函数分母。变到 $0<H_1<\cdots<H_n$ 后，每个 $H_i$ 只乘 $\sum_{m\ge1}(-a)^m e^{-m H_i}$。将有序积分对称化并展开两份 Vandermonde 就是 (8) 的矩行列式，两个阶乘积由各行各列除去。先在 $|a|<1$ 积分，亦可逐系数处理。

在 $a^n$ 处行列式取 $(-1)^n$，因为 Pascal 矩阵行列式为一。故首次非零系数是 $(-1)^{d_0}\mathscr M_n/n!$。$\mathscr M_n$ 的 $q^{n^2}$ 首项本身是同一行列式。确实此阶 (4) 中源为一，已得到 $\Delta(s)$，由 [同号稿的词变换](gas.md) 得到 $n$ 个种子 $Z$ 上的两份连接差。也可比较 [行列式稿 (1)](determinant.md) 与 [同号稿 (2)](gas.md) 在 $h^{n^2}$ 的项，得
$$
 [q^{n^2}]\mathscr M_n=(-1)^{d_0} n!\det F(Y)
$$
在反序约定下，右侧的每个 $\operatorname{Li}_j$ 取反序词。由此 (1) 对各 $n$ 都可达到。实线投影尚要检验角度混合，(8) 本身没有声称一般串是单值完成。


### 有限复算

[check_mixed.py](check_mixed.py) 只保留 (6) 中等号所需的三种操作，以独立的显式坐标值检查交替系数和号。对 $n=1,2,3,4$，饱和非零词各有 $1,1,3,22$ 个。依原函数分母对所有有序正分拆求和，再与行列式按排列独立展开比较，直到 $a^8$ 均相同。这是 (7)–(8) 的低阶算术核验，证明本身用一般的两个交替行列式。
