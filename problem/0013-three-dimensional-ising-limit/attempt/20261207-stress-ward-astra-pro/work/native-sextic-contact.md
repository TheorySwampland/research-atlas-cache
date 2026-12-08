# 原四次与原六次在整个半空间须作阶一抵消

取[原两枚正磁窗和中间切口](flat-flux-calibration.md)，用 $R/2$ 的 Ward 权重。$\mathcal B_4^+,\mathcal B_6^+$ 是切口上半空间的完整原四次与六次读数，$\mathcal D^+=\mathcal B_4^++\mathcal B_6^+=\mathcal C_R-rN_1$。四次含十组带原系数的六点全连通与全部 $(3+1)(1+1)$ 分裂，六次含八点全连通以及两种块大小的全部分裂。半空间内标准切向多极差求和为零。在精确临界无限自由态，存在只依赖原模型的 $1/30<\theta<49/50$ 和 $C<\infty$，使每个足够大的合法格距都有
$$
 \frac1{7000}\mathcal C_R\ \le \mathcal B_6^++\theta\mathcal D^+
 =\theta\mathcal B_4^++(1+\theta)\mathcal B_6^+
 \ \le C\mathcal C_R.                                                  \tag{1}
$$
因而在原接触有正下界的尺度上，若原平移 Ward 匹配，完整六次项须为正的阶一量，完整四次项须为负的阶一量。这里两项各自都在整个上半空间累加。$L_c>0$ 时中项有固定的接触系数 $\zeta\ge1/7000$，绝对误差为 $o(1)$。以下给出 $\theta,\zeta$ 的格上公式。证明 (1) 无需假定近根避让的速率或 Coulomb 分支。

## 用无源单流的三枚真奇边计算斜率

写 $t=\tanh\beta_c$，$d_0=t^{-1}-t$，$D=d_0^2$，$s_6=\sinh^4(2\beta_c)/2$。在单色电流的高温奇偶图中，$b_i$ 表示中心连向横邻 $i\in I=\{\pm e_2,\pm e_3\}$ 的奇边指标，$\lambda_i=t+d_0 b_i$。$m_X=b_{X,-q}-b_{X,+q}$ 为两枚轴键的占据差，$\ell=\sum_{i\in I}b_i$。真空概率记 $p=\mathbb E b_i$、$p_3=\mathbb E b_i b_j b_k$；三枚不同横邻含一对相对横邻，立方对称使 $p_3$ 与所选三元组无关。再写
$$
 u=G(e_1)=t+d_0p,\quad a=2tu-t^2,\quad
 g_a=G(e_2+e_3),\quad g_o=G(2e_2),\quad g=2g_a+g_o .
$$
沿星键换源，星上任意不同键能的有源自旋矩等于 $G(y,z)$ 乘 $yz$ 图中相应 $\lambda$ 之积的期望，真空同理。[星键换源与实际磁端](four-odd-bond-balance.md)

六次除去 $s_6$ 后的高温读数为 $d_0m_X F(b)$。把五槽原 Wick 积展开，再乘一次中心自旋将横邻换为键能，得
$$
 F=\prod_i\lambda_i-\sum_{i<j}G(i-j)\lambda_k\lambda_l
      -u e_3(\lambda)+h+(2ug-v)e_1(\lambda),\quad
 v=\langle\sigma_X\sigma_{X+i}\sigma_{X+j}\sigma_{X+k}\rangle .
$$
求和中 $\{k,l\}=I\setminus\{i,j\}$；$v$ 使用任意三个不同横邻。$h$ 为常数，以下全部差分均消去它。保留一个横邻的逆矩母函数系数是 $2ug-v$，包含两次全部三种配对和一次四点原矩的扣除。作为 $b_i\in\{0,1\}$ 的多线性多项式，$F$ 的一、二、三、四次单项系数依次为
$$
 \gamma_1=2Dpg-D^2p_3,\qquad
 C_{ij}=-D(a+g_{ij}),\qquad T=-D^2p,\qquad D^2 .                  \tag{2}
$$
这里 $g_{ij}=G(k-l)=G(i-j)$。例如展开真空 $\mathbb E\lambda_i\lambda_j$ 给 $g_{ij}=a+D\mathbb E b_i b_j$，展开 $v=\mathbb E\lambda_i\lambda_j\lambda_k$ 给 $v=t g-3t^2u+t^3+d_0^3p_3$，代回一阶系数即得 (2)。

