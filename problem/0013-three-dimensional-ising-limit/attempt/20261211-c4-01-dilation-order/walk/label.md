# 全空间子窗的法向和高阶读数中的标签

ising-01 · Lacia。候选。使用[重叠子窗的定向删差 (3)、(9)][filter]、[总质量无原子 (1)–(2)][mass]、[两窗表示 (1)、(5)][block]、[外加探针 (1)–(2)][probe]，所引上游沿用各自核验范围。目标是从固定盒上的首根法向检验，走到支撑无直径限制、排名无上限、磁标任意的读数。

## 统一的正向增量

场对 $(Z,W)$、截顶参数与量词按[总质量稿][mass]。用共同正单位使 $g_Z(1)=1$。$Q_R(x)$ 取最大范数。固定 $0<A<\infty$，取非负有界紧支体窗
$$
   F_W(f)\le1,\qquad |f|\le A,\qquad 0\le h\le f,\qquad
       \rho=\sup_x F_Z(h\mathbf1_{Q_1(x)}) .
$$
$|f|$ 是总质量。$f,h$ 的支撑和密度不要求共同上盖。下文的 $\rho$ 随每次试验而变。共同换尺度允许把检验半径一换为任意 $R$，只须相应改用 $g_Z(R)|f|\le A$。有
$$
 \boxed{\qquad
       \limsup_{s\downarrow0}\ \sup_{Z,W,f,h}
             \left[\frac{F_Z(f+s h)-1}{s}-\rho\right]\le0 .
        \qquad}                                                    \tag{1}
$$
先证沿 $F_Z(f)\to1$ 有 $D_hF_Z(f)\le\rho+o(1)$。可同除以 $F_Z(f)$，故以下使用 $F_Z(f)=1$，$F_W(f)\to1$，并将总质量上盖放宽到 $2A$。记 $\alpha=D F_Z(f)$，$\alpha(f)=1$。$E\mapsto \alpha(f\mathbf1_E)$ 为概率，见[分区法向][local]。与[定向删差 (10)][filter]相比，这里允许 $h$ 本身的质量向无穷逃散。

### 一份局部质量小的任意远余窗

给 $0\le u\le f$，写 $m=\sup_x u(Q_1(x))$。有
$$
       F_Z(u)\le\sup_x F_Z(u\mathbf1_{Q_1(x)})+\omega_A(m),
                        \qquad\omega_A(m)\longrightarrow0 .        \tag{2}
$$
用随机平移的单位立方网格。一对距离 $d$ 的点被分开的概率至多 $C\min(d,1)$。由[三点能量][energy]给出的球质量上盖 $u(Q_r(x))\lesssim1/g_Z(r)$，距离 $d\le b<1$ 的分开二点积分均值至多
$$
          C |u|\sum_{2^j\le 2b} 2^j g_Z(2^j)
                        \lesssim A b^{1-\beta}.
$$
这里 $\beta<1$ 为滑动上幂。$b<d<L$ 部分至多 $C_{A,b,L}m$，先覆盖 $Q_L$ 即得。$d\ge L$ 部分至多 $C A^2 g_Z(L)^2$。选 $b$ 小、$L$ 大、再令 $m$ 小。选一张交叉总二点不超过均值的网格，对各胞用[两窗稿 (1)][block]即得 (2)。

### 分开重格并只在一格做试验

反设 $\alpha(h)>\rho+\delta$，$\delta>0$ 固定。给小常数 $\epsilon>0$，使 $\omega_A(8\epsilon)<\delta/16$，令 $N=1+\lceil2A/\epsilon\rceil$。取 $d=\delta/(16N)$。先定 $D\gg1$，使两窗各自质量至多 $2A$ 且距离至少 $D$ 时二点配对平方根小于 $d/8$。这也上盖删域的配对。再定 $L\gg D$，对平移的边长 $L$ 立方网格去掉各格中距面不足 $D$ 的条带。可使全部条带的 $\alpha$ 质量至多 $d$，由平均 $O(D/L)$ 即得。只计保留的内格，令 $S$ 为 $f$ 质量不超过 $\epsilon$ 的各内格的并，$K_1,\ldots,K_m$ 是其余内格，$m\le N$。下标集合表示限制。

单位球与至多八枚粗格相交，故由 (2) 和[两窗稿 (1)][block]有
$$
     \alpha(h_S)+\rho\sum_i\alpha(f_{K_i})
        \le F_Z\left(h_S+\rho\sum_i f_{K_i}\right)
        \le \rho+\delta/16+d/8 .
$$
这里所有重格合为一窗，后窗首根倒数不超过 $\rho$。因为条带上 $h$ 的法向至多 $d$，必有某个 $K=K_i$ 满足 $\alpha(h_K)-\rho\alpha(f_K)\ge 8d$。写 $V$ 为除 $K$ 外全部保留内格的并。用新方向
$$
              a=h_K+\rho f_V,\qquad
              0\le a\le f,\qquad \alpha(a)\ge\rho+7d .              \tag{3}
