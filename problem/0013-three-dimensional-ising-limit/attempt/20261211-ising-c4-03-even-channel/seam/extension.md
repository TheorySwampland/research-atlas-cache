# 真实梯度的正扩张与面记录的二次变差

ising-03，Lacia。采用[等速热浴](heat.md)、[校正梯度 (1)–(4)](sample.md)及其列明的同题候选输入。另用 05 端[真面链式 (1)–(3)](../../20261211-ising-c4-05/energy/chain.md)、07 端[联合闭型](../../20261211-ising-c4-07-radial-comparison/shell/form.md)中真实面的基础梯度、全局比较及[尾部矩](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)。本页给出的是一个闭型的构造，不在此假设该闭型与原测试代数的最小闭包相等。

## 记号

固定实际磁切线，$\pi$ 表其面律，$P_t=e^{-tA}$ 是法向半群。取正高度非负非零的光滑磁平均 $H=A_1^0$，$h=u_H$，$M=M^H$。联合空间是
\[
 \mathcal H=L^2(\mu),\qquad d\mu(\xi,y)=\pi(d\xi)M_\xi(dy),\qquad
 D:L^2(\pi)\longrightarrow\mathcal H,\quad D^*D=A,\quad Dh=1.
\]
这里 $D$ 是闭梯度，$\delta=D^*$。$X=u_F$ 表有界正高度紧支读数的预测，也允许用正高度磁窗的分离清洁壳代表。称这些 $X$ 的线性空间为 $\mathcal P$，有 $b_X=D X=b_F$，下标意义按是否为面变量区分。由[局部平移 (2)](../../20261211-conformal-locality/local/translation.md)，$A^j X$ 也有固定正高度有界代表，$j$ 为固定非负整数。特别 $V=D A h$ 有界。用
\[
           \Gamma(X,Y)=\int b_X(z)b_Y(z)\,M(dz)
\]
表示原面生成元的平方场。$\mathcal P$ 的有界光滑复合或多项式也可用 $D$ 的普通链式法则。所用变量及其真面梯度全局有界，$\Gamma(X,Y)$ 有全部固定有限阶矩。

## 保正算子

对任意 $t>0$ 存在 $\mathcal H$ 上的自伴保正收缩 $Q_t$，满足
\[
 \boxed{\quad Q_t Dv=D P_t v\quad(v\in\operatorname{Dom}D),\qquad
       Q_t1=1-tV+O_{L^\infty}(t^2)\quad(t\downarrow0).\quad}
 \tag{1}
\]
固定不同 $t$ 时暂不要求半群律。为保留后面的单跳估计，取共同格距列和任一固定非主超滤子给出矩阵元极限。也可对 $t=1/n$ 和可数稠密测试对角抽列。

具体令 $s_R=cR/2$ 如[校正稿](sample.md)，$D^R$ 为格站半差，$x_i=D^R_i u_{H,R}>0$，$W_a$ 是[热浴边半群](edge.md)。取 $\psi_l\ge0$ 连续且在微观二次空间趋于正基态 $\psi=\Pi1$。以 $\phi$ 表紧支连续位置权和有界连续面磁柱的有限乘积和。在 $\mathcal H_R$ 的第 $i$ 条原格边上取
\[
 (\mathcal I_{R,l}\phi)_i
       =\sqrt{s_R}\,\psi_{l;i}\,x_i\,\phi(\xi_R^{i,+},i/R).
\]
$\xi_R^{i,+}$ 将第 $i$ 站固定为正再作面磁读数。对各固定光滑面窗，改变一站的读数至多 $C R^{-2}/g_R=o(1)$，所以不改有限组的极限。由[标记稿 (1)](sample.md)，$\|\mathcal I_{R,l}\phi\|^2$ 的极限是
$\nu(\psi_l^2)\|\phi\|^2/\nu(\psi^2)$。这里对任一固定紧片的随机记录乘子，先由面柱强收敛及总质量高矩通过即可。$\mathcal I_{R,l}$ 对点态非负的这些测试保正，尤其对非负位置及面柱的乘积保正。

令 $\mathcal I\phi$ 表先沿原格极限再沿 $l\to\infty$ 所得的二次向量，含义如下。依共同超滤子取有界范数列的内积极限，商去零范数并完备化得到辅助 Hilbert 空间，对固定 $l$ 取上述向量的像。两 $l$ 之差的范数由同一标记公式给出，故可在该空间内取 $l$ 的普通强极限。$\mathcal I$ 是从 $\mathcal H$ 到辅助空间的保序等距嵌入。这里保序只需非负函数可由非负乘积和逼近，成立于有限测度 $\mu$，可用矩形代数及单调类。定义
\[
        Q_t=\mathcal I^* [W_{s_R t}]\mathcal I .
\]
方括号按各分量作用。实际所用表达式也就是两个固定测试的格上边配对先取共同极限，再去两份 $\psi_l$ 逼近。由此给保正、自伴及收缩。后续若用可数对角抽列，只需在每个有界算子的矩阵元层面作相同构造。