非磁端上 $m_X\ne0$ 时，横奇边数只可能为 $1,3$。在每种情形 $F$ 的取值各为同一个数 $F_1,F_3$。于是
$$
 P=\frac D2(3a+g+Dp),\quad F'=(F_3-F_1)/2=\gamma_1-P,\quad
 \lambda=(P-\gamma_1)/r,\qquad \theta=s_6\lambda .                  \tag{3}
$$
事实上三元集中的三对有两对相邻、一对相对，所以 $2C_a+C_o+T=-2P$。下节给出 $p<0.071$；$\gamma_1/P\le4p<1$，从而 $\lambda,\theta>0$。

## 非磁端消去后留下哪一份原读数

完整原体项 $\mathcal D^+$ 的单流局部乘子是 $d_0m_X[\mathbf1_{2\mid\ell}-A-B(4t+d_0\ell)]$，$A,B$ 为原双线性系数，$-Bd_0=r>0$。这是[原始的四奇键恒等式](four-odd-bond-balance.md)。$F+\lambda[\mathbf1_{2\mid\ell}-A-B(4t+d_0\ell)]$ 在两个非磁端类型上的值相同，因为 $F'+\lambda r=0$。将这同一常数乘 $d_0m_X$ 扣掉，它沿每条完整 $q$ 线望远镜。两端重合于锚时中心奇度改变：上半空间只含实际磁端 $y$，$m_y\ne0$ 时横奇边集 $J$ 的大小取 $0,2,4$。剩下的乘子是
$$
 K(J)=F(J)-F_1-(|J|-1)F'+\lambda .
$$
以 $H_R(J)=(R d_0/2A_R^2)\sum_{y,z}g(y/R)f(z/R)G(y,z)
 \mathbb E^{yz}[m_y\mathbf1_{\{i:b_i=1\}=J}]$ 表示上磁端的原有向读数。由在固定 $q$ 镜去四横键后的折叠，$H_R(J)\ge0$，其总和恰是 $\mathcal C_R$。故
$$
 \mathcal B_6^++\theta\mathcal D^+=s_6\sum_J H_R(J)K(J).             \tag{4}
$$
固定高度区间先耗尽切面，切向边界的无源扣除键协方差为 $O_{y,z}(M^{-2})$，每层只剩 $O(M)$ 个边界键，再送上高度至无穷。[其中每个原族的半空间耗尽](transverse-pair-contact.md) 对不含两端的一根完整 $q$ 线，同一组合在该线上已经严格为零。紧支位移沿线变化时，被扣的轴键差须保留其实际权。

直接代 (2)，有
$$
 \begin{split}
 rK(\varnothing)&=(1-r)P-\gamma_1,\\
 K(\{i,j\})-K(\varnothing)&=2P+C_{ij},\\
 K(I)-K(\varnothing)&=D^2(1-2p).
 \end{split}                                                         \tag{5}
$$
第二式在相邻对时等于 $-C_a-C_o-T$，在相对时等于 $-2C_a-T$，均至少为 $2Da$。第三式大于 $4Da$，由下一节的常数界即得。

## 空横星的符号

对真空六键星中均匀选取一个含一对相反轴邻的三元组（共十二种），令 $j$ 为其中的奇边数，$h_1=\Pr(j\text{ 奇})$，$s=\mathbb E\binom j2$。翻转这个三元组的耦合得到原 $r$，故 $1-r=2h_1$。同时 $g=3a+Ds$，$\mathbb E j=3p$，$\Pr(j=3)=p_3$。写 $\xi=(h_1-p)/2=p-s+2p_3$，则 (2)、(3)、(5) 化为
$$
 \frac{rK(\varnothing)}{D}
  =\xi\{12a+D(5p+4p_3-2\xi)\}+D(1-2p)p_3 .                         \tag{6}
$$
$\xi\le p$ 由 $h_1\le3p$ 得到。还需 $\xi\ge-p_3$，它使用六键星的偶总度。下表的概率只对三元组抽样，真奇边集固定；“缺”指真奇边集的两条补边。

| 六键星的真奇边 | $\Pr(j\text{ 奇})$ | $\Pr(j=3)$ | $\xi$ 的该型取值 |
| --- | ---: | ---: | ---: |
| 空 | $0$ | $0$ | $0$ |
| 两条相对 | $1/3$ | $0$ | $0$ |
| 两条相邻 | $2/3$ | $0$ | $1/6$ |
| 四条，缺相对对 | $2/3$ | $1/3$ | $0$ |
| 四条，缺相邻对 | $1/3$ | $1/6$ | $-1/6$ |
| 六条 | $1$ | $1$ | $0$ |