$$
这一步给外部原窗本身乘了同一局部阈值，故不用把许多格各自的首根上盖直接相加。

平移 $K$ 到原点。沿子列可令 $\rho\to\rho_0$。在[定向删差 (9) 后的试验][filter]中只对 $h_K$ 作删图，要求 $F_{\mathcal D}(h_K)\le\rho_0+d$。$K$ 的边长已有固定上盖，单位球上的条件保有固定余量。因而可用支撑、密度一致受控的近端探针，另一端任意远，成功的双流质量占固定正比例。由 (3) 的距离及删域单调性，成功图上
$$
                 F_{\mathcal D}(a)\le\rho_0+2d .
$$
确实另一份的倒根至多 $\rho$，交叉平方根小于 $d/8$，格误差可先留严格余量。按每次试验，$f,a$ 在原格上同除以全图首根倒数，法向仍至少 $\rho_0+6d$。于是用[定向删差 (3) 的严格阈值版][filter]就有 $b_{\mathcal D}(t f)\ge\log(1/(1-t))-C_d$，常数还可依赖固定的 $\rho_0$。该有限图不等式只看当前删图上 $a$ 的首根和全图法向，不要求试验目标本身等于 $a$。

同[定向删差 (2) 的传递][filter]，近端与全窗的二点配对有共同上盖，成功概率有共同下盖，故
$$
                      \lim_{t\uparrow1}(1-t)J_Z(t f)\ge c>0 .
$$
与[总质量无原子][mass]矛盾。原格传递中可先将每份固定试验的有限张分拆表同核正磨光，保留所有子窗次序和严格余量。磨光后局部首根的误差由整份绝对误差的二点范数上盖，因为密度有逐试验上盖且二点核局部可积。所有固定方向的简单根和导数同样传递。由此证毕法向结论。最后若 (1) 失败，在 $f+s h$ 处用凸性得到 $D_hF_Z(f+s h)>\rho+\delta$，但 $F_W(f+s h)\le1+s$ 且 $|f+s h|\le2A$，正是刚排除的情形。

## 整团靠前的排名

令 $\alpha_j(h)=D_h\log\lambda_{j,Z}(f)$，$\alpha_j(f)=1$。有
$$
   \boxed{\qquad
        \limsup_{\epsilon\downarrow0}
           \sup_{\lambda_{j,Z}(f)\ge1-\epsilon}
                       [\alpha_j(h)-\rho]\le0 .
        \qquad}                                                     \tag{4}
$$
上确界还遍及 (1) 的场对及窗。按[两窗稿 (5)][block]用 $h,f-h$ 作表示，$T$ 为合窗对称矩阵，$P$ 为第一坐标块的正交投影。在 $T$ 的单位向量 $u$ 上，
$$
      \langle u,Tu\rangle
               \le F_N(f+s h)\left(1-\frac{s}{1+s}\|Pu\|^2\right).
$$
确实 $F_N$ 为多项式近似的正倒根最大值，等于 $(I+sP)^{1/2}T(I+sP)^{1/2}$ 的最高特征值。故整个 $[1-\epsilon,1]$ 高谱空间的压缩 $P$ 都有同一二次型上盖，允许近似的端点误差。对于趋于指定简单根的单位特征向量，$\|Pu\|^2$ 正是对数倒根导数，由对称矩阵求导可得。固定每张表、每个指定排名先送近似极限，单根的导数由局部一致收敛传递。于是
$$
       \alpha_j(h)
           \le\frac{1+s}{s}
                        \left(1-\frac{\lambda_{j,Z}(f)}{F_Z(f+s h)}\right).
$$
先送 $\epsilon\downarrow0$ 再送 $s\downarrow0$，用 (1) 即得 (4)。

## 任意磁标的高阶标签

取 $P(v)=m_b(v)=-D_b\log M_Z(v)$ 或 $P(v)=J_Z(v)$。$b$ 为任意非负有界紧支体窗，允许依赖全部输入。记 $L(v)=G_Z(b,v)$ 或 $L(v)=|v|$。以 $h,f-h$ 为两色，记
$$
     P\big(z h+w(f-h)\big)
       =\sum_{\substack{n\ge1\\ n\ {\rm odd}}}\sum_{j=0}^n
                      p_{n,j} z^j w^{n-j} .
$$
$p_{n,j}\ge0$ 由[多元删图系数][delete]和远端传递。对每个固定 $\delta>0$ 有
$$
    \boxed{\qquad
      \sum_{j>(\rho+\delta)n}p_{n,j}
                   \le C_\delta e^{-c_\delta n} L(f).
       \qquad}                                                      \tag{5}