对连续柱预测及 $H$ 有
\[
    \mathcal I D u_F
       =[\sqrt{s_R}D^R e^{-\delta s_R L} f_R],
\]
右端记号同[校正梯度 (4)](sample.md)。确实对固定 $l$，[标记稿 (2)](sample.md)的半差比在位置紧集上一致依概率收敛，故可和 $\mu_R^{\psi_l^2}$ 一起取极限，二次均方用总质量高矩。无穷远尾由 $R\sum_{|i|>BR}E x_i^2\lesssim1/B$，先固定 $l$ 去尾。其极限向量与 $\mathcal I_{R,l}$ 所给的面柱逼近相合。然后送 $l\to\infty$ 即得上式。按热浴交织，施加 $[W_{s_R t}]$ 等于将上端 $F$ 再向上移 $t$ 后取同一向量。连续柱预测在 $A^{1/2}$ 的图范数中稠密，因可将任意有界紧支面柱作任意正时间预测后再取二次稠密逼近。由此得到 (1) 首式。对 $h$ 用 $D P_t h=1-tD A h+\int_0^t(t-s)D P_s A^2 h\,ds$，最后的梯度由正高度余量及全局比较在 $0\le s\le1$ 有统一上盖，得 (1) 末式。

## 一个联合闭型

存在稠密闭的保守 Markov 型 $\mathcal E$ 于 $\mathcal H$，使
\[
 \boxed{\begin{aligned}
 \mathcal B(a,b)&=\mathcal E(a,b)+\int Vab\,d\mu,\qquad
            \mathcal B(a,a)\ge\|\delta a\|_{L^2(\pi)}^2,\\
 D u&\in\operatorname{Dom}\mathcal E,\quad
 \mathcal B(a,D u)=\langle\delta a,A u\rangle_{L^2(\pi)}
      \qquad(u\in\operatorname{Dom}A,\ a\in\operatorname{Dom}\mathcal E).
 \end{aligned}}
 \tag{2}
\]
第一行包含 $\operatorname{Dom}\mathcal E\subset\operatorname{Dom}\delta$。$\mathcal B$ 的非负自伴算子因而在真实梯度上给出精确半群交织。确实对 $u\in\operatorname{Dom}A^{3/2}$，$D u$ 在该算子域，像为 $D A u$。对正时间再用热方程唯一性及 $D$ 型域稠密性。