使用[原星的红外与单点迹证书 (5a)](plaquette-current-multiplicity.md) 所证 $4tu/(1+t)^2<0.30$，及 $1/5\le t<0.253$、$g\le0.852/(2t)-1\le1.13$。故
$$
 p\le\frac{0.075(1+t)^2-t^2}{1-t^2}<0.071,\quad
 a\le0.15(1+t)^2-t^2\le0.176,\qquad D>13 .
$$
前两有理式在此区间递减。又 $3p_3\le s\le g/D$。所以 $D(1-7p-6p_3)-12a\ge D(1-7p)-2g-12a>2$。若 $\xi\ge0$，(6) 括号为正且 $D(1-2p)>2$。若 $\xi<0$，用 $\xi\ge-p_3$，括号上界 $12a+D(5p+6p_3)$。两者都给 $rK(\varnothing)\ge2Dp_3$。甚至 $p_3\ge\beta_c^8e^{-8\beta_c}$：用横向平面内两个相反象限的单位方格，各边取恰一份无源整数电流，其余任取删去这八边后的无源流。两圈已提供指定的三条真奇边，而删边配分比至少为 $e^{-8\beta_c}$。

综上，$K(J)\ge K(\varnothing)+Da|J|$。以 $H_R$ 加权后，横奇边数均值至少为[磁端的 $\ell_-$ (2)](four-odd-bond-balance.md)。于是 (4) 的下界系数至少为 $s_6 Da\ell_-$。用 $a\ge t^2$ 得 $s_6Da\ge8t^4/(1-t^2)^2$，而 $\ell_-\ge8t^4/(1+4t^4+2t^6+t^8)$；代入 $1/5\le t<0.253$ 即大于 $1/7000$。上界由有限多个格上 $K(J)$ 给出。这证明 (1)。

斜率还可夹在显式常数之间。(2)、(3) 给
$$
 r\theta=S^2[3a+(1-4p)g]+4p+8p_3,\qquad S=\sinh(2\beta_c).
$$
由 $g\ge3a\ge3t^2$、$p<0.071$ 及 $r\le1$ 即有 $\theta>1/30$。另一方面 $r=1-6p+4s-8p_3$，故
$$
 r(1-\theta)=1-10p-16p_3-6S^2a+4pS^2g .
$$
真空流指定三条边皆奇的概率至多 $t^3v$：删掉三键后余图带四源，删边的高温无源配分比至多一，四点矩由 GKS 上盖为 $v$。Lebowitz 不等式给 $v\le ug$。在上一式中用 $u_*=3(1+t)^2/(40t)$、$g_*=213/(500t)-1$，以及 $p_*=(u_*-t)t/(1-t^2),\ a_*=2tu_*-t^2$。丢去非负末项后，所得下界减 $1/50$ 为
$$
 \frac{575-5028t+11544t^2-6972t^3+32437t^4-10722t^5-5556t^6+4722t^7+3000t^8}
 {2500(1-t^2)^2}.
$$
令 $t=(200+253x)/(1000(1+x))$，分子乘 $(1+x)^8$ 后从低到高的九个系数向下取整依次为 $23,172,587,1223,1695,1576,942,326,49$。所以 $r(1-\theta)>1/50$，从而 $\theta<49/50$。

在 $L_c>0$ 时，去四横键后，$H_R(J)$ 是固定面单磁偶极与原两窗的配对。具体地，在过 $y$ 的镜面，设 $E_i=\sigma_y\sigma_{y+i}$，取
$$
 P_J=(\cosh\beta_c)^4 t^{|J|}
       \Big(\prod_{i\in J}E_i\Big)e^{-\beta_c\sum_iE_i}.
$$
保留指定横奇偶在每根键上给 $\cosh\beta_c$ 或 $\sinh\beta_c E_i$，将原键权除去便得此式。轴键换源产生 $d_y$，故 $H_R(J)= (R/2A_R^2)\sum gf\langle d_y P_J\sigma_z\rangle$。各 $P_J$ 均为有界固定面偶记录。由[整层磁偶极定理 (5)](odd-layer-amplitude.md)，$H_R(J)=\mathcal C_R b(dP_J)/b(d)+o(1)$，给出
$$
 \mathcal B_6^+=-\theta\mathcal D^++\zeta\mathcal C_R+o(1),\qquad
 \zeta=s_6\sum_J K(J)b(dP_J)/b(d)\ge1/7000.                           \tag{7}
$$
这里的下界来自非零接触尺度，与所取两窗无关。两支均尚须估计 $rN_1-\mathcal C_R$。式 (1) 则排除了通过分别证明完整四次与完整六次各为绝对 $o(1)$ 来完成原 Ward 匹配的可能。