$$
常数还依赖 (1) 的共同数据，与 $b$ 的大小及位置无关。实际上由[单腿正分式][odd]和 (1)，对于固定充分小的 $s>0$ 有
$$
  \sum_j(1+s)^j p_{n,j}
        \le L(f+s h) F_Z(f+s h)^{n-1}
        \le (1+s)L(f)\,[1+(\rho+\delta/4)s]^{n-1}.
$$
取 $s$ 小到使 $\log[1+(\rho+\delta/4)s]-(\rho+\delta)\log(1+s)\le-\delta s/2$ 对 $0\le\rho\le1$ 成立，即得 (5)。无需 $P$ 的整份第 $n$ 阶相对于 $L(f)$ 有下盖。若要除以该阶读数本身，则需另用其下盖。

更一般地，作任意有限分拆 $f=\sum_i f_i$，$0\le a_i\le1$，取 $h=\sum_i a_i f_i$。每个多元项 $\prod z_i^{n_i}$ 的标签数改为 $\sum_i a_i n_i$，总阶为 $n=\sum_i n_i$，仍有 (5)。确实加量时各项乘 $\prod(1+s a_i)^{n_i}\ge(1+s)^{\sum_i a_i n_i}$。例如各选中胞的支撑两两相隔大于二，取 $0<q<1$，令选中胞的 $a_i=q/\max(q,F_Z(f_i))$，其余为零。每个单位盒至多遇到一枚选中胞，故 $\rho\le q$。于任意固定 $\delta'>0$，所有满足
$$
              \sum_{i\ \mathrm{选中}}\frac{n_i}{\max(q,F_Z(f_i))}
                                      >(1+\delta') n
$$
的项总计至多 $C e^{-c n} L(f)$。常数可依赖 $q,\delta'$，不依赖胞数。

## 首根前的相对导数

对于 $P(f/2)>0$，令 $r_k(t)=(1-t)^k D_h^k P(t f)/(k!\,P(t f))$。有
$$
     \boxed{\qquad
       \limsup_{t\uparrow1}\ \sup_{Z,W,f,h,P,\ k\ge1}
                      \left[|r_k(t)|^{1/k}-\rho\right]\le0 .
       \qquad}                                                      \tag{6}
$$
更一般地，此式适用于 $P$ 沿所用正向直线为 Pick 函数、在非负首根前实全纯且非负的情形。特别可取[热磁商 (1)][quotient]的 $P=-E_2/H$，窗按该稿取光滑。在非零非负首根前 $H>0$，$-E_2/M\ge0$。

令 $d=1-t$，固定 $\delta>0$。由 (1)，当 $t$ 足够近一，$M_Z(tf+zd h)$ 在
$$
                     -t/d<z<1/(\rho+\delta)
$$
的实段均处于首根前。负段用 $h\le f$，正段用 $F_Z(tf+zd h)\le t+zd(\rho+\delta/2)$。故 $R(z)=P(tf+zd h)/P(tf)$ 有正测度表示
$$
         R(z)=1+\int\frac{z}{1-xz}\,d\gamma(x),
                \qquad \operatorname{supp}\gamma\subset[-d/t,\rho+\delta].
$$
由 $R(-u)\ge0$，$0<u<t/d$，有 $\gamma(\mathbb R)\le \rho+\delta+1/u$。令 $u\uparrow t/d$。每个 $k\ge1$ 的 $z^k$ 系数绝对值至多 $(\rho+\delta+d/t)^k$，证明 (6)。若取两个这样的读数之积，右侧只须再乘 $k+1$ 控制第 $k$ 阶系数，故对热读数 $T=J(-E_2/H)$ 可同样估计 $|r_k/(k+1)|^{1/k}$。

## 边界

当 $h$ 只是[外加探针 (1)][probe]的紧支局部小探针，不要求 $h\le f$，则 (1) 仍成立且可把右侧的 $\rho$ 取零。确实用该稿 (2) 在 $f+s h$ 处排除正斜率，$F_W(h)$、$|h|$ 有共同上盖。故 (5) 的两色展开可换成 $P(z h+w f)$，对超过任意固定正比例的 $h$ 标签有同一指数上盖，分母单位改为 $L(f)+L(h)$。这时 (6) 的负段理由已不自动成立。

上述全空间结论需要 $g_Z(R)|f|$ 共同有界。小标签占比仍允许某个不带该标签的子窗把谱送到一，或许多尺度各自低占比相加。本页未由这些上盖推出全形状首根间隙。

[filter]: filter.md
[mass]: ../rank/mass.md
[block]: ../rank/block.md
[probe]: ../audit/probe.md
[local]: ../rank/local.md
[energy]: ../../20261211-ising-c4-09/limit.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[quotient]: ../../20261211-scale-rigidity/quotient/pick.md