取 $t=1/n\downarrow0$。自伴保正算子 $Q_t$ 给出对称有限正测度 $q_t(de,de')$，$e=(\xi,y)$，使对有界测试 $\int a(e)b(e')\,dq_t=\langle a,Q_t b\rangle$，边际为 $(Q_t1)\mu$。可将原始面资料编码成可数实坐标。对有限个位置与面坐标的有理网格分片，矩形质量由此式给出，相容性和边际紧性可用逐渐加细分割作离散测度弱极限，边界选为边际零的切点，再用单调类即可。令 $\Delta a=a(e')-a(e)$，
\[
 \mathcal E_t(a,b)=\frac1{2t}\int\Delta a\,\Delta b\,dq_t,\qquad
 \mathcal B_t(a,b)=\frac1t\langle a,(I-Q_t)b\rangle .
\]
差 $\mathcal B_t-\mathcal E_t$ 为乘子 $(1-Q_t1)/t=V+O(t)$。取 $n$ 上固定非主超滤子极限，称有限能量域上的型为 $\mathcal E^\circ,\mathcal B^\circ$。二者域相同，$\mathcal E^\circ$ 保常数且有 Markov 性。由 Cauchy 可在有限域上逐对极化。此域上的有界函数成代数。对 $u\in\operatorname{Dom}A$，
\[
        \mathcal B^\circ(Du,Du)=\|A u\|_2^2
\]
由 (1) 的谱计算得到。故 $D u$ 属于有限域。$h=D(h^2/2)$ 属于有限域，因为真面链式法则给 $h^2\in\operatorname{Dom}A$。同理
$X=D(Xh)-hD X$ 说明每个 $X\in\mathcal P$ 作为记录函数在域中。这些等式都指联合空间中的函数。紧支光滑位置权入域将在[位置定位](position.md)中证明，该论证只用此时已取得的有限域和梯度能量。故有限域稠密。

对任意 $u\in\operatorname{Dom}A^{3/2}$，由 (1) 有
\[
       \mathcal B^\circ(a,a)
          \ge 2\langle a,D A u\rangle-\|A u\|_2^2 .
 \tag{3}
\]
对 $a$ 取 $\mathcal E^\circ$ 的强下半连续松弛，亦即在所有 $a_n\to a$ 的二次逼近中取能量下极限的下确界，得 $\mathcal E$。这是闭的保守 Markov 型。为核对二次性，可在两个有限松弛值上分别取恢复列，用原平行四边形恒等式得到松弛后的一向不等式，再对和与差各取恢复列并用二次齐性得反向。下半连续由对角选择，Markov 压缩由施加于恢复列，常数原来已在域内且零能量。加有界势的松弛同样相容。

(3) 仍成立于 $\mathcal B$。由谱截断，$A u$ 在 $\operatorname{Dom}D$ 中对图范数稠密至常数的正交补。故取上确界得到 $\mathcal B(a,a)\ge\|\delta a\|^2$，亦得所述域包含。对 $D u$ 以上盖和 $\delta D u=A u$ 两向夹住，等号成立。极化非负差额即得 (2)。相同证明在原有限域上也有 (2)。后文区分松弛前后的型，除非已证相等，不把松弛前的对易公式直接移给任意松弛域元素。

## 面记录没有跳跃

在本节及后面写 $\lim_*$ 为上述 $t$ 的超滤子极限。对任何 $X,Y\in\mathcal P$ 及其有限组有界光滑函数有
\[
 \boxed{\begin{aligned}
 \lim_* \frac1{2t}\int |\Delta X|^4\,dq_t &=0,\\
 \lim_* \frac1{2t}\int a(e)\,\Delta X\,\Delta Y\,dq_t
                            &=\int a(\xi,y)\Gamma(X,Y)(\xi)\,d\mu
 \end{aligned}}
 \tag{4}
\]
第二行对所有有界 Borel 函数 $a$ 成立。由此在原面记录方向，二次变差在每个位置的条件值相同。

先取 $X\in\mathcal P$，$b=D X$ 满足 $b\ge c>0$。一般 $X$ 可用 $h+\epsilon X$，$|\epsilon|$ 足够小。对有界有限域 $a$，已知 $\delta a$ 存在，且
\[
   \delta(X^j a)=X^j \delta a-j X^{j-1} C,\qquad
   C(\xi)=\int a(\xi,y)b(y)\,M(dy).
\]
这直接由 $D$ 的乘积法则和 $C\in L^2(\pi)$ 得到。对整数 $n\ge2$ 计算
\[
 \sum_{j=0}^n(-1)^j{n\choose j}
      \mathcal B^\circ(X^j a,X^{n-j}b)
   =-\lim_* \frac1t\int a(e)b(e')(\Delta X)^n\,dq_t .
\]
左侧用 $X^{n-j} b=D(X^{n-j+1}/(n-j+1))$ 及 (2) 的原有限域式。每项在期望内为
\[
       [X^j\delta a-j X^{j-1}C]\,
       [X^{n-j}A X-(n-j)X^{n-j-1}\Gamma(X,X)] ,
\]
系数零的项直接删去。交替和在 $n=4$ 时为零，在 $n=2$ 时为 $-2E[C\Gamma(X,X)]$。先用 $a=1,\ n=4$ 和 $b$ 正下盖得 (4) 首行。对 $n=2$ 将 $b(e')$ 换成 $b(e)$，误差由首行及 $\mathcal E^\circ(b,b)<\infty$ 的 Cauchy 界趋零。对任意有界有限域 $a$ 可取 $a/b$ 作测试，因 $1/b$ 在值域上 Lipschitz，得第二行的 $X=Y$ 情形。

对 $h+\epsilon X$ 作差，四次项用四次三角界，二次项用多项式系数，得到一般 $X$ 的结论。交叉项极化。光滑复合用 Taylor 一次余项及四次估计。为传到一般 $a$，还需统一绝对连续。取 $X\in\mathcal P$，$b\ge c>0$，记 $G_t^X(e)=\frac1{2t}\int(\Delta X)^2 q_t(e,de')$，这里 $q_t=\mu(de)q_t(e,de')$。由正下盖，
\[
 0\le G_t^X\le \frac{ Q_t(X^2 b)-2XQ_t(X b)+X^2 Q_t b}{2ct}.
\]
$Q_t(X^j b)= D P_t(X^{j+1}/(j+1))$。按下节的全局正则性，右端在 $L^2(\mu)$ 一致有界。对 $h+\epsilon X$ 和 $h$ 用二次三角界，故每个 $G_t^X$ 亦有此上盖，光滑复合用 Lipschitz 界。交叉项再用 Cauchy 即可将 $a$ 扩到 $L^2(\mu)$。这里 $q_t$ 的分解也可只用第一边际的 Radon–Nikodym 导数。

## 真面多项式的全局正则性

对 $X,Y\in\mathcal P$，
\[
 \boxed{\quad \Gamma(X,Y)\in\operatorname{Dom}D,\qquad
   D_z\Gamma(X,Y)=\int[c_X(y,z)b_Y(y)+c_Y(y,z)b_X(y)]\,M(dy).\quad}
 \tag{5}
\]
$c_X$ 表 $X=u_F$ 对应的三点比 $c_F$。紧位置权是[梯度正则 (1)](../regular.md)。以下核对无穷远及近对角。记 $S=1+\min(|y|,|z|)$，$R=1+\max(|y|,|z|)$，$r=|y-z|$。按 07 端[全平面积分 (1)](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)，对于 $R\asymp L\ge1$、$r\asymp a<1$ 的二幂档 $E_{L,a}$，
\[
 E\iint_{E_{L,a}} |c_X|^2\,M(dy)M(dz)\lesssim L^{-4}a^{-1}.
\]
对 $r\ge1,R\asymp L$ 合成一档，记 $a=1$，同样成立，因为 $r^{-3}$ 在二维无穷远可积，$S^{-3}$ 在 $1\le S\le C L$ 的面积积分也有统一上盖。另外在每一档 $|c_X|\le C(L/a)^B$ 对某个固定 $B$ 成立。用[两点核 (4)](../../20261211-ising-c4-05/energy/kernel.md)和全平面积分稿的分段证明，先将两小端投到半宽 $c a$ 的各自侧顶壁并提出振幅，分母在提出相同振幅后由[两段下盖](../mark.md#分段以及外部密度)与两端贴壁逐图样至少为 $(a/L)^B$ 的固定倍。有限比值再传到分离处的极限即可。

固定分段，记 $W_z=M(B_{2a}(z))$，$a=1$ 取 $W_z=M(P)$。对任意固定 $q\ge1$ 有
\[
    E\iint_{E_{L,a}} W_z^q M(dy)M(dz)\le C_q L^2 a^{(2p-1)q-2},
                \qquad p=1+\kappa>1 .
\]
确实半宽 $O(a)$ 的方片质量具有 $C_q a^{2p-1}$ 的 $L^q$ 上盖，常数不随位置改变。用 05 端[测度稿 (4)–(5)](../../20261211-ising-c4-05/energy/measure.md)中在位置 $\ell$ 处至固定小高度的逐面振幅上盖 $C a^p$，再将近段权换为局部 $a$ 单位的归一权，按[小片质量 (2)–(3)](../mass.md)取各阶矩。远处的 $H$ 还可以先换成该处正参考窗，只需上盖。覆盖 $z$ 的范围用 $O(L^2 a^{-2})$ 片，其余质量用 $M(P)$ 高矩与 Hölder。$a=1$ 直接用总质量矩。

对每个 $z$ 用 Cauchy，再在 $\pi M M$ 下以 $0<\varepsilon<1$ 用 Hölder，
\[
 \begin{aligned}
 E\int\left(\int {\bf1}_{E_{L,a}}|c_X|\,M(dy)\right)^2 M(dz)
 &\le E\iint_{E_{L,a}}W_z |c_X|^2\,M(dy)M(dz)\\
 &\lesssim_\varepsilon
 (L^{-4}a^{-1})^{1-\varepsilon}(L/a)^{2B\varepsilon}
 L^{2\varepsilon}a^{2p-1-2\varepsilon}.
 \end{aligned}
\]
因为 $2p-2>0$，取 $\varepsilon$ 小后对 $L,a$ 的二幂和连平方根也可加。因此 (5) 的积分取绝对值后仍在 $L^2(\mu)$ 收敛。紧位置权趋一时函数值按总质量矩收敛，梯度由刚证的估计收敛，闭性给 (5)。

由真面链式法则，一切 $\mathcal P$ 多项式 $U$ 均属 $\operatorname{Dom}A^{3/2}$。确实 $A U$ 是预测多项式及其与 $\Gamma(X,Y)$ 乘积的和，前者有全局有界梯度，后者用 (5) 和质量高矩，再对 $\Gamma$ 先截断后去截断。这也适用于有限个预测的 $C^3$ 复合。

本页 (2) 的域可能大于通常的测试代数闭包。下一步须核验位置方向、记录和位置的混合项，以及对应闭型在原测试代数上的取值。
